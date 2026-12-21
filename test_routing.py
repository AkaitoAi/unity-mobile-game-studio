import os,sys,subprocess,tempfile,json
from pathlib import Path
with tempfile.TemporaryDirectory() as t:
    home=Path(t)
    def call(flag,ok=True):
        r=subprocess.run([sys.executable,"-B",str(Path(__file__).resolve().with_name("install.py")),flag],env=dict(os.environ,CODEX_HOME=t),capture_output=True,text=True)
        assert (r.returncode==0)==ok,(r.stdout,r.stderr)
        if ok:return json.loads(r.stdout)
    call("--install")
    call("--check-routing",False)
    f=home/"AGENTS.md"
    orig="Local rules ā".encode()
    f.write_bytes(orig)
    assert Path(call("--enable-routing")["backup"]).read_bytes()==orig
    data=f.read_bytes()
    assert data.endswith(orig)
    call("--enable-routing")
    assert f.read_bytes()==data
    call("--check-routing")
    f.write_text("## Mandatory Unity skill routing\ncustom")
    call("--enable-routing",False)
    (home/"AGENTS.override.md").write_text("Custom")
    call("--check-routing",False)
    print("Routing checks passed")

