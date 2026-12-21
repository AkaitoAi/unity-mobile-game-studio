# Doosre PC par installation

**Installer 1.1.5 aur skill 1.1.4**

Agar skill 1.1.4 installed hai to dobara install ya upgrade na karein. Naye installer se `python install.py --verify`, phir optional `python install.py --enable-routing` aur `python install.py --check-routing` chalayein. `direct_reads` true hona chahiye. Naya session kholein. [Local read order](Installation.md) dekhein. Personal topic files aur shell settings mein tabdeeli nahi hogi.

ZIP ko Unity project se bahar nayi directory mein extract karein. Python 3.10 ya newer chahiye. Extracted folder mein terminal khol kar ye commands chalayein.

    python install.py
    python install.py --install
    python install.py --verify

Windows par python ki jagah py bhi use kar sakte hain. Pehli command files aur destination check karti hai. Doosri separate skill install karti hai. Teesri installed files verify karti hai. Custom location ke liye har command ke saath --skills-dir aur skills parent ka path dein.

Naye session mein $unity-mobile-game-studio naam se invoke karein. Agar pehle se same naam ka folder hai to installer overwrite nahi karega. Stock 1.0.0, 1.1.0, 1.1.1, 1.1.2 ya 1.1.3 ko update karne ke liye pehle python install.py --compare se diff dekhein. Approval ke baad python install.py --upgrade aur phir python install.py --verify chalayein. Purani exact copy skills directory ke saath skill-backups mein preserve hoti hai. Locally edited version ko upgrade refuse hoga. Custom update se pehle existing copy ka verified backup banayein aur changes compare karein. Purani copy ko approval ke baad discovery directory se bahar rakh kar nayi install karein. Rollback ke liye purani copy aur uska manifest preserve karein. Kisi game ki Assets directory mein skill paste na karein.

## Automatic Unity routing

Install ya upgrade ke baad agar har Unity task par skill load karwana chahte hain to pehle [global rule](unity-mobile-game-studio/references/global-routing.md) dekhein. Pehli command global AGENTS.md ka backup bana kar rule add karti hai. Doosri sirf configuration verify karti hai.

    python install.py --enable-routing
    python install.py --check-routing

Naya session khol kar skill ka naam diye baghair Unity ka sawal poochein aur SKILL.md ka successful read check karein. Rollback ke liye sirf added section hatayein ya baad ki changes compare karke backup restore karein.

Upgrade ke baad local reader preference backup ke saath add karne ke liye `python install.py --enable-routing` aur verify karne ke liye `python install.py --check-routing` chalayein.
