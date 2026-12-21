import argparse,collections,json,re,sys,shutil,subprocess
from pathlib import Path
from studio import project,files,linked,read,inside,git
from health import detail,scan

def clean(s):
    return re.sub(r'//[^\n]*|/\*.*?\*/|@"(?:""|[^"])*"|"(?:\\.|[^"\\])*"',lambda m:" "*len(m[0]) if "\n" not in m[0] else "\n"*m[0].count("\n"),s,flags=re.S)

def code(root,inventory):
    findings=[]
    types=collections.defaultdict(list)
    for rel in inventory.get(".cs",[]):
        text=clean(read(root/rel))
        for hit in re.finditer(r"\bclass\s+(\w+)",text):
            types[hit[1]].append(rel)
        for m in re.finditer(r"\bvoid\s+(Update|LateUpdate|FixedUpdate|OnGUI|OnCollision\w+|OnTrigger\w+)\s*\([^)]*\)\s*(\{|=>)",text):
            start=m.end()
            if m[2]=="=>":
                end=text.find(";",start)
            else:
                depth=1
                end=len(text)
                for brace in re.finditer(r"[{}]",text[start:]):
                    depth+=1 if brace[0]=="{" else -1
                    if not depth:
                        end=start+brace.start()
                        break
            body=text[start:end]
            if not body.strip():
                findings.append([rel,text.count("\n",0,start)+1,m[1],"empty callback"])
            for hit in re.finditer(r"\b(?:Find\w*|GetComponent\w*|Select|Where|OrderBy|ToList|ToArray|Instantiate|Destroy|Load|RaycastAll|OverlapSphere)\s*[(<]|Camera\.main|Debug\.Log\w*|\bnew\s+|\.materials?\b|string\.(?:Concat|Format)|\$\s{2,}",body):
                findings.append([rel,text.count("\n",0,start+hit.start())+1,m[1],hit[0].strip()])
        for event in set(re.findall(r"(\w+(?:\.\w+)*)\s*\.AddListener\(",text)):
            if not re.search(re.escape(event)+r"\s*\.Remove(?:All)?Listeners?\(",text):
                findings.append([rel,None,event,"check listener lifetime"])
        for ev,handler in re.findall(r"(\w+(?:\.\w+)*)\s*\+=\s*(\w+)\s*;",text):
            if handler[:1].isupper() and not re.search(re.escape(ev)+r"\s*-=\s*"+re.escape(handler)+r"\s*;",text):
                findings.append([rel,None,ev,"check unsubscribe "+handler])
    return dict(candidates=findings,sharedTypeNames={k:v for k,v in types.items() if len(v)>1},limit="Lexical hints. Resolve namespaces, conditional compilation, event types and allocations with Roslyn and Unity.")

def serialized(root,inventory):
    suspicious=[]
    calls=[]
    skipped=[]
    for key in (".unity",".prefab"):
        for rel in inventory.get(key,[]):
            ids=set()
            refs=[]
            owner=None
            with (root/rel).open("rb") as file:
                if b"%YAML" not in file.read(32):
                    skipped.append(rel)
                    continue
                file.seek(0)
                for n,b in enumerate(file,1):
                    header=re.match(rb"--- !u!\d+ &(-?\d+)",b)
                    if header:
                        owner=int(header[1])
                        if owner in ids:
                            suspicious.append([rel,n,owner,"duplicate local ID"])
                        ids.add(owner)
                    for match in re.finditer(rb"\{fileID:\s*(-?\d+)\s*\}",b):
                        target=int(match[1])
                        if target:
                            refs.append((n,owner,target))
                        elif b"m_Script:" in b or b"m_Component:" in b or b"- component:" in b:
                            suspicious.append([rel,n,owner,"null required reference"])
                    method=re.match(rb"\s*m_MethodName:\s*(\S+)",b)
                    if method:
                        calls.append([rel,n,owner,method[1].decode(errors="replace")])
            for n,owner,target in refs:
                if target not in ids:
                    suspicious.append([rel,n,owner,"unresolved local "+str(target)])
    return dict(candidates=suspicious,eventMethods=calls,binaryOrUnknown=skipped,limit="Inline local pointers only. Validate target, assembly signature and prefab overrides in the Editor.")

def safety(root):
    changes=git(root)
    signals=[]
    protected=re.compile(r"(?i)(?:^|/)(?:Packages|ProjectSettings|MaxMediation|AdmobManager|AdsController|Firebase|IAP)(?:/|\.|$)|\.(?:jks|p12|pfx|pem|keystore|p8)$")
    if changes is None:
        signals.append("No confirmed Git state. Snapshot affected originals.")
    else:
        signals.extend("Review protected or global change "+s for s in changes[1:] if protected.search(s[3:]))
    if (root/"Temp/UnityLockfile").exists():
        signals.append("Possible open Editor. Verify target instance and Edit Mode.")
    for p in ["Assets","ProjectSettings","Packages"]:
        if not (root/p).is_dir() or linked(root/p):
            signals.append("Check missing or linked root "+p)
    return dict(review=signals,git=changes,freeBytes=shutil.disk_usage(root).free,limit="Verify actual Editor, Play Mode, user edits, protected registry and approval independently.")

def inspect(root,area):
    if area=="safety":
        return safety(root)
    data=detail(root,scan(root))
    out={}
    if area in ("all","code"):
        out["code"]=code(root,data["inventory"])
    if area in ("all","serialized"):
        out["serialized"]=serialized(root,data["inventory"])
    if area in ("all","assets"):
        missing=[]
        meshes=[]
        for p in files(root/"Assets"):
            if p.suffix.lower()==".meta":
                continue
            rel=p.relative_to(root).as_posix()
            if not Path(str(p)+".meta").is_file():
                missing.append(rel)
            if p.suffix.lower() in (".fbx",".obj",".gltf",".glb",".blend",".dae"):
                meshes.append((p.stat().st_size,rel))
        out["assets"]=dict(missingMetadata=missing,meshSourcesByBytes=sorted(meshes,reverse=True),**{k:data[k] for k in ["duplicateGUIDs","imports","outsideAssetsOrUnresolved","identicalMaterialFiles","references"]})
    if area in ("all","project"):
        out["project"]={k:data[k] for k in ["version","assemblyEdges","cycles","inventory","pipelineHints","buildScenePaths","plugins","packages","counts"]}
    if area=="all":
        out["safety"]=safety(root)
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser(description="Read-only project, asset, source and serialized evidence")
    p.add_argument("project")
    p.add_argument("--area",choices=["all","project","code","serialized","assets","safety"],default="all")
    a=p.parse_args()
    try:
        print(json.dumps(inspect(project(a.project),a.area),indent=2))
    except (OSError,ValueError,IndexError,TypeError,subprocess.SubprocessError) as e:
        sys.exit(str(e))
