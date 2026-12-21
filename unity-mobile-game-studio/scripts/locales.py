import argparse,csv,collections,json,re,string
from pathlib import Path

def tokens(s):
    return collections.Counter((field,fmt,conv) for _,field,fmt,conv in string.Formatter().parse(s) if field is not None)

def audit(path,glyphs=None):
    with path.open(encoding="utf-8-sig",newline="") as f:
        data=csv.reader(f)
        header=next(data,[])
        if len(header)<2 or header[:2]!=["key","en"] or len(set(header))!=len(header) or any(not x.strip() for x in header):
            raise ValueError("Use unique key,en,locale... columns")
        keys=set()
        found=[]
        filled=collections.Counter()
        for n,row in enumerate(data,2):
            if len(row)!=len(header):
                raise ValueError("Column count mismatch at row "+str(n))
            key=row[0].strip()
            if not key or key in keys:
                found.append([n,key,"key","duplicate or empty key"])
                continue
            keys.add(key)
            try:
                expected=tokens(row[1])
            except ValueError:
                expected=None
            for locale,text in zip(header[1:],row[1:]):
                if not text.strip():
                    found.append([n,key,locale,"missing translation"])
                    continue
                filled[locale]+=1
                try:
                    actual=tokens(text)
                    if actual!=expected:
                        found.append([n,key,locale,"placeholder mismatch"])
                except ValueError:
                    found.append([n,key,locale,"invalid braces"])
                if glyphs is not None:
                    missing=sorted(set(text)-glyphs-set(" \r\n\t"))
                    if missing:
                        found.append([n,key,locale,["U+%04X"%ord(c) for c in missing]])
        if not keys:
            raise ValueError("No nonempty keys")
    return dict(keys=len(keys),coverage={k:filled[k]/len(keys) for k in header[1:]},issues=found,limit="Simple brace tokens and an optional exported character set. Verify actual shaping, Smart Strings, plural rules and layout in game.")

if __name__=="__main__":
    p=argparse.ArgumentParser(description="Validate key,en,locale CSV with optional UTF-8 character coverage")
    p.add_argument("csv",type=Path)
    p.add_argument("--characters",type=Path)
    a=p.parse_args()
    try:
        out=audit(a.csv,set(a.characters.read_text(encoding="utf8")) if a.characters else None)
        print(json.dumps(out,indent=2))
        raise SystemExit(3 if out["issues"] else 0)
    except (OSError,ValueError,csv.Error) as e:
        p.error(str(e))
