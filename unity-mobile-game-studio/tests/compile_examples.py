import argparse,os,subprocess,tempfile,sys
from pathlib import Path

def check(editor):
    data=editor.resolve(strict=True).parent/"Data"
    if editor.parent.name=="MacOS":
        data=editor.parents[1]
    suffix=".exe" if os.name=="nt" else ""
    host=data/"NetCoreRuntime"/("dotnet"+suffix)
    csc=data/"DotNetSdkRoslyn/csc.dll"
    mono=data/"MonoBleedingEdge/bin"/("mono"+suffix)
    lib=data/"MonoBleedingEdge/lib/mono/4.7.1-api"
    engine=data/"Managed/UnityEngine"
    refs=[lib/(n+".dll") for n in ("mscorlib","System","System.Core")]+[lib/"Facades/netstandard.dll"]
    refs+=sorted(engine.glob("UnityEngine*.dll"))+sorted(engine.glob("UnityEditor*.dll"))
    if not all(p.is_file() for p in [host,csc,mono,*refs]) or not engine.is_dir():
        raise ValueError("This Editor layout needs a version-matched compiler adapter")
    examples=Path(__file__).resolve().parents[1]/"examples"
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        def compile_to(name,files,extra=()):
            dest=d/name
            args=[host,csc,"-nologo","-noconfig","-nostdlib","-target:"+("exe" if name.endswith(".exe") else "library"),"-out:"+str(dest)]
            if any(part.startswith("6000.4.") for part in data.parts):
                args.append("-define:UNITY_6000_4_OR_NEWER")
            args+=["-r:"+str(p) for p in refs+list(extra)]
            args+=list(files)
            subprocess.run(args,cwd=d,check=True)
            return dest
        runtime=compile_to("Runtime.dll",[f for f in examples.glob("*.cs") if f.name!="Tests.cs"])
        compile_to("Studio.Editor.dll",(examples/"Editor").glob("*.cs"),[runtime])
        compile_to("Checks.dll",(examples/"Checks").glob("*.cs"),[runtime])
        program=compile_to("Tests.exe",[examples/"Tests.cs"],[runtime])
        subprocess.run([mono,program],cwd=d,check=True)
if __name__=="__main__":
    p=argparse.ArgumentParser(description="Compile isolated samples with a trusted Unity Editor toolchain and execute the pure tests")
    p.add_argument("editor",type=Path)
    try:
        check(p.parse_args().editor)
    except (OSError,ValueError,subprocess.CalledProcessError) as e:
        sys.exit(str(e))

