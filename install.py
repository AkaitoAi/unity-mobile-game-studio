import argparse,hashlib,json,os,sys,tempfile
from pathlib import Path

INSTALLER_VERSION="1.2.1"
READ_ORDER="""## Unity local read order

The PowerShell example above is fallback only. For Unity activation the first tool must be local desktop_commander.read_file with the supplied absolute SKILL.md path or known global path when available. Do not call shell for these local reads or discovery when local Desktop Commander works. Keep shell for builds, tests, searches and other work needing it. If app runtime provisioning fails, do not retry that runtime for file reads.

Discover unknown paths once. For small tasks, in one functions.exec turn await local list_directory then read_multiple_files for the selected scene, scripts, relevant metadata and required guidance together. Process all returned blocks. Reuse unchanged evidence. Expand for missing evidence and safety."""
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

def routing(target,enable):
    home=Path(os.environ.get("CODEX_HOME") or Path.home()/".codex").expanduser().resolve()
    if target.parent!=(home/"skills").resolve():
        raise ValueError("Routing requires the active CODEX_HOME skills directory")
    f=home/"AGENTS.md"
    override=home/"AGENTS.override.md"
    if linked(f) or linked(override) or (override.exists() and override.read_bytes().strip()):
        raise ValueError("Check linked instructions or an active AGENTS.override.md manually")
    old=f.read_bytes() if f.exists() else None
    text=(old or b"").decode("utf-8-sig").replace("\r\n","\n")
    block=(target/"references/global-routing.md").read_text(encoding="utf8").strip()
    heading="## Mandatory Unity skill routing"
    prefix,sep,body=block.partition(heading)
    if not sep or not prefix.strip():
        raise ValueError("Invalid routing template")
    legacy=heading+body
    order_title=READ_ORDER.splitlines()[0]
    configured=text.count(legacy)==1 and text.count(heading)==1
    present=prefix.strip() in text
    ordered=READ_ORDER in text
    if text.count(order_title)!=int(ordered) or text.count(prefix.strip())>1:
        raise ValueError("Custom or duplicate local read rules detected. Review before merging.")
    if configured:
        if not enable or (present and ordered):
            return dict(routing="verified",local_reads=present,direct_reads=ordered,instructions=str(f))
        block="" if present else prefix.strip()
    elif not enable:
        raise ValueError("Matching global routing block absent or duplicated")
    elif heading in text or NAME in text or ordered or present:
        raise ValueError("Existing custom routing detected. Review before merging.")
    raw=old or b""
    bom=b"\xef\xbb\xbf" if raw.startswith(b"\xef\xbb\xbf") else b""
    nl=b"\r\n" if b"\r\n" in raw else b"\n"
    def encode(value):
        return value.encode().replace(b"\n",nl)
    body_bytes=raw[len(bom):]
    if not ordered:
        if configured:
            marker=encode(legacy)
            if body_bytes.count(marker)!=1:
                raise ValueError("Mixed line endings in existing routing. Review before merging.")
            body_bytes=body_bytes.replace(marker,marker+nl+nl+encode(READ_ORDER),1)
        else:
            block+="\n\n"+READ_ORDER
    data=bom+(encode(block)+nl+nl if block else b"")+body_bytes
    vault=home/"skill-backups"
    if linked(vault):
        raise ValueError("Linked backup root")
    vault.mkdir(exist_ok=True)
    folder=Path(tempfile.mkdtemp(prefix="unity-routing-",dir=vault))
    if old is not None:
        backup=folder/"AGENTS.md.original"
        backup.write_bytes(old)
        if backup.read_bytes()!=old:
            raise ValueError("Backup mismatch")
    staged=folder/"incoming"
    staged.write_bytes(data)
    if linked(f) or (f.read_bytes() if f.exists() else None)!=old:
        raise ValueError("Instructions changed during installation")
    os.replace(staged,f)
    if f.read_bytes()!=data:
        raise ValueError("Routing write failed")
    return dict(routing(target,False),backup=str(backup) if old is not None else None)

def main():
    p=argparse.ArgumentParser(description="Check, install or upgrade an exact unmodified studio installation")
    p.add_argument("--skills-dir",type=Path,default=Path(os.environ.get("CODEX_HOME") or Path.home()/".codex")/"skills")
    g=p.add_mutually_exclusive_group()
    for action in ("install","verify","compare","upgrade"):
        g.add_argument("--"+action,action="store_true")
    g.add_argument("--enable-routing",action="store_true",help="Back up and add the global Unity rule to Codex AGENTS.md")
    g.add_argument("--check-routing",action="store_true",help="Verify the global routing block without writing")
    a=p.parse_args()
    src=BASE/NAME
    pkg=json.loads((BASE/"manifest.json").read_text(encoding="utf-8-sig"))
    records=validate(src,pkg["files"])
    parent=a.skills_dir.expanduser().resolve()
    target=parent/NAME
    if linked(target) or target.resolve().is_relative_to(src) or src.is_relative_to(target.resolve()):
        raise ValueError("Keep installed and package folders separate and free of links")
    report=dict(installer_version=INSTALLER_VERSION,status="checked package only",version=pkg["version"],files=len(records),target=str(target))
    if a.enable_routing or a.check_routing:
        validate(target,records)
        report.update(routing(target,a.enable_routing))
        report["status"]="checked installed routing"
    if a.verify:
        validate(target,records)
        report["status"]="verified installed files"
    if a.compare or a.upgrade:
        prior=json.loads((BASE/"previous-1.0.0.json").read_text(encoding="utf8"))["files"]
        before=hashes(target)
        previous="1.0.0"
        for version in ("1.1.0","1.1.1","1.1.2","1.1.3","1.1.4","1.2.0"):
            recent=BASE/f"previous-{version}.json"
            if recent.exists() and before==json.loads(recent.read_text(encoding="utf8"))["files"]:
                prior=before
                previous=version
                break
        report.update(status="compared",installed=previous if before==prior else pkg["version"] if before==records else "custom or unknown",added=sorted(records.keys()-before.keys()),removed=sorted(before.keys()-records.keys()),changed=sorted(k for k in records.keys() & before.keys() if records[k]!=before[k]))
        if a.upgrade:
            if before!=prior:
                raise ValueError("Only a verified clean 1.0.0, 1.1.0, 1.1.1, 1.1.2, 1.1.3, 1.1.4 or 1.2.0 installation can be upgraded")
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
