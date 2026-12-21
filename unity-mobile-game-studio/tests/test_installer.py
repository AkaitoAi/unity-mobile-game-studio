import argparse,sys,tempfile,subprocess,shutil,hashlib,json
from pathlib import Path

def exercise(base):
    with tempfile.TemporaryDirectory() as tmp:
        t=Path(tmp)
        package=t/"pack"
        name="unity-mobile-game-studio"
        src=package/name
        src.mkdir(parents=True)
        (src/"SKILL.md").write_bytes(b"new")
        (src/"config").write_bytes(b"paired")
        shutil.copyfile(base/"install.py",package/"install.py")
        sha=lambda b:hashlib.sha256(b).hexdigest()
        (package/"manifest.json").write_text(json.dumps(dict(version="fixture",files={"SKILL.md":sha(b"new"),"config":sha(b"paired")})))
        (package/"previous-1.0.0.json").write_text(json.dumps(dict(files={"SKILL.md":sha(b"previous")})))
        parent=t/"custom ū"/"skills"
        target=parent/name
        target.mkdir(parents=True)
        old=target/"SKILL.md"
        def run(flag,success=True):
            cmd=[sys.executable,"-B",str(package/"install.py"),"--skills-dir",str(parent),flag]
            r=subprocess.run(cmd,capture_output=True,text=True)
            if success!=(r.returncode==0):
                raise ValueError((r.stderr,r.stdout))
            if success:
                return json.loads(r.stdout)
        old.write_bytes(b"custom")
        run("--upgrade",False)
        if old.read_bytes()!=b"custom":
            raise ValueError("Local edit lost")
        old.write_bytes(b"previous")
        info=run("--upgrade")
        if (Path(info["backup"])/"SKILL.md").read_bytes()!=b"previous":
            raise ValueError("Original missing")
        run("--verify")
        run("--upgrade",False)
        run("--install",False)
        old.write_bytes(b"edited")
        run("--verify",False)
        print("Upgrade, snapshot, drift and overwrite checks OK")

if __name__=="__main__":
    p=argparse.ArgumentParser(description="Exercise a distribution installer using synthetic local packages")
    p.add_argument("distribution",type=Path)
    exercise(p.parse_args().distribution)
