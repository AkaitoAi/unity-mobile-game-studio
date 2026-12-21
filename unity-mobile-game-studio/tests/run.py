import argparse,subprocess,sys
from pathlib import Path

if __name__=="__main__":
    p=argparse.ArgumentParser(description="Fail-fast local studio verification. No device calls or project changes.")
    p.add_argument("--distribution",type=Path)
    p.add_argument("--editor",type=Path,action="append",default=[])
    a=p.parse_args()
    here=Path(__file__).resolve().parent
    root=here.parent
    scripts=[[here/x] for x in ["check.py","test_studio.py","test_health.py","test_audit.py","test_extra.py","test_memory.py"]]
    scripts.append([root/"scripts/mobile/test_mobile.py"])
    if a.distribution:
        scripts.extend([[here/"test_installer.py",a.distribution.resolve()],[a.distribution.resolve()/"install.py"]])
    for editor in a.editor:
        scripts.append([here/"compile_examples.py",editor.resolve()])
    for s in scripts:
        r=subprocess.run([sys.executable,"-B",*s])
        if r.returncode:
            sys.exit("Failed "+str(s[0]))
    print("Passed",len(scripts),"test groups. See individual coverage and separate runtime gates.")
