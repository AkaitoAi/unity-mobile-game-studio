import argparse, hashlib, json, os, re, subprocess, sys, tempfile
from pathlib import Path
from studio import project, linked

FILES = dict(project="ProjectContext", architecture="ArchitectureMap", decision="DecisionLog",
             task="ActiveTask", issue="KnownIssues", check="VerificationState", handoff="SessionHandoff")
ORDER = ("task","decision","handoff","check","issue","architecture","project")
KEY = re.compile(r"[a-z0-9][a-z0-9_-]{0,63}")
VERSION = "ProjectSettings/ProjectVersion.txt"

def safe(root, name):
    if not isinstance(name,str) or not name or ":" in name or "\\" in name:
        raise ValueError("Use project-relative paths with forward slashes")
    p = root
    for part in name.split("/"):
        if part in ("",".","..") or part.rstrip(". ") != part or (os.path.isreserved(part) if hasattr(os.path,"isreserved") else Path(part).is_reserved()):
            raise ValueError("Unsafe path")
        p = p / part
        if p.is_symlink() or (p.exists() and linked(p)):
            raise ValueError("Linked paths require manual review")
    if not p.resolve().is_relative_to(root):
        raise ValueError("Outside project")
    return p

def fingerprint(root, name):
    if not name.startswith(("Assets/","ProjectSettings/","Packages/","Docs/AI/")) or name.startswith("Docs/AI/Memory/"):
        raise ValueError("Unsupported source path")
    p = safe(root,name)
    if not p.is_file():
        return None
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda:f.read(131072),b""):
            h.update(chunk)
    return h.hexdigest()

def branch(root):
    try:
        x = subprocess.run(["git","-C",str(root),"rev-parse","--abbrev-ref","HEAD"],
                           capture_output=True,text=True,timeout=4)
        return x.stdout.strip() if x.returncode==0 else ""
    except (OSError,subprocess.TimeoutExpired):
        return ""

def read(path, title):
    if not path.exists():
        return {}
    data = path.read_text(encoding="utf8")
    if not data.startswith("# "+title+"\n\n"):
        raise ValueError("Preserve existing unmanaged file: "+path.name)
    rows = {}
    for line in data.splitlines()[2:]:
        if not line.startswith("- "):
            raise ValueError("Unexpected memory format")
        row = json.loads(line[2:])
        k = row["topic"]
        if not KEY.fullmatch(k) or k in rows or not isinstance(row["sources"],dict) or not isinstance(row["text"],str):
            raise ValueError("Invalid memory record")
        rows[k] = row
    return rows

def save(root, topic, updates, sources):
    if not KEY.fullmatch(topic) or not updates or set(updates)-FILES.keys():
        raise ValueError("Invalid topic or field")
    if not sources and set(updates).intersection(("architecture","issue","check")):
        raise ValueError("Evidence fields need a source file")
    snap = {n:fingerprint(root,n) for n in sorted(set([VERSION,*sources]))}
    if None in snap.values():
        raise ValueError("Missing source")
    loc = safe(root,"Docs/AI/Memory")
    loc.mkdir(parents=True,exist_ok=True)
    lock = safe(root,"Docs/AI/Memory/.writing")
    lock.touch(exist_ok=False)
    changes = []
    try:
        ref = branch(root)
        for field,text in updates.items():
            if not isinstance(text,str) or not text.strip() or len(text)>1200 or len(text.splitlines())!=1:
                raise ValueError("Use one concise line per field, 1200 characters maximum")
            title = FILES[field]
            path = safe(root,"Docs/AI/Memory/"+title+".md")
            rows = read(path,title)
            row = dict(topic=topic,text=text.strip(),branch=ref,sources=snap)
            if row==rows.get(topic):
                continue
            rows[topic] = row
            payload = "# "+title+"\n\n"+"".join("- "+json.dumps(rows[k],ensure_ascii=False)+"\n" for k in sorted(rows))
            changes.append((path,payload))
        for path,payload in changes:
            with tempfile.NamedTemporaryFile(dir=loc,delete=False) as f:
                tmp = Path(f.name)
                f.write(payload.encode("utf8"))
            try:
                os.replace(tmp,path)
            finally:
                tmp.unlink(missing_ok=True)
    finally:
        lock.unlink()
    return [p.name for p,_ in changes]

def resume(root, topic, fields, limit):
    if not KEY.fullmatch(topic) or limit<200 or limit>20000:
        raise ValueError("Invalid topic or character limit")
    if safe(root,"Docs/AI/Memory/.writing").exists():
        raise ValueError("Memory write in progress or interrupted")
    cache = {}
    ref = branch(root)
    lines = []
    for field in fields:
        title = FILES[field]
        rows = read(safe(root,"Docs/AI/Memory/"+title+".md"),title)
        for key in dict.fromkeys(("shared",topic)):
            if key not in rows:
                continue
            row = rows[key]
            drift = ["branch"] if row["branch"]!=ref else []
            for n,h in row["sources"].items():
                if n not in cache:
                    cache[n] = fingerprint(root,n)
                if cache[n]!=h:
                    drift.append(n)
            label = key+"."+field
            if drift:
                lines.append(label+" STALE recheck "+", ".join(drift))
            else:
                lines.append(label+" "+row["text"])
    if not lines:
        return "NO MATCH. Inspect current project and ask for missing decisions."
    result = "\n".join(lines)
    if len(result)>limit:
        raise ValueError("Budget exceeded. Select --fields or increase --limit. No partial handoff returned.")
    return result

def scan(root):
    assets=safe(root,"Assets")
    found=[]
    pending=[assets]
    checked=0
    while pending:
        folder=pending.pop()
        for item in folder.iterdir():
            checked+=1
            if checked>120 or item.is_symlink() or linked(item):
                return "Inventory incomplete. Use focused project search."
            if item.is_dir():
                pending.append(item)
            elif item.suffix.lower() in {".cs",".unity",".prefab",".asmdef",".asset",".asmref",".inputactions"}:
                found.append(item.relative_to(root).as_posix())
                if len(found)>24 or sum(map(len,found))>900:
                    return "Large project. Use focused project search."
    return sorted(found)


def inventory(root):
    paths=scan(root)
    if isinstance(paths,str):
        return paths
    return "Asset paths (selected extensions, excludes packages): "+json.dumps(paths,ensure_ascii=False)

def wiring(text):
    if not re.search(r"(?m)^--- !u!\d+ &-?\d+",text):
        raise ValueError("Unrecognized Unity YAML")
    out=[]
    omit=False
    for line in text.splitlines():
        if line.startswith("---"):
            match=re.fullmatch(r"--- !u!(\d+) &-?\d+(?: stripped)?",line)
            if not match:
                raise ValueError("Unsupported document boundary")
            omit=match[1] in {"29","104","157","196"}
        if omit or re.fullmatch(r"  m_(?:CorrespondingSourceObject|PrefabInstance|PrefabAsset): \{fileID: 0\}",line):
            continue
        if line in ("  m_ObjectHideFlags: 0","  m_EditorHideFlags: 0","  m_EditorClassIdentifier: ","  m_Name: "):
            continue
        out.append(line)
    return "\n".join(out)

def evidence(root, selected=()):
    paths=list(dict.fromkeys(selected)) if selected else scan(root)
    if isinstance(paths,str):
        return paths
    if not paths or len(paths)>24:
        return "No bounded evidence set. Inspect current files directly."
    sections=[]
    size=0
    for name in paths:
        if not name.startswith("Assets/") or Path(name).suffix.lower() not in {".cs",".unity",".prefab",".asmdef",".asmref",".asset",".inputactions"}:
            raise ValueError("Expected project asset path")
        p=safe(root,name)
        try:
            if p.stat().st_size>65536:
                raise ValueError("Large file")
            body=p.read_text(encoding="utf-8-sig")
            if "\x00" in body:
                raise ValueError("Binary")
            if p.suffix.lower() in {".unity",".prefab"}:
                body=wiring(body)
            if p.suffix.lower()==".cs":
                meta=safe(root,name+".meta")
                match=None
                if meta.is_file() and meta.stat().st_size<16384:
                    match=re.search(r"(?m)^guid: ([0-9a-fA-F]{32})$",meta.read_text(encoding="utf-8-sig"))
                name+=" guid="+(match[1] if match else "unknown")
            block=name+"\n"+body
        except (OSError,ValueError):
            block="INSPECT DIRECTLY "+name
        if size+len(block)>20000:
            block="INSPECT DIRECTLY "+name
        sections.append(block)
        size+=len(block)
    scope="Selected paths" if selected else "Small Assets inventory"
    return scope+" only. No packages, import settings, or scene lighting/render/navmesh/occlusion settings. Verify omissions if relevant.\n"+"\n".join(sections)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("action",choices=["resume","save","topics"])
    p.add_argument("topic",nargs="?")
    mode=p.add_mutually_exclusive_group()
    mode.add_argument("--inventory",action="store_true")
    mode.add_argument("--evidence",action="store_true")
    p.add_argument("--asset",action="append",default=[])
    p.add_argument("--root",default=".")
    p.add_argument("--fields",choices=FILES,nargs="+",default=ORDER)
    p.add_argument("--limit",type=int,default=3000)
    p.add_argument("--source",action="append",default=[])
    for key in FILES:
        p.add_argument("--"+key)
    a=p.parse_args()
    if a.asset and not a.evidence:
        p.error("--asset requires --evidence")
    root=project(a.root)
    if a.action=="topics":
        keys=set()
        for title in FILES.values():
            keys.update(read(safe(root,"Docs/AI/Memory/"+title+".md"),title))
        print(" ".join(sorted(keys)) or "No saved topics")
        return
    if not a.topic:
        p.error("Topic required")
    if a.action=="resume":
        print(resume(root,a.topic,a.fields,a.limit))
        if a.evidence:
            print(evidence(root,a.asset))
        if a.inventory:
            print(inventory(root))
    else:
        print(json.dumps(save(root,a.topic,{k:getattr(a,k) for k in FILES if getattr(a,k) is not None},a.source)))

if __name__=="__main__":
    try:
        main()
    except (ValueError,OSError,KeyError,TypeError,AttributeError) as e:
        sys.exit("Memory unavailable: "+str(e))

