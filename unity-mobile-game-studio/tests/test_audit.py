import sys,tempfile,unittest,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from inspect_project import inspect
from snapshot import source,recover
from discover import discover
from diagnostics import diagnostics
from plan import plan

class Audit(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base=Path(tmp.name).resolve()
        self.r=self.base/"X ū"
        for d in ["Assets","Packages","ProjectSettings"]:
            (self.r/d).mkdir(parents=True)
        (self.r/"ProjectSettings/ProjectVersion.txt").write_text("m_EditorVersion: 6000.0.1f1")
        (self.r/"Packages/manifest.json").write_text("{}")
        self.a=self.r/"Assets"
    def test_discovery(self):
        editor=self.base/"Hub/6000.0.1f1/Editor/Unity"
        editor.parent.mkdir(parents=True)
        editor.touch()
        e=discover(self.r,editors=[self.base/"Hub"])
        self.assertIn(str(editor),[x["path"] for x in e["editors"]])
    def test_code(self):
        (self.a/"M.cs").write_text('void Update(){/* Camera.main */ if(ok){var t=GetComponent<T>();}} void Other(){var c=Camera.main;}')
        results=inspect(self.r,"code")["code"]["candidates"]
        self.assertEqual(len(results),1)
        self.assertTrue(results[0][-1].startswith("GetComponent"))
    def test_local_ids(self):
        (self.a/"X.unity").write_text("%YAML 1.1\n--- !u!1 &1\n x: {fileID: 1}\n y: {fileID: 2}\n z: {fileID: 3, guid: abc}\n m_MethodName: Foo\n")
        (self.a/"X.prefab").write_bytes(bytes(30))
        data=inspect(self.r,"all")
        self.assertEqual(data["serialized"]["candidates"],[["Assets/X.unity",4,1,"unresolved local 2"]])
        self.assertEqual(data["serialized"]["eventMethods"][0][-1],"Foo")
        self.assertEqual(data["serialized"]["binaryOrUnknown"],["Assets/X.prefab"])
        self.assertEqual(len(data["assets"]["missingMetadata"]),2)
    def test_restore(self):
        (self.a/"X.cs").write_bytes(b"original")
        (self.a/"X.cs.meta").write_bytes(b"metadata")
        (self.a/"sign.pfx").touch()
        (self.a/"SecretLevel.unity").touch()
        backup=self.base/"backup"
        dest=self.base/"restored"
        self.assertIn("Assets/sign.pfx",source(self.r,backup,False)["excluded"])
        self.assertFalse(backup.exists())
        self.assertEqual(source(self.r,backup,True)["verified"],5)
        self.assertTrue((backup/"SnapshotScope.json").exists())
        self.assertTrue(recover(backup,dest,False)["dryRun"])
        self.assertFalse(dest.exists())
        recover(backup,dest,True)
        self.assertEqual((dest/"Assets/X.cs").read_bytes(),b"original")
        self.assertFalse((dest/"Assets/sign.pfx").exists())
        with self.assertRaises(ValueError):
            recover(backup,dest,True)
    def test_diagnostics(self):
        p=self.base/"log"
        p.write_text("warning CS1234\nAssets/Test.cs(4,7): error CS0500: msg\nAssets/Test.cs(4,7): error CS0500: msg")
        d=diagnostics(p)
        self.assertEqual(len(d["diagnostics"]),2)
        self.assertEqual(d["firstError"]["line"],"4")
    def test_routes(self):
        for text,tag in [("RCC flip","bug"),("UI premium","design"),("nayi game","new"),("iPhone FPS","performance"),("asset swap","content"),("old save migration","update"),("backup","recovery"),("release","release"),("sirf check","review"),("Android build","build"),("device test","test"),("jump add karo","feature")]:
            self.assertEqual(plan(text)["primary"],tag)
        self.assertIn("test",plan("build device test")["also"])
        self.assertEqual(list(plan("sirf check release APK")["steps"]),["review"])
        self.assertEqual(plan("Android ANR")["primary"],"bug")
        self.assertEqual(plan("frame spikes")["primary"],"performance")
        self.assertEqual(plan("install on device")["primary"],"test")
    def test_missing_component(self):
        (self.a/"Y.unity").write_text("%YAML 1.1\n--- !u!1 &1\n  - component: {fileID: 0}\n")
        self.assertEqual(len(inspect(self.r,"serialized")["serialized"]["candidates"]),1)
if __name__=="__main__":
    unittest.main()
