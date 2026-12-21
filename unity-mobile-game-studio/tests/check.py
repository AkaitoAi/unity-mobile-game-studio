import ast,re,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/"scripts"))
from route import route,RULES

def check(ok,msg):
    if not ok:
        raise ValueError(str(msg))

front=(root/"SKILL.md").read_text(encoding="utf8").split("---",2)
check(len(front)==3 and not front[0].strip(),"Missing frontmatter")
check(re.search(r"(?m)^name: unity-mobile-game-studio$",front[1]),"Skill name mismatch")
check(re.search(r"(?m)^description: .{50,}",front[1]),"Missing trigger description")
check("$unity-mobile-game-studio" in (root/"agents/openai.yaml").read_text(encoding="utf8"),"UI invocation")
links=0
for p in root.rglob("*"):
    if not p.is_file() or "__pycache__" in p.parts:
        continue
    s=p.read_text(encoding="utf-8-sig")
    check(s.strip(),p)
    check(not re.search(r"(?i)\b[a-z]:[\\/](?!/)|/(?:Users|home)/[^/]+/",s),p)
    if p.suffix==".py":
        ast.parse(s)
    if p.suffix==".md":
        for link in re.findall(r"\]\(([^)]+)\)",s):
            if link.startswith(("http://","https://","#")):
                continue
            target=(p.parent/link.split("#")[0]).resolve()
            check(target.is_relative_to(root) and target.is_file(),(p,link))
            links+=1
    if p.suffix==".cs":
        check("//" not in s and "/*" not in s,p)
for path in RULES:
    check((root/"references"/(path+".md")).is_file(),path)
cases={"RCC flip hoti hai":"studio/motion","UI button":"studio/interface","game boring hai":"studio/design","Android FPS":"mobile/performance","git backup":"safety","save migration":"save","cutscene skip":"studio/story","crash":"mobile/qa","code structure":"engineering/architecture","asset swap":"editor","gley traffic jam":"studio/world","unknown":"router"}
for prompt,ref in cases.items():
    check(ref+".md" in route(prompt),prompt)
print("Local links",links,"routes",len(cases),"OK")

