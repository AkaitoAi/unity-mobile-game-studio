import argparse, collections, hashlib, json, os, platform, re, shutil, subprocess, sys, tempfile
from pathlib import Path

def linked(p):
    return p.is_symlink() or bool(getattr(os.lstat(p),"st_file_attributes",0) & 1024)

def files(base):
    if linked(base):
        raise ValueError("Inspect linked root separately")
    def fail(e):
        raise e
    for parent, dirs, names in os.walk(base, onerror=fail):
        safe = lambda p: not linked(p)
        dirs[:] = sorted(d for d in dirs if safe(Path(parent,d)) and not d.startswith("."))
        for name in sorted(names):
            p = Path(parent,name)
            if safe(p) and p.is_file():
                yield p

def project(path):
    root = Path(path).resolve(strict=True)
    for anchor in (root/"Assets",root/"Packages",root/"ProjectSettings"):
        if anchor.exists() and linked(anchor):
            raise ValueError("Review linked project root before inspection")
    if not (root/"Assets").is_dir() or not (root/"ProjectSettings/ProjectVersion.txt").is_file():
        raise ValueError("Expected Unity project root with Assets and ProjectSettings/ProjectVersion.txt")
    return root

def environment(config=None):
    cfg = json.loads(Path(config).read_text(encoding="utf-8-sig")) if config else {}
    paths = {}
    for key in ("buildRoot","backupRoot","profilingRoot","cacheRoot","unityEditor","androidSDK"):
        value = cfg.get("paths",{}).get(key)
        if value:
            p = Path(os.path.expandvars(value)).expanduser()
            if not p.is_absolute():
                raise ValueError("Use absolute local paths for " + key)
            paths[key] = str(p.resolve())
    sdk = paths.get("androidSDK") or os.getenv("ANDROID_HOME") or os.getenv("ANDROID_SDK_ROOT")
    tools = {k:shutil.which(k) for k in ("unity","UnityHub","git","adb","dotnet","pwsh","xcodebuild","blender","ffmpeg","java")}
    if sdk and not tools["adb"]:
        tools["adb"] = shutil.which("adb",path=str(Path(sdk)/"platform-tools"))
    return dict(system=platform.system(),python=sys.version.split()[0],tools=tools,paths=paths,temp=tempfile.gettempdir(),freeBytes=shutil.disk_usage(Path.cwd()).free)

def git(root):
    if not shutil.which("git"):
        return None
    r = subprocess.run(["git","--no-optional-locks","-c","core.fsmonitor=false","-C",str(root),"status","--porcelain=v1","--branch","--","."],capture_output=True,encoding="utf8",errors="replace",timeout=45)
    return r.stdout.splitlines() if not r.returncode else None

def read(p):
    return p.read_text(encoding="utf-8-sig",errors="replace")

def scan(root):
    assets = root/"Assets"
    version = read(root/"ProjectSettings/ProjectVersion.txt").splitlines()[0]
    manifest = root/"Packages/manifest.json"
    dependencies = sorted(json.loads(read(manifest)).get("dependencies",{})) if manifest.exists() else []
    counts, guids, refs = collections.Counter(), collections.defaultdict(list), collections.defaultdict(set)
    inventory, issues, plugins, imports = {}, [], set(), {}
    def note(path,kind,**extra):
        issues.append(dict(path=path,signal=kind,**extra))
    for p in files(assets):
        rel = p.relative_to(root).as_posix()
        ext = p.suffix.lower()
        counts[ext] += 1
        size = p.stat().st_size
        if size > 32*1024*1024:
            note(rel,"large source",bytes=size)
        plugins.update(x.lower() for x in re.findall(r'(?i)invector|controlfreak|gley|dotween|cinemachine|\bRCC(?=[_./])',rel))
        if ext in (".unity",".prefab",".asmdef",".cs",".mat"):
            inventory.setdefault(ext,[]).append(rel)
        if ext == ".meta":
            data = read(p)
            if not p.with_suffix("").exists():
                note(rel,"orphan meta candidate")
            m = re.search(r"(?m)^guid:\s*([a-fA-F0-9]{32})\s*$",data)
            if m:
                guids[m[1].lower()].append(rel)
            if "TextureImporter:" in data or "AudioImporter:" in data:
                imports[rel] = re.findall(r"(?m)^\s*(isReadable|textureType|maxTextureSize|loadType|buildTarget|textureFormat|compressionFormat): *([^\n]*)",data)
        elif ext == ".cs":
            data = read(p)
            hot = None
            for i,line in enumerate(data.splitlines(),1):
                if re.search(r"\bvoid\s+\w+\s*\(",line):
                    hot = re.search(r"\b(Update|FixedUpdate|LateUpdate|OnGUI|OnTrigger\w*|OnCollision\w*)\s*\(",line)
                for match in re.finditer(r"Time\.timeScale\s*=(?!=)|SceneManager\.LoadScene\w*|DontDestroyOnLoad|\.material\b|\.AddListener\(|\+=\s*\w+\s*;|\.SetActive\(",line):
                    note(rel,match[0],line=i)
                if hot:
                    for match in re.finditer(r"\b(?:Find\w*|GetComponent\w*|Instantiate|Destroy|Select|Where|ToList|ToArray|OrderBy)\s*\(|Camera\.main|Debug\.Log\w*|\bnew\s+|\$"+chr(34),line):
                        note(rel,"possible "+hot[1]+" "+match[0],line=i)
        elif ext in (".unity",".prefab",".asset",".mat",".controller",".anim"):
            with p.open("rb") as f:
                if b"%YAML" not in f.read(32):
                    note(rel,"binary or unknown format, inspect in Editor")
                    continue
                f.seek(0)
                for i,b in enumerate(f,1):
                    if b"m_Script: {fileID: 0}" in b:
                        note(rel,"missing script candidate",line=i)
                    for g in re.findall(rb"guid:\s*([0-9a-fA-F]{32})",b):
                        if not g.startswith(b"0000000000000000"):
                            refs[g.decode().lower()].add(rel)
    build = root/"ProjectSettings/EditorBuildSettings.asset"
    graphics = root/"ProjectSettings/GraphicsSettings.asset"
    buildScenes = re.findall(r"(?m)^\s*path: *(.*)",read(build)) if build.exists() else []
    pipeline = re.findall(r"(?m)^\s*m_CustomRenderPipeline: *(.*)",read(graphics)) if graphics.exists() else []
    return dict(version=version,packages=dependencies,git=git(root),inventory=inventory,counts=counts,buildScenePaths=buildScenes,pipelineHints=pipeline,plugins=sorted(plugins),imports=imports,duplicateGUIDs={k:v for k,v in guids.items() if len(v)>1},references={k:sorted(v) for k,v in refs.items()},outsideAssetsOrUnresolved=sorted(set(refs)-set(guids)),signals=issues,limits="Static candidates only. Check package GUIDs, active profile, overrides, call graph, binary assets and runtime in Unity. Git null means unknown.")

def digest(p):
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda:f.read(1048576),b""):
            h.update(chunk)
    return h.hexdigest()

def inside(base,rel):
    r = Path(rel)
    if r.is_absolute() or ".." in r.parts or r.drive or ":" in str(r):
        raise ValueError("Unsafe relative path")
    p = base/r
    if not p.is_file() or p.resolve() != p or not p.resolve().is_relative_to(base):
        raise ValueError("Expected regular file inside root: "+str(r))
    return p

def verify(dest):
    records = json.loads(read(inside(dest,"BackupManifest.json")))
    if not isinstance(records,dict) or not records:
        raise ValueError("Empty backup")
    for path,expected in records.items():
        if digest(inside(dest,path+".original")) != expected:
            raise ValueError("Backup mismatch: "+path)
    return dict(verified=len(records),folder=str(dest))

def backup(root,dest,items,write):
    if dest.is_relative_to(root) or dest.exists():
        raise ValueError("Choose a new external backup folder")
    chosen = {}
    for name in items:
        p = inside(root,name)
        if any(k.casefold()==".git" for k in p.relative_to(root).parts) or p.relative_to(root).parts[0].casefold() in ("library","temp") or p.name.lower().startswith(".env") or p.suffix.lower() in (".keystore",".p12",".jks",".pem",".key",".pfx",".mobileprovision",".p8"):
            raise ValueError("Excluded file")
        chosen[p.relative_to(root).as_posix()] = p
        if Path(str(p)+".meta").exists():
            chosen[p.relative_to(root).as_posix()+".meta"] = inside(root,str(name)+".meta")
    if not write:
        return dict(dryRun=True,paths=list(chosen),bytes=sum(p.stat().st_size for p in chosen.values()))
    if shutil.disk_usage(next(p for p in dest.parents if p.exists())).free < sum(p.stat().st_size for p in chosen.values()):
        raise ValueError("Insufficient free space")
    dest.mkdir(parents=True)
    records = {}
    for rel,p in chosen.items():
        target = dest/(rel+".original")
        target.parent.mkdir(parents=True,exist_ok=True)
        before = digest(p)
        with p.open("rb") as src,target.open("xb") as dst:
            shutil.copyfileobj(src,dst)
        if before != digest(target) or before != digest(p):
            raise ValueError("Source changed or copy mismatch")
        records[rel] = before
    if any(digest(p)!=records[k] for k,p in chosen.items()):
        raise ValueError("Concurrent source changes")
    with (dest/"BackupManifest.json").open("x",encoding="utf8") as f:
        json.dump(records,f,indent=2)
    return verify(dest)

def main():
    parser = argparse.ArgumentParser(description="Unity Studio read-only diagnostics and explicit snapshots")
    sub = parser.add_subparsers(dest="action",required=True)
    sub.add_parser("env").add_argument("--config")
    for name in ("scan","changes","backup"):
        s = sub.add_parser(name)
        s.add_argument("project")
    s.add_argument("destination")
    s.add_argument("files",nargs="+")
    s.add_argument("--write",action="store_true")
    sub.add_parser("verify").add_argument("destination")
    a = parser.parse_args()
    if a.action=="env":
        return environment(a.config)
    if a.action=="verify":
        return verify(Path(a.destination).resolve(strict=True))
    root = project(a.project)
    if a.action=="changes":
        return dict(git=git(root))
    if a.action=="scan":
        return scan(root)
    return backup(root,Path(a.destination).resolve(),a.files,a.write)

if __name__ == "__main__":
    try:
        print(json.dumps(main(),indent=2))
    except (OSError,ValueError,IndexError,TypeError,AttributeError,subprocess.SubprocessError) as e:
        sys.exit("Studio: "+str(e))


