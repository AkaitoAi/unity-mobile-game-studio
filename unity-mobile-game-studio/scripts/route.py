import argparse,json,re
from pathlib import Path
RULES={
    "content":r"naming|sprite|prefab variant|2d\b|material|dotween|cinemachine",
    "transactions":r"economy|transaction|currency|migration|progression",
    "automation":r"scan|device|automation|install|diagnostic|profil",
    "git-recovery":r"backup|snapshot|rollback|recover|git\b",
    "optional-networking":r"multiplayer|networking|photon|fishnet|netcode",
    "work":r"new game|nayi|nai game|health audit|bug|fix|update|stuck|dead|freeze|crash|anr\b|band|issue",
    "engineering/architecture":r"architect|structure|refactor|asmdef|new game|nayi game",
    "engineering/patterns":r"pattern|strategy|factory|state machine|singleton",
    "engineering/csharp":r"code|c#|async|allocation|gc\b|linq",
    "save":r"save|inventory|progress|unlock|reward|currency|mission|migration",
    "editor":r"prefab|reskin|replace|asset|import|swap|reference|inspector|editor",
    "safety":r"git|backup|delete|restore|install|migration|rename",
    "mobile/performance":r"perf|fps|frame spikes?|slow|lag\b|optim|memory|heat|spike|stutter|gc\b",
    "mobile/platforms":r"android|\bios\b|iphone|build|release|apk|xcode",
    "mobile/tools":r"adb|device|profil|benchmark|roslyn|compile|apk",
    "mobile/qa":r"test|crash|anr\b|regression|qa\b",
    "studio/design":r"boring|loop|design|mission|level|progress|retention|economy",
    "studio/genres":r"genre|racing|puzzle|tycoon|open.world|2d\b|new game|nayi game",
    "studio/motion":r"rcc|car\b|vehicle|flip|steer|camera|invector|controlfreak|input|movement|driv|touch",
    "studio/world":r"npc|traffic|gley|combat|shoot|enemy|police|open.world",
    "studio/feel":r"juice|polish|feel|feedback|animation|vfx|haptic",
    "studio/interface":r"\bui\b|ux\b|button|canvas|layout|accessibility|localiz|panel",
    "studio/art":r"graphic|light|shader|visual|premium|reskin|environment",
    "studio/audio":r"audio|sfx|music|sound",
    "studio/story":r"dialog|story|cutscene|cinematic|timeline"
}
def route(prompt):
    return [k+".md" for k,v in RULES.items() if re.search(v,prompt,re.I)] or ["router.md"]
if __name__=="__main__":
    parser=argparse.ArgumentParser(description="Suggest relevant topics without executing project actions")
    parser.add_argument("request")
    paths=[Path("references")/p for p in route(parser.parse_args().request)]
    if any(not (Path(__file__).resolve().parents[1]/p).is_file() for p in paths):
        parser.error("Incomplete reference installation")
    print(json.dumps([p.as_posix() for p in paths]))
