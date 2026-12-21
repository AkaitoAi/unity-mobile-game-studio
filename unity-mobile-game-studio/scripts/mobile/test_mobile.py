import unittest
from unittest.mock import patch
import tempfile
from pathlib import Path
from types import SimpleNamespace
import zipfile
import importlib.util

spec = importlib.util.spec_from_file_location("mobile",Path(__file__).with_name("mobile.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class Checks(unittest.TestCase):
    def test_nunit(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/"res.xml"
            for total,actual,passed in [(1,"Passed",True),(1,"Failed",False),(1,"Skipped",False),(2,"Passed",False)]:
                path.write_text(f'<test-run total="{total}" result="Passed"><test-suite result="Passed"><test-case result="{actual}" /></test-suite></test-run>')
                self.assertEqual(m.test_results(path)["passed"],passed)
            path.write_text('<test-run total="0" result="Passed"/>')
            self.assertFalse(m.test_results(path)["passed"])
    def test_tail(self):
        frames = [10]*99+[100]
        self.assertEqual(m.summary(dict(frame_ms=frames))["slowest_percent_fps"],10)
    def test_sample(self):
        self.assertEqual(m.timestamps(b"0 0 0\n5 9 5\n1 9223372036854775807 0\n1 9 3"),[9])
        focus = b"mCurrentFocus=abc a.b/.Main"
        replies = [b"abc device\n",focus,b"SurfaceView - a.b/.Main#0",b"1 5000 1",b"1 5000 1\n1 1005000 1\n1 2005000 1",focus]
        with patch.object(m,"call",side_effect=replies),patch.object(m.time,"sleep"),patch.object(m.time,"monotonic",side_effect=[0,0,1,1]):
            a = SimpleNamespace(adb=__file__,cmd="sample",serial="abc",package="a.b",seconds=1)
            self.assertEqual(m.android(a)["frame_ms"],[1,1])
    def test_prebuild(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/"unity"
            for k in ("Assets","ProjectSettings","Packages"):
                (p/k).mkdir(parents=True)
            for k in ("Assets/Main.unity","Assets/Main.unity.meta","ProjectSettings/ProjectSettings.asset","ProjectSettings/ProjectVersion.txt","Packages/manifest.json"):
                (p/k).touch()
            (p/"ProjectSettings/EditorBuildSettings.asset").write_text("  - enabled: 1\n    path: Assets/Main.unity\n")
            self.assertFalse(m.prebuild(p,Path(d)/"output.apk",0)["issues"])
            self.assertTrue(m.prebuild(p,p/"build.apk",0)["issues"])
            (p/"Assets/Main.unity.meta").unlink()
            self.assertTrue(m.prebuild(p,Path(d)/"output.apk",0)["issues"])
    def test_compare(self):
        run = dict(conditions=dict(device="one",scenario="city",quality="mid",duration_s=30,profile="qa",source="frames",resolution="720p"),frame_ms=[10,30])
        self.assertEqual(m.compare(run,dict(run,frame_ms=[10,10]))["delta"]["fps"],50)
        with self.assertRaises(ValueError):
            m.compare(run,dict(run,conditions={}))
        with self.assertRaises(ValueError):
            m.summary(dict(run,frame_ms=[0]))
    def test_archive(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d)/"space ü.apk"
            with zipfile.ZipFile(f,"w") as z:
                z.writestr("AndroidManifest.xml","x")
                z.writestr("lib/arm64-v8a/a.so","x")
            self.assertEqual(m.artifact(f)["android_abis"],["arm64-v8a"])
    def test_android(self):
        with patch.object(m,"call",return_value=b"abc device\nxyz device\n"):
            with self.assertRaises(ValueError):
                m.android(SimpleNamespace(adb=__file__,cmd="specs",serial=None))
        with patch.object(m,"call",side_effect=[b"abc device\n",b"mCurrentFocus=abc other.app/.Main"]):
            with self.assertRaises(ValueError):
                m.android(SimpleNamespace(adb=__file__,cmd="shot",serial="abc",package="a.b"))

if __name__=="__main__":
    unittest.main()
