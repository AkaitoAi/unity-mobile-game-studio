import argparse,collections,json,re,sys
from pathlib import Path
from studio import project,scan,read,digest

def detail(root,report):
    data={}
    ids={}
    materials=collections.defaultdict(list)
    for name in report["inventory"].get(".asmdef",[]):
        f=root/name
        try:
            config=json.loads(read(f))
            node=config["name"]
            if not isinstance(node,str) or not isinstance(config.get("references",[]),list):
                raise ValueError()
            if node in data:
                report["signals"].append(dict(path=name,signal="duplicate assembly name"))
            data[node]=config.get("references",[])
            meta=Path(str(f)+".meta")
            if meta.exists():
                m=re.search(r"(?m)^guid:\s*([a-f0-9]{32})",read(meta))
                if m:
                    ids["GUID:"+m[1]]=node
        except (KeyError,TypeError,ValueError):
            report["signals"].append(dict(path=name,signal="check assembly JSON"))
    edge={n:[ids.get(t,t) for t in targets if isinstance(t,str)] for n,targets in data.items()}
    cycles=[]
    seen=set()
    def visit(n,trail):
        if n in trail:
            cycles.append(trail[trail.index(n):]+[n])
        elif n not in seen and n in edge:
            seen.add(n)
            for t in edge[n]:
                visit(t,trail+[n])
    for n in edge:
        visit(n,[])
    for name in report["inventory"].get(".mat",[]):
        materials[digest(root/name)].append(name)
    report.update(assemblyEdges=edge,cycles=cycles,identicalMaterialFiles=[v for v in materials.values() if len(v)>1])
    return report

def render(data):
    safe=lambda v:str(v).replace("|","/").replace("\n"," ").replace("<","&lt;").replace(">","&gt;")
    lines=["# Unity project health triage","",safe(data["version"]),"","Read-only static snapshot. Confirm severity and ownership in the Editor. No runtime verification.","","## Coverage",""]
    for ext,paths in data["inventory"].items():
        lines.append("- "+safe(ext)+" files "+str(len(paths)))
    lines+=["- Package declarations "+str(len(data["packages"])),"- References outside indexed metadata "+str(len(data["outsideAssetsOrUnresolved"])),"","## Integrity candidates",""]
    for g,paths in data["duplicateGUIDs"].items():
        lines.append("- "+g+" "+safe(paths))
    for cycle in data["cycles"]:
        lines.append("- "+safe(" → ".join(cycle)))
    for names in data["identicalMaterialFiles"]:
        lines.append("- Check actual usage before merging "+safe(names))
    lines+=["","## Review signals","","| Location | Candidate |","|---|---|"]
    for issue in data["signals"]:
        lines.append("| "+safe(issue["path"])+" "+str(issue.get("line",""))+" | "+safe(issue["signal"])+" |")
    lines+=["",data["limits"],"","Next verify hierarchy, UnityEvents and active profile, then classify Critical, Errors and Warnings with evidence and owners."]
    return "\n".join(lines)

if __name__=="__main__":
    p=argparse.ArgumentParser(description="Review assembly graph and report static health on stdout")
    p.add_argument("root")
    p.add_argument("--json",action="store_true")
    a=p.parse_args()
    try:
        r=project(a.root)
        report=detail(r,scan(r))
        sys.stdout.reconfigure(encoding="utf8")
        print(json.dumps(report,indent=2) if a.json else render(report))
    except (ValueError,OSError,IndexError,TypeError) as e:
        sys.exit(str(e))
