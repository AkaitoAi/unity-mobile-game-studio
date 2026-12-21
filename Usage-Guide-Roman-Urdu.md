# Skill ka istemal

Apna Unity project open karein ya project root batayein. Agar ek se zyada Unity skills installed hain to exact naam use karein.

## Copy karne ke liye prompts

- $unity-mobile-game-studio Is project ka read-only health audit karo. Critical issues pehle batao. Koi file change na karo.
- $unity-mobile-game-studio Low-end phone ke liye original driving game ka playable prototype banao. Pehle driving aur parking loop validate karo.
- $unity-mobile-game-studio RCC vehicle se exit ke baad player move nahi karta. Scene wiring aur input transfer check karke root cause fix karo.
- $unity-mobile-game-studio Garage UI polish karo. Existing references preserve karo aur phone aur tablet par actual layout compare karo.
- $unity-mobile-game-studio Connected test device par city route ka baseline lo, bottleneck optimize karo aur same route dobara measure karo.
- $unity-mobile-game-studio Release readiness verify karo. Publish nahi karna.

## Result kaise samjhein

Compile pass ka matlab gameplay verified hona nahi hai. Play Mode, device aur regression results alag check karein. Agar aap sirf advice chahte hain to read-only likhein. Detailed project reports Docs/AI/ mein milengi jab file updates allowed hon. Existing plugin versions, SDKs aur saved progress preserve ki jayegi.

## Update aur audit

13 rounds ki mapping references/coverage.md mein hai. Commands ki complete list references/automation.md mein hai. Skill directory se python -B tests/run.py local checks chalata hai. python -B scripts/plan.py "meri Android game ka FPS low hai" se workflow aur verification steps milte hain. scripts/inspect_project.py PROJECT --area serialized se missing local references ke candidates milte hain. Reusable balance input templates/economy.json mein hai.

## Commands

Skill folder se python scripts/route.py "RCC car flip" relevant references suggest karega. python scripts/studio.py env local tools dikhayega. python scripts/health.py PROJECT static audit ka draft deta hai. PROJECT ki jagah apne project ka quoted path dein. Findings ko Unity mein verify karein. Backup ka default dry run hai. Physical backup ke liye project se bahar naya trusted folder chahiye.

## Automatic Unity routing

Install ya upgrade ke baad agar har Unity task par skill load karwana chahte hain to pehle [global rule](unity-mobile-game-studio/references/global-routing.md) dekhein. Pehli command global AGENTS.md ka backup bana kar rule add karti hai. Doosri sirf configuration verify karti hai.

    python install.py --enable-routing
    python install.py --check-routing

Naya session khol kar skill ka naam diye baghair Unity ka sawal poochein aur SKILL.md ka successful read check karein. Rollback ke liye sirf added section hatayein ya baad ki changes compare karke backup restore karein.
