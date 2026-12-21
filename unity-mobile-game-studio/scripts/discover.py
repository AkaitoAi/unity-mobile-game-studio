import argparse,os,json,platform,shutil,re,sys
from pathlib import Path
from studio import environment,project,read,files

def discover(project_root=None,config=None,skills=(),editors=()):
    e=environment(config)
    version=None
    if project_root:
        raw=read(project(project_root)/"ProjectSettings/ProjectVersion.txt")
        found=re.search(r"(?m)^m_EditorVersion:\s*([A-Za-z0-9_.-]+)",raw)
        if not found:
            raise ValueError("Missing recorded Editor version")
        version=found[1]
    roots=list(map(Path,editors))
    if os.getenv("ProgramFiles"):
        roots.append(Path(os.environ["ProgramFiles"])/"Unity/Hub/Editor")
    roots.extend([Path("/Applications/Unity/Hub/Editor"),Path.home()/"Unity/Hub/Editor"])
    candidates=[]
    selected=e["paths"].get("unityEditor") or os.getenv("UNITY_EDITOR")
    if selected:
        candidates.append(Path(selected))
    for base in roots:
        if base.is_dir():
            for folder in base.iterdir():
                if folder.is_dir() and (not version or folder.name==version):
                    candidates.extend(folder/x for x in ("Editor/Unity.exe","Editor/Unity","Unity.app/Contents/MacOS/Unity"))
    e["editors"]=[]
    for p in dict.fromkeys(candidates):
        if p.is_file():
            data=p.parent/"Data" if p.parent.name!="MacOS" else p.parents[1]
            modules=data/"PlaybackEngines"
            bundled=modules/"AndroidPlayer/SDK/platform-tools"
            e["editors"].append(dict(path=str(p),versionInPath=version in p.parts if version else None,modules=sorted(x.name for x in modules.iterdir() if x.is_dir()) if modules.is_dir() else [],adb=shutil.which("adb",path=str(bundled))))
    e["requiredVersion"]=version
    e["skills"]=[]
    for r in skills:
        base=Path(r).expanduser().resolve(strict=True)
        if not base.is_dir():
            raise ValueError("Expected local skills directory")
        for f in files(base):
            if f.name=="SKILL.md" and re.search(r"unity|game|csharp|audio|profil|design|asset|animation|shader|mobile",str(f.relative_to(base)),re.I):
                e["skills"].append(str(f.relative_to(base)))
    e["limits"]="Candidate paths only. Verify Editor build, project identity, license and tool help. No discovered instructions executed."
    return e

if __name__=="__main__":
    p=argparse.ArgumentParser(description="Inventory installed tool candidates and optional skill roots")
    p.add_argument("--project")
    p.add_argument("--config")
    p.add_argument("--skills",action="append",default=[])
    p.add_argument("--hub",action="append",default=[])
    a=p.parse_args()
    try:
        print(json.dumps(discover(a.project,a.config,a.skills,a.hub),indent=2))
    except (OSError,ValueError,TypeError,AttributeError) as e:
        sys.exit(str(e))
