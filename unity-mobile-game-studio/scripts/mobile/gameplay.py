import argparse,hashlib,json,re,shutil,subprocess,sys
from pathlib import Path

def invoke(*args):
    r=subprocess.run(args,capture_output=True,timeout=180)
    if r.returncode:
        raise ValueError("Failed "+str(args[0])+" operation. Review local diagnostics.")
    return r.stdout.decode(errors="replace")

def run(a,call=invoke):
    if not re.fullmatch(r"[A-Za-z]\w*(?:\.[A-Za-z]\w*)+",a.package,re.ASCII):
        raise ValueError("Invalid application ID")
    adb=a.adb or shutil.which("adb")
    if not adb:
        raise ValueError("Select a trusted adb")
    devices=call(adb,"devices").splitlines()
    if not any(line.split()==[a.serial,"device"] for line in devices):
        raise ValueError("Select the exact authorized test device serial")
    def device(*args):
        return call(adb,"-s",a.serial,*args)
    def focused():
        fields=re.findall(r"mCurrentFocus=([^\n]*)",device("shell","dumpsys","window"))
        if len(fields)!=1 or not re.search(r"[ \t]"+re.escape(a.package)+"/",fields[0]):
            raise ValueError("Game window not confirmed")
    result=dict(action=a.action,package=a.package,dryRun=not a.execute)
    if a.action=="install":
        if not a.apk or a.apk.suffix.lower()!=".apk" or not a.apk.is_file():
            raise ValueError("Use a local test APK")
        aapt=a.aapt or shutil.which("aapt")
        if not aapt:
            raise ValueError("Select trusted Android build-tools aapt")
        path=a.apk.resolve()
        badging=call(aapt,"dump","badging",str(path))
        if not re.search(r"^package: name='"+re.escape(a.package)+"'",badging,re.M):
            raise ValueError("Unexpected APK identifier")
        packages=device("shell","pm","list","packages","-u").splitlines()
        if not packages or not all(line.startswith("package:") for line in packages):
            raise ValueError("Cannot verify package inventory")
        if "package:"+a.package in packages:
            raise ValueError("Existing data possible. Follow the in-place upgrade checklist instead.")
        digest=hashlib.sha256()
        with path.open("rb") as stream:
            for b in iter(lambda:stream.read(1048576),b""):
                digest.update(b)
        result["sha256"]=digest.hexdigest()
        if a.execute:
            if a.confirm_sha256!=digest.hexdigest():
                raise ValueError("Verify and confirm the dry-run APK hash")
            status=device("install","-R",str(path))
            if "Success" not in status or not device("shell","pm","path",a.package).startswith("package:"):
                raise ValueError("Install not verified")
    elif a.action=="launch":
        if not a.activity or not re.fullmatch(r"[A-Za-z_.][A-Za-z0-9_.]*",a.activity):
            raise ValueError("Provide a verified launch activity")
        if a.execute:
            msg=device("shell","am","start","-W","-n",a.package+"/"+a.activity)
            if "Error" in msg:
                raise ValueError("Launch failed")
            focused()
    else:
        focused()
        if not a.size or not re.fullmatch(r"[1-9]\d*x[1-9]\d*",a.size):
            raise ValueError("Use current screenshot widthxheight")
        w,h=map(int,a.size.split("x"))
        current=device("shell","dumpsys","display")
        sizes=set(re.findall(r"\breal\s+(\d+)\s*x\s*(\d+)\b",current))
        if sizes!={(str(w),str(h))}:
            raise ValueError("Cannot confirm current logical display dimensions")
        points=a.points or []
        if len(points)!=(2 if a.action=="tap" else 4) or not all(0<=x<(w,h)[i%2] for i,x in enumerate(points)):
            raise ValueError("Invalid screen points")
        if not 1<=a.duration<=3000:
            raise ValueError("Invalid duration")
        if a.execute:
            focused()
            args=[a.action,*map(str,points)]
            if a.action=="swipe":
                args.append(str(a.duration))
            device("shell","input",*args)
            focused()
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser(description="One authorized Android test action. Dry run by default.")
    p.add_argument("action",choices=["install","launch","tap","swipe"])
    p.add_argument("package")
    p.add_argument("--serial",required=True)
    for flag in ["adb","aapt","activity","size","confirm-sha256"]:
        p.add_argument("--"+flag)
    p.add_argument("--duration",type=int,default=250)
    p.add_argument("--points",nargs="+",type=int)
    p.add_argument("--apk",type=Path)
    p.add_argument("--execute",action="store_true")
    try:
        print(json.dumps(run(p.parse_args()),indent=2))
    except (OSError,ValueError,subprocess.SubprocessError) as e:
        sys.exit(str(e))
