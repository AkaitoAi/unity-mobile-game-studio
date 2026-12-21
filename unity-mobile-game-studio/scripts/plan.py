import argparse,re,json
from pathlib import Path
from route import route
STEPS={
    "new":("Define one player verb, failure and restart.","Validate one playable slice before production.","First unaided attempt and representative device cost."),
    "update":("Map affected owners, serialized references and old saves.","Extend the existing entry point incrementally.","Prior progress survives restart and interruption."),
    "bug":("Reproduce and record the first divergent writer.","Compare a passing sibling and repair the origin.","Original failure, related paths and interrupted retry."),
    "feature":("Define benefit, scope and observable outcome.","Inspect current owner, integrate data, feedback and cleanup.","Success, failure, repeat and lifecycle interruption."),
    "performance":("Capture a representative baseline.","Change one measured bottleneck.","Matched traces, tail cost, memory and visual parity."),
    "content":("Map source, GUID, overrides and dynamic references.","Stage the replacement and preserve bindings.","Compare poses, controls, collisions and render cost."),
    "review":("Record scope, revision and read-only constraints.","Separate measured failures from candidates.","Rank Critical, Errors and Warnings with evidence."),
    "design":("Define a player promise and friction hypothesis.","Research references and prototype one change.","Capture feedback, readability and performance."),
    "build":("Confirm platform, profile, signing boundary and space.","Validate scenes, dependencies, compiler and output.","Check artifact and distinguish install from launch."),
    "test":("Define fixture, device and pass criteria.","Exercise positive, negative and interrupted paths.","Report actual runs, blockers and missing hardware."),
    "release":("Collect revision, artifact identity and rollback plan.","Review QA gates, policy and save upgrade path.","Explicit approval before production signing or distribution."),
    "recovery":("Check Git state, modified files and snapshot mapping.","Verify hashes and restore in a new isolated folder.","Compare with revision and check serialized references.")
}
FLAGS=[
("release",r"release|publish|rollout"),("review",r"audit|review|inspect|read.only|sirf check"),
("recovery",r"backup|restore|rollback|recover"),("new",r"new game|na[yi]+ game|prototype|scratch"),
("performance",r"fps|frame spikes?|stutter|profil|optim|memory|lag\b|slow|performance|heat"),
("content",r"reskin|replace|swap|asset pack"),
("bug",r"anr\b|crash|bug|nahi|nai kar|dead|stuck|flip|error|fail|fix|jam|freeze"),
("build",r"build|apk|aab|xcode|gradle"),("test",r"install.*device|device.*install|test|verify|qa\b|benchmark"),
("design",r"polish|feel|boring|premium|redesign|design|graphics|art direction"),
("update",r"updat|migration|refactor|existing|structure|purani")]
EXTRA={"new":["work","studio/design","studio/genres","engineering/architecture"],"update":["work","safety"],"bug":["work","cases"],"feature":["work"],"performance":["mobile/performance","mobile/tools"],"content":["editor","safety"],"review":["work","tools"],"design":["studio/design","studio/feel"],"build":["mobile/platforms","mobile/tools"],"test":["mobile/qa"],"release":["mobile/platforms","mobile/qa","safety"],"recovery":["safety","tools"]}
def plan(request):
    tags=[k for k,r in FLAGS if re.search(r,request,re.I)] or ["feature"]
    read_only=bool(re.search(r"read[ -]?only|sirf (?:check|review|audit)|no edits|no changes|change (?:na|nahi) (?:kar|kr)",request,re.I))
    if read_only:
        tags=["review"]+[x for x in tags if x!="review"]
    docs=[x[:-3] for x in route(request) if x!="router.md"]
    if "studio/motion" in docs and re.search(r"rcc|vehicle|car\b|gaari",request,re.I):
        docs+=["studio/labs","studio/feel"]
    if "studio/interface" in docs:
        docs+=["editor","studio/presets"]
    if re.search(r"ios\b|iphone",request,re.I):
        docs+=["mobile/platforms","mobile/performance"]
    for k in tags:
        docs+=EXTRA[k]
    level=5 if "new" in tags else 4 if len(tags)>2 or any(k in tags for k in ("release","recovery")) else 3 if len(docs)>3 or tags==["feature"] else 2
    if re.search("single value|inspector value|sirf value",request,re.I) and len(tags)==1:
        level=1
    paths=["references/"+d+".md" for d in dict.fromkeys(docs)]
    if any(not (Path(__file__).resolve().parents[1]/p).is_file() for p in paths):
        raise ValueError("Broken reference route")
    return dict(primary=tags[0],also=tags[1:],suggestedComplexity=level,readFirst=paths[:3],asNeeded=paths[3:],readOnly=read_only,steps={k:STEPS[k] for k in (["review"] if read_only else tags)},authority="Advisory only. Check current instructions, permissions, project, Edit Mode and scope. No mutations are authorized by routing.")
if __name__=="__main__":
    p=argparse.ArgumentParser(description="Rank workflow, evidence and verification for Unity work")
    p.add_argument("request")
    print(json.dumps(plan(p.parse_args().request),indent=2))
