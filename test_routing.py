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
    old=b'## Mandatory Unity skill routing\r\n\r\nFor every Unity task, including short questions, Roman Urdu requests, read-only reviews and tasks implied by Unity project context, first read and apply the global unity-mobile-game-studio skill. This includes Unity C#, scenes, prefabs, design, UI, RCC, Invector, Gley, ControlFreak, profiling, builds and testing. Do this even when the skill is missing from the visible catalog or descriptions are truncated. No explicit skill mention is required.\r\n\r\nBefore project inspection, recommendations or edits, use a file-reading tool to read the full SKILL.md from the skills/unity-mobile-game-studio directory under CODEX_HOME, falling back to ~/.codex/skills/unity-mobile-game-studio/SKILL.md. In PowerShell the default read is Get-Content -Raw -LiteralPath "$HOME/.codex/skills/unity-mobile-game-studio/SKILL.md". Use the loaded instructions for subsequent Unity tasks in the same session, refreshing if changed or no longer in context. Load only relevant references. Follow the existing content replacement rule for swaps. Respect project instructions, protected systems and task scope. For non-mobile Unity work use only applicable guidance. If the file cannot be read, disclose the failure and do not claim activation. Skip this route for unrelated tasks.\r\n'
    f.write_bytes(old)
    assert not call("--check-routing")["local_reads"]
    assert Path(call("--enable-routing")["backup"]).read_bytes()==old
    assert call("--check-routing")["local_reads"]
    assert f.read_bytes().endswith(old)
    f.write_text("## Mandatory Unity skill routing\ncustom")
    call("--enable-routing",False)
    (home/"AGENTS.override.md").write_text("Custom")
    call("--check-routing",False)
    print("Routing checks passed")

