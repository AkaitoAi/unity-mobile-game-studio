import argparse,hashlib,json,os,sys,tempfile
from pathlib import Path

NAME="unity-mobile-game-studio"
BASE=Path(__file__).resolve().parent

def linked(p):
    return p.is_symlink() or bool(p.exists() and getattr(p.lstat(),"st_file_attributes",0)&1024)

def hashes(root):
    if linked(root) or not root.is_dir():
        raise ValueError("Expected regular directory "+str(root))
    result={}
    def fail(e):
        raise e
    for parent,dirs,names in os.walk(root,onerror=fail):
        for name in dirs+names:
            p=Path(parent,name)
            if linked(p):
                raise ValueError("Unexpected link: "+str(p))
        for name in names:
            p=Path(parent,name)
            rel=p.relative_to(root)
            if "__pycache__" in rel.parts and p.suffix==".pyc":
                continue
            if not p.is_file():
                raise ValueError("Expected regular file")
            result[rel.as_posix()]=hashlib.sha256(p.read_bytes()).hexdigest()
    return dict(sorted(result.items()))

def validate(root,records):
    if "SKILL.md" not in records or hashes(root)!=records:
        raise ValueError("File list or digest mismatch. Preserve edits and compare the installation.")
    return records

def stage(src,target,records):
    target.mkdir(parents=True,exist_ok=False)
    for rel in records:
        dest=target/rel
        dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open("xb") as f:
            f.write((src/rel).read_bytes())
    validate(target,records)

def main():
    p=argparse.ArgumentParser(description="Check, install or upgrade an exact unmodified studio installation")
    p.add_argument("--skills-dir",type=Path,default=Path(os.environ.get("CODEX_HOME") or Path.home()/".codex")/"skills")
    g=p.add_mutually_exclusive_group()
    for action in ("install","verify","compare","upgrade"):
        g.add_argument("--"+action,action="store_true")
    a=p.parse_args()
    src=BASE/NAME
    pkg=json.loads((BASE/"manifest.json").read_text(encoding="utf-8-sig"))
    records=validate(src,pkg["files"])
    parent=a.skills_dir.expanduser().resolve()
    target=parent/NAME
    if linked(target) or target.resolve().is_relative_to(src) or src.is_relative_to(target.resolve()):
        raise ValueError("Keep installed and package folders separate and free of links")
    report=dict(status="checked package only",version=pkg["version"],files=len(records),target=str(target))
    if a.verify:
        validate(target,records)
        report["status"]="verified installed files"
    if a.compare or a.upgrade:
        prior=json.loads((BASE/"previous-1.0.0.json").read_text(encoding="utf8"))["files"]
        before=hashes(target)
        report.update(status="compared",installed="1.0.0" if before==prior else pkg["version"] if before==records else "custom or unknown",added=sorted(records.keys()-before.keys()),removed=sorted(before.keys()-records.keys()),changed=sorted(k for k in records.keys() & before.keys() if records[k]!=before[k]))
        if a.upgrade:
            if before!=prior:
                raise ValueError("Only a verified clean 1.0.0 installation can be upgraded")
            vault=parent.parent/"skill-backups"
            if linked(vault) or vault.resolve()==parent:
                raise ValueError("Unsafe backup root")
            vault.mkdir(exist_ok=True)
            work=Path(tempfile.mkdtemp(prefix=NAME+"-",dir=vault))
            old=work/"original"
            new=work/"incoming"
            stage(src,new,records)
            validate(target,prior)
            target.rename(old)
            try:
                validate(old,prior)
                new.rename(target)
                validate(target,records)
            except Exception:
                if not new.exists() and target.exists():
                    target.rename(work/"failed")
                if not target.exists():
                    old.rename(target)
                raise
            report.update(status="upgraded and verified",backup=str(old),installed=pkg["version"])
    if a.install:
        if target.exists():
            raise ValueError("Destination exists. Use --compare.")
        parent.mkdir(parents=True,exist_ok=True)
        staging=parent.parent/"skill-backups"
        if linked(staging) or staging.resolve()==parent:
            raise ValueError("Unsafe staging path")
        staging.mkdir(exist_ok=True)
        pending=Path(tempfile.mkdtemp(prefix=NAME+"-install-",dir=staging))
        incoming=pending/"incoming"
        stage(src,incoming,records)
        if target.exists() or linked(target):
            raise ValueError("Target changed during installation")
        incoming.rename(target)
        pending.rmdir()
        validate(target,records)
        report["status"]="installed and verified"
    print(json.dumps(report,indent=2))

if __name__=="__main__":
    try:
        main()
    except (OSError,ValueError,KeyError,TypeError) as e:
        sys.exit("Install: "+str(e))
