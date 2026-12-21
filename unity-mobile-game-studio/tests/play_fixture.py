import argparse,json,re,shutil,subprocess,sys
from pathlib import Path

def prepare(dest,version):
    if not re.fullmatch(r"\d+\.\d+\.\d+f\d+",version):
        raise ValueError("Use the exact installed stable Editor version")
    if dest.exists() or dest.is_symlink():
        raise ValueError("Use a fresh path outside all projects")
    for parent in dest.resolve().parents:
        if (parent/"ProjectSettings/ProjectVersion.txt").exists() or (parent/"SKILL.md").exists():
            raise ValueError("Never nest inside a skill or Unity project")
    dest.mkdir(parents=True,exist_ok=False)
    tests=Path(__file__).resolve().parent
    examples=tests.parent/"examples"
    for name in ("Assets/Editor","ProjectSettings","Packages"):
        (dest/name).mkdir(parents=True)
    for source in examples.glob("*.cs"):
        if source.name!="Tests.cs":
            shutil.copyfile(source,dest/"Assets"/source.name)
    for source in (examples/"Editor").glob("*.cs"):
        shutil.copyfile(source,dest/"Assets/Editor"/source.name)
    shutil.copyfile(examples/"Checks/PanelSmoke.cs",dest/"Assets/PanelSmoke.cs")
    shutil.copyfile(tests/"StudioSmoke.cs",dest/"Assets/Editor/StudioSmoke.cs")
    (dest/"ProjectSettings/ProjectVersion.txt").write_text("m_EditorVersion: "+version+"\n")
    modules=["audio","ui","imgui","physics"]
    (dest/"Packages/manifest.json").write_text(json.dumps(dict(dependencies={"com.unity.modules."+m:"1.0.0" for m in modules})))
    (dest/"StudioSmoke.fixture").write_text("Dedicated test only")

if __name__=="__main__":
    p=argparse.ArgumentParser(description="Create a disposable project with built-in modules and optionally test it in a licensed Unity Editor")
    p.add_argument("new_folder",type=Path)
    p.add_argument("version")
    p.add_argument("--editor",type=Path)
    a=p.parse_args()
    try:
        dest=a.new_folder.resolve()
        if a.editor and (not a.editor.is_file() or a.version not in a.editor.resolve().parts):
            raise ValueError("Confirm matching version in the trusted Editor installation path")
        prepare(dest,a.version)
        if a.editor:
            result=subprocess.run([str(a.editor.resolve()),"-batchmode","-nographics","-projectPath",str(dest),"-logFile",str(dest/"smoke.log"),"-executeMethod","StudioSmoke.Begin"],timeout=300)
            if result.returncode or not (dest/"result.txt").is_file() or (dest/"result.txt").read_text()!="panel and nested pause passed":
                raise ValueError("Smoke test failed. Check private smoke.log and Editor exit "+str(result.returncode))
            log=(dest/"smoke.log").read_text(encoding="utf8",errors="replace")
            found=re.findall(r"(?m)^([A-Za-z0-9_.]+Exception:|.*?error CS\d+|Aborting batchmode)",log)
            if found:
                raise ValueError("Panel/pause assertions passed but inspect Editor log: "+str(found[:4]))
            print("Verified panel and nested pause in fixture Play Mode")
        else:
            print("Prepared only. No Editor executed.")
    except (ValueError,OSError,subprocess.TimeoutExpired) as e:
        sys.exit(str(e))
