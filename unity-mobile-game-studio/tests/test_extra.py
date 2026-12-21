import sys,tempfile,unittest,json
from pathlib import Path
from types import SimpleNamespace
root=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(root/"scripts"),str(root/"scripts/mobile")]
from economy import simulate
from locales import audit
from gameplay import run

class Extra(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base=Path(tmp.name)
        self.calls=[]
        self.a=SimpleNamespace(action="tap",package="com.test.game",serial="serial1",adb="adb",execute=False,size="640x480",points=[1,2],duration=80,activity=".Game",aapt="aapt",apk=self.base/"one.apk",confirm_sha256=None)
    def fake(self,*args):
        self.calls.append(args)
        return {"devices":"serial1 device","window":"mCurrentFocus=Window{ id com.test.game/.Game}","display":"real 640 x 480","-u":"package:android","com.test.game":"package:game.apk"}.get(args[-1],"package: name='com.test.game'" if args[0]=="aapt" else "Success")
    def test_input(self):
        self.assertTrue(run(self.a,self.fake)["dryRun"])
        self.assertFalse(any("input" in c for c in self.calls))
        self.a.execute=True
        for k,pts in [("tap",[1,2]),("swipe",[1,2,3,4]),("launch",[])]:
            self.a.action=k
            self.a.points=pts
            self.assertFalse(run(self.a,self.fake)["dryRun"])
        self.assertEqual(sum("input" in c for c in self.calls),2)
    def test_no_focus(self):
        self.a.execute=True
        self.a.package="com.test.other"
        with self.assertRaises(ValueError):
            run(self.a,self.fake)
        self.assertFalse(any("input" in c for c in self.calls))
    def test_install(self):
        self.a.action="install"
        self.a.apk.write_bytes(b"synthetic")
        digest=run(self.a,self.fake)["sha256"]
        self.a.execute=True
        with self.assertRaises(ValueError):
            run(self.a,self.fake)
        self.a.confirm_sha256=digest
        with self.assertRaises(ValueError):
            run(self.a,lambda *x:"package:com.test.game" if x[-1]=="-u" else self.fake(*x))
        self.assertFalse(any("install" in c for c in self.calls))
        run(self.a,self.fake)
        self.assertEqual(sum("install" in c for c in self.calls),1)
        self.assertTrue(any("install" in c and "-R" in c for c in self.calls))
    def test_lost_focus(self):
        self.a.execute=True
        for fail_at in (2,3):
            self.calls=[]
            def changed(*args):
                value=self.fake(*args)
                if args[-1]=="window" and sum(c[-1]=="window" for c in self.calls)>=fail_at:
                    return "mCurrentFocus=null"
                return value
            with self.assertRaises(ValueError):
                run(self.a,changed)
            self.assertEqual(sum("input" in c for c in self.calls),fail_at-2)
    def test_economy(self):
        cfg=json.loads((root/"templates/economy.json").read_text())
        self.assertEqual(simulate(cfg),simulate(cfg))
        cfg["profiles"]=[dict(name="Always",success=1,seconds=10),dict(name="Never",success=0,seconds=10)]
        d=simulate(cfg)["profiles"]
        self.assertEqual(d["Always"]["medianReachedSeconds"],50)
        self.assertIsNone(d["Never"]["medianReachedSeconds"])
        cfg["runs"]=0
        with self.assertRaises(ValueError):
            simulate(cfg)
    def test_locales(self):
        f=self.base/"strings.csv"
        f.write_text("key,en,es\none,Hi {0},Hola {0}\ntwo,Score {0},Score\none,Hi,Hi\nthree,hi,\n")
        d=audit(f)
        self.assertEqual(len(d["issues"]),3)
        self.assertEqual(d["coverage"]["es"],2/3)
        self.assertGreater(len(audit(f,set("Hi"))["issues"]),3)
if __name__=="__main__":
    unittest.main()
