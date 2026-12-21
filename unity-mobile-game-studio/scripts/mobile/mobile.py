import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
import zipfile
from xml.etree import ElementTree

def call(args, timeout=60):
    r = subprocess.run(args, capture_output=True, timeout=timeout)
    if r.returncode:
        raise ValueError((r.stderr or r.stdout).decode(errors="replace")[-3000:] or "Process failed")
    return r.stdout

def artifact(path):
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        if len(names) != len(set(names)):
            raise ValueError("Duplicate archive entries")
        kind = path.suffix.lower()
        expected = {".aab":["base/manifest/AndroidManifest.xml","BundleConfig.pb"],".apk":["AndroidManifest.xml"],".ipa":[]}
        if kind not in expected or any(n not in names or not z.getinfo(n).file_size for n in expected[kind]):
            raise ValueError("Missing required metadata or unsupported file")
        if kind == ".ipa" and not any(re.fullmatch(r"Payload/[^/]+\.app/Info.plist",n) and z.getinfo(n).file_size for n in names):
            raise ValueError("Missing Info.plist")
        libs = sorted({n.split("/")[-2] for n in names if re.search(r"(^|/)lib/[^/]+/[^/]+\.so$",n)})
        top = sorted(z.infolist(), key=lambda i:i.compress_size, reverse=True)[:10]
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda:f.read(1048576),b""):
            digest.update(b)
    return dict(structure_only=True, bytes=path.stat().st_size, sha256=digest.hexdigest(), android_abis=libs, largest_compressed={i.filename:i.compress_size for i in top})

def summary(run):
    frames = run["frame_ms"]
    if not isinstance(frames,list) or not frames or not all(type(v) in (float,int) and math.isfinite(v) and v>0 for v in frames):
        raise ValueError("Expected positive numeric frame_ms array")
    a = sorted(frames)
    pct = lambda n:a[math.ceil(n*len(a)/100)-1]
    data = dict(fps=1000/statistics.mean(a), median_ms=statistics.median(a), p95_ms=pct(95), p99_ms=pct(99))
    data["worst_ms"] = a[-1]
    if len(a)>=100:
        data["slowest_percent_fps"] = 1000/statistics.mean(a[-math.ceil(len(a)/100):])
    for key in ("cpu_ms","gpu_ms","peak_mb","gc_bytes_frame","load_ms","managed_mb","native_mb","pss_mb","batches","setpass","triangles","battery_drop_pct"):
        if key in run:
            v = run[key]
            if type(v) not in (int,float) or not math.isfinite(v) or v<0:
                raise ValueError(key)
            data[key] = v
    return data

def compare(left,right):
    a,b = left["conditions"],right["conditions"]
    if not isinstance(a,dict) or a!=b or any(not a.get(k) for k in ("device","scenario","quality","duration_s","profile","source","resolution")):
        raise ValueError("Incomplete or mismatched conditions")
    if type(a["duration_s"]) not in (int,float) or not math.isfinite(a["duration_s"]) or a["duration_s"]<=0:
        raise ValueError("Invalid duration")
    x,y = summary(left),summary(right)
    coverage = [sum(t["frame_ms"])/(1000*a["duration_s"]) for t in (left,right)]
    issues = []
    if any(abs(c-1)>0.05 for c in coverage):
        issues.append("Sample duration differs from planned window by more than 5%")
    if x.keys()!=y.keys():
        issues.append("Different metric coverage")
    if min(len(t["frame_ms"]) for t in (left,right))<100:
        issues.append("Too few frames for useful tail inference")
    return dict(before=x,after=y,delta={k:y[k]-x[k] for k in x.keys() & y.keys()},samples=[len(t["frame_ms"]) for t in (left,right)],duration_ratio=coverage,flags=issues,warning="Check run variance and sample coverage before drawing conclusions")

def test_results(path):
    data = path.read_bytes()
    if b"<!DOCTYPE" in data.upper() or b"\x00" in data:
        raise ValueError("Expected UTF-8 NUnit XML without DTD")
    root = ElementTree.fromstring(data)
    if root.tag!="test-run":
        raise ValueError("Expected NUnit test-run")
    cases = list(root.iter("test-case"))
    counts = {}
    failed = []
    for case in cases:
        result = case.get("result","Unknown")
        counts[result] = counts.get(result,0)+1
        if result!="Passed":
            failed.append(case.get("fullname",case.get("name","Unknown")))
    total = int(root.get("total","-1"))
    ok = bool(cases) and total==len(cases) and not failed and root.get("result")=="Passed" and all(node.get("result")=="Passed" for node in root.iter("test-suite"))
    return dict(passed=ok,counts=counts,declared=total,review=failed)

def timestamps(data):
    result = []
    for line in data.splitlines():
        fields = line.split()
        if len(fields)==3 and all(x.isdigit() for x in fields):
            stamp = int(fields[1])
            if 0<stamp<2**63-1:
                result.append(stamp)
    return sorted(set(result))

def device_info(run):
    result = {}
    for key,command,pattern in [
        ("battery",["battery"],r"^\s*(level|temperature|scale|status): .*"),
        ("thermal",["thermalservice"],r"^\s*Thermal Status: .*"),
        ("graphics",["SurfaceFlinger"],r"^\s*GLES: .*"),
        ("refresh",["display"],r".*mActiveMode=.*|.*mRefreshRate=.*")]:
        try:
            raw = run("shell","dumpsys",*command).decode(errors="replace")
            result[key] = [s.strip()[:240] for s in raw.splitlines() if re.match(pattern,s)][:6]
        except (ValueError,subprocess.SubprocessError):
            result[key] = []
    return result

def android(args):
    exe = "adb.exe" if os.name=="nt" else "adb"
    choices = [args.adb] if args.adb else [shutil.which(exe)] + [Path(os.environ[k])/"platform-tools"/exe for k in ("ANDROID_HOME","ANDROID_SDK_ROOT") if os.getenv(k)]
    adb = next((str(x) for x in choices if x and Path(x).is_file()),None)
    if not adb:
        raise ValueError("Supply --adb with a trusted SDK binary")
    devices = call([adb,"devices","-l"]).decode().splitlines()
    if args.cmd=="devices":
        return devices
    ids = [x.split()[0] for x in devices if re.match(r"^\S+\s+device\b",x)]
    serial = args.serial or (ids[0] if len(ids)==1 else None)
    if serial not in ids:
        raise ValueError("Select one authorized device using --serial")
    run = lambda *cmd:call([adb,"-s",serial,*cmd])
    if args.cmd=="specs":
        return {k:run("shell","getprop",k).decode().strip() for k in ["ro.product.model","ro.build.version.release","ro.product.cpu.abilist"]} | {"display":run("shell","wm","size").decode(),"memory":run("shell","head","-1","/proc/meminfo").decode()} | device_info(run)
    pkg = args.package
    if not re.fullmatch(r"[A-Za-z]\w*(\.[A-Za-z]\w*)+",pkg,re.ASCII):
        raise ValueError("Invalid package")
    if args.cmd=="memory":
        return run("shell","dumpsys","meminfo",pkg).decode(errors="replace")
    if args.cmd=="logs":
        pid = run("shell","pidof",pkg).decode().strip()
        if not re.fullmatch(r"\d+",pid):
            raise ValueError("Expected one running PID")
        return run("logcat","-d","-t","300","--pid="+pid).decode(errors="replace")
    def focused():
        state = run("shell","dumpsys","window").decode(errors="replace")
        if state.count("mCurrentFocus=")!=1 or not re.search(r"mCurrentFocus=[^\n]*[ \t]"+re.escape(pkg)+"/",state):
            raise ValueError("Game focus not confirmed")
    focused()
    if args.cmd=="sample":
        layers = run("shell","dumpsys","SurfaceFlinger","--list").decode(errors="replace").splitlines()
        matches = [n for n in layers if "SurfaceView" in n and re.search(r"(?<![\w.])"+re.escape(pkg)+r"(?![\w.])",n)]
        if len(matches)!=1 or not re.fullmatch(r"[\w ./:@#(){}\[\]+=-]+",matches[0]):
            raise ValueError("Need one unambiguous supported game surface. Use Perfetto instead")
        def read():
            return timestamps(run("shell","dumpsys","SurfaceFlinger","--latency","'"+matches[0]+"'"))
        old = read()
        if not old:
            raise ValueError("No baseline present timestamps")
        data = [old[-1]]
        gaps = 0
        start = time.monotonic()
        while time.monotonic()-start<args.seconds:
            time.sleep(0.4)
            current = read()
            if not current or data[-1] not in current:
                gaps += 1
                break
            data.extend(t for t in current if t>data[-1])
            focused()
        if gaps or len(data)<3:
            raise ValueError("Unsupported, discontinuous or inactive surface. Use Perfetto")
        return dict(frame_ms=[(b-a)/1e6 for a,b in zip(data,data[1:])],wall_s=time.monotonic()-start,source="SurfaceFlinger actual present",requires_review=True)
    data = run("exec-out","screencap","-p") if args.cmd=="shot" else run("exec-out","screenrecord","--time-limit",str(args.seconds),"--output-format=h264","-")
    focused()
    if not data.startswith(b"\x89PNG" if args.cmd=="shot" else b"\x00\x00\x00\x01"):
        raise ValueError("Unexpected capture format")
    with args.output.open("xb") as out:
        out.write(data)
    return dict(bytes=len(data))

def compile_check(args):
    root = args.project.resolve()
    if not (root/"ProjectSettings/ProjectVersion.txt").is_file():
        raise ValueError("Expected Unity project")
    rsp = args.rsp.resolve()
    if not rsp.is_relative_to(root/"Library"):
        raise ValueError("Use trusted Unity-generated response in Library")
    compiler = args.csc.resolve(strict=True)
    runner = [args.host,str(compiler)] if args.host else [str(compiler)]
    with tempfile.TemporaryDirectory() as tmp:
        dst = Path(tmp)/"verify.dll"
        plan = runner+["@"+str(rsp),"-out:"+str(dst),"-refout:"+str(Path(tmp)/"ref.dll"),"-debug-"]
        if not args.execute:
            return dict(dry_run=plan,review="Check all compiler inputs, generators, nested response files and secondary output paths before execution")
        r = subprocess.run(plan,cwd=root,capture_output=True,timeout=180)
        if r.returncode or not dst.is_file():
            raise ValueError((r.stdout+r.stderr).decode(errors="replace")[-5000:] or "No assembly emitted")
        return dict(exit_code=0,assembly=rsp.name,diagnostics=r.stdout.decode(errors="replace")[-3000:])

def prebuild(root,output,minimum):
    root = root.resolve(strict=True)
    settings = root/"ProjectSettings"
    if not (root/"Assets").is_dir() or not (settings/"ProjectVersion.txt").is_file():
        raise ValueError("Expected Unity project")
    if minimum<0:
        raise ValueError("Expected nonnegative minimum bytes")
    issues = []
    if output.is_symlink() or output.exists():
        issues.append("Output already exists")
    target = output.resolve()
    if target.is_relative_to(root):
        issues.append("Choose external build destination")
    parent = next(x for x in target.parents if x.exists()) if target.parents else target
    if not parent.is_dir():
        raise ValueError("Invalid output parent")
    free = shutil.disk_usage(parent).free
    if free < minimum:
        issues.append("Insufficient space")
    for file in [settings/"ProjectSettings.asset",root/"Packages/manifest.json"]:
        if not file.is_file():
            issues.append("Missing "+file.name)
    s = (settings/"EditorBuildSettings.asset").read_text(encoding="utf-8-sig")
    scenes = re.findall(r"(?m)^\s*-\s+enabled:\s*1[ \t]*\n\s*path:\s*([^\n]+)",s)
    if not scenes:
        issues.append("No enabled default scenes detected, verify active profile")
    for scene in scenes:
        path = Path(scene.strip().strip("'\""))
        if path.is_absolute() or path.drive or ".." in path.parts or not path.parts or path.parts[0] not in ("Assets","Packages"):
            issues.append("Review unsupported scene path")
            continue
        file = root/path
        if not file.resolve().is_relative_to(root) or not file.is_file() or not Path(str(file)+".meta").is_file():
            issues.append("Verify scene and metadata: "+str(path))
    return dict(static_only=True,default_scenes=scenes,free_bytes=free,issues=issues,manual="Check active profile overrides, settings, SDK, signing, symbols, errors and runtime references")

def main():
    p = argparse.ArgumentParser()
    s = p.add_subparsers(dest="cmd",required=True)
    pre = s.add_parser("prebuild")
    pre.add_argument("project",type=Path)
    pre.add_argument("output",type=Path)
    pre.add_argument("--min-bytes",type=int,default=0)
    s.add_parser("artifact").add_argument("path",type=Path)
    s.add_parser("nunit").add_argument("path",type=Path)
    s.add_parser("compare").add_argument("runs",type=Path,nargs=2)
    c = s.add_parser("compile")
    for k in ("project","rsp","csc"):
        c.add_argument(k,type=Path)
    c.add_argument("--host")
    c.add_argument("--execute",action="store_true")
    for key in ("devices","specs","memory","logs","shot","record","sample"):
        q = s.add_parser(key)
        q.add_argument("--adb",type=Path)
        q.add_argument("--serial")
        if key not in ("devices","specs"):
            q.add_argument("package")
        if key in ("shot","record"):
            q.add_argument("output",type=Path)
        if key in ("record","sample"):
            q.add_argument("--seconds",type=int,choices=range(1,31 if key=="record" else 301),default=10)
    a = p.parse_args()
    if a.cmd=="prebuild":
        out = prebuild(a.project,a.output,a.min_bytes)
        print(json.dumps(out,indent=2))
        sys.exit(3 if out["issues"] else 0)
    elif a.cmd=="artifact":
        out = artifact(a.path)
    elif a.cmd=="nunit":
        out = test_results(a.path)
        print(json.dumps(out,indent=2))
        sys.exit(0 if out["passed"] else 3)
    elif a.cmd=="compare":
        out = compare(*(json.loads(f.read_text(encoding="utf-8-sig")) for f in a.runs))
    elif a.cmd=="compile":
        out = compile_check(a)
    else:
        out = android(a)
    print(json.dumps(out,indent=2,allow_nan=False))

if __name__=="__main__":
    try:
        main()
    except (OSError,ValueError,KeyError,TypeError,OverflowError,ElementTree.ParseError,subprocess.SubprocessError,zipfile.BadZipFile) as e:
        print(str(e),file=sys.stderr)
        sys.exit(1)
