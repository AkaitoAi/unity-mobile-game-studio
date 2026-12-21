import argparse,json,re
from pathlib import Path

def diagnostics(path):
    seen=set()
    found=[]
    pattern=re.compile(r"(?P<file>[^()\r\n]+)\((?P<line>\d+)(?:,(?P<column>\d+))?\)\s*:\s*(?P<level>error|warning)\s+(?P<code>[A-Z]+\d+)",re.I)
    with path.open(encoding="utf-8-sig",errors="replace") as stream:
        for n,line in enumerate(stream,1):
            m=pattern.search(line)
            if m:
                item=m.groupdict()
                item["file"]=item["file"].replace("\\","/").split("/Assets/")[-1].strip()
            else:
                m=re.search(r"\b(error|warning)\s+([A-Z]+\d+)\b",line,re.I)
                if not m:
                    continue
                item=dict(file=None,line=None,column=None,level=m[1],code=m[2])
            key=tuple(item.values())
            if key not in seen:
                seen.add(key)
                found.append(dict(item,logLine=n))
    return dict(diagnostics=found,firstError=next((i for i in found if i["level"].lower()=="error"),None),limit="Diagnostic locations only. Inspect first relevant message in private log. No matches does not establish compile success.")

if __name__=="__main__":
    p=argparse.ArgumentParser(description="Extract unique compiler locations without echoing source lines")
    p.add_argument("log",type=Path)
    a=p.parse_args()
    try:
        results=diagnostics(a.log)
        print(json.dumps(results,indent=2))
        raise SystemExit(3 if results["firstError"] else 0)
    except OSError as e:
        p.error(str(e))
