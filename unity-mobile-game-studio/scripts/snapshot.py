import argparse,json,os,shutil,sys
from pathlib import Path
from studio import project,backup,verify,inside,digest,linked,read

def collect(root):
    items=[]
    excludes=[]
    def fail(error):
        raise error
    for category in ("Assets","ProjectSettings","Packages","Docs"):
        sub=root/category
        if sub.is_symlink() or (sub.exists() and linked(sub)):
            raise ValueError("Linked source root requires manual review")
        if not sub.exists():
            if category!="Docs":
                raise ValueError("Required source directory missing: "+category)
            continue
        if not sub.is_dir():
            raise ValueError("Invalid source directory")
        for folder,dirs,names in os.walk(sub,onerror=fail):
            for name in dirs+names:
                if linked(Path(folder)/name):
                    raise ValueError("Inspect linked sources separately")
            for name in names:
                p=Path(folder)/name
                rel=p.relative_to(root).as_posix()
                low=rel.lower().removesuffix(".meta")
                if Path(low).stem in ("credentials","secret","secrets","password","service-account","serviceaccount","google-services","googleservice-info") or Path(low).name.startswith((".env","service-account-","credentials-")) or low.endswith((".p8",".key",".pem",".jks",".p12",".pfx",".mobileprovision",".keystore")):
                    excludes.append(rel)
                else:
                    items.append(rel)
    return sorted(items),sorted(excludes)

def source(root,dest,write):
    items,excluded=collect(root)
    plan=backup(root,dest,items,False)
    free=shutil.disk_usage(next(p for p in dest.parents if p.exists())).free
    if free<plan["bytes"]:
        raise ValueError("Insufficient free space")
    if not write:
        return dict(plan,excluded=excluded,free=free)
    result=backup(root,dest,items,True)
    if (items,excluded)!=collect(root):
        raise ValueError("File list changed during snapshot")
    manifest=json.loads(read(dest/"BackupManifest.json"))
    for rel,value in manifest.items():
        if digest(inside(root,rel))!=value:
            raise ValueError("Source drift after copy. Do not restore as a consistent snapshot.")
    scope=dict(excluded=excluded,scope="Partial with exclusions" if excluded else "Assets, Packages, ProjectSettings and available Docs")
    with (dest/"SnapshotScope.json").open("x",encoding="utf8") as stream:
        json.dump(scope,stream,indent=2)
    return dict(result,**scope)

def recover(folder,destination,write):
    verify(folder)
    if destination.exists() or destination.is_symlink() or destination.is_relative_to(folder):
        raise ValueError("Use a fresh isolated restore directory")
    manifest=json.loads(read(folder/"BackupManifest.json"))
    sources={}
    for rel in manifest:
        if Path(rel).as_posix()!=rel or rel in ("",".") or ".." in Path(rel).parts:
            raise ValueError("Invalid manifest name")
        sources[rel]=inside(folder,rel+".original")
    if not write:
        return dict(dryRun=True,paths=list(sources))
    destination.mkdir(parents=True,exist_ok=False)
    for rel,p in sources.items():
        target=destination/rel
        target.parent.mkdir(parents=True,exist_ok=True)
        with p.open("rb") as f,target.open("xb") as g:
            shutil.copyfileobj(f,g)
        if digest(target)!=manifest[rel]:
            raise ValueError("Restored hash mismatch")
    return dict(restored=len(sources),path=str(destination))

if __name__=="__main__":
    parser=argparse.ArgumentParser(description="Review source snapshot or isolated restore. Never overwrites a directory.")
    parser.add_argument("action",choices=["source","recover"])
    parser.add_argument("input",type=Path)
    parser.add_argument("new_folder",type=Path)
    parser.add_argument("--write",action="store_true")
    a=parser.parse_args()
    try:
        if a.new_folder.is_symlink():
            raise ValueError("Do not use a link destination")
        dest=a.new_folder.resolve()
        print(json.dumps(source(project(a.input),dest,a.write) if a.action=="source" else recover(a.input.resolve(strict=True),dest,a.write),indent=2))
    except (ValueError,OSError,StopIteration) as e:
        sys.exit("Snapshot failed: "+str(e))
