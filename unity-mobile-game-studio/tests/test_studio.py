import json,sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import studio

class Test(unittest.TestCase):
    def setUp(self):
        d=tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        base=Path(d.name).resolve()
        self.root=base/"Gáme test"
        self.dest=base/"Snapshot"
        (self.root/"ProjectSettings").mkdir(parents=True)
        (self.root/"ProjectSettings/ProjectVersion.txt").write_text("m_EditorVersion: fixture")
        self.a=self.root/"Assets"
        self.a.mkdir()
        (self.a/"RCC_X.cs").write_text("void Update(){ var x = Camera.main; }")
        (self.a/"RCC_X.cs.meta").write_text("guid: "+"b"*32)
        self.items=["Assets/RCC_X.cs"]
    def test_scan(self):
        (self.a/"X.prefab").write_text("%YAML\nm_Script: {fileID: 0}\nguid: "+"a"*32)
        (self.a/"dup.meta").write_text("guid: "+"b"*32)
        (self.a/"World.unity").write_bytes(bytes(120))
        report=studio.scan(self.root)
        self.assertIn("b"*32,report["duplicateGUIDs"])
        self.assertEqual(report["outsideAssetsOrUnresolved"],["a"*32])
        self.assertIn("rcc",report["plugins"])
        self.assertGreaterEqual(len(report["signals"]),4)
    def test_snapshot(self):
        self.assertTrue(studio.backup(self.root,self.dest,self.items,False)["dryRun"])
        self.assertFalse(self.dest.exists())
        self.assertEqual(studio.backup(self.root,self.dest,self.items,True)["verified"],2)
        with self.assertRaises(ValueError):
            studio.backup(self.root,self.dest,self.items,True)
        (self.dest/"Assets/RCC_X.cs.original").write_bytes(b"x")
        with self.assertRaises(ValueError):
            studio.verify(self.dest)
    def test_paths(self):
        for p in ["../escape","missing",str(self.a/"RCC_X.cs")]:
            with self.assertRaises(ValueError):
                studio.inside(self.root,p)
        with self.assertRaises(ValueError):
            studio.backup(self.root,self.root/"backup",self.items,True)
        with self.assertRaises(ValueError):
            studio.project(self.dest.parent)
    def test_config(self):
        cfg=self.root/"local.json"
        cfg.write_text(json.dumps({"paths":{"backupRoot":str(self.dest)}}))
        self.assertEqual(studio.environment(cfg)["paths"]["backupRoot"],str(self.dest))
        cfg.write_text('{"paths":{"backupRoot":"relative"}}')
        with self.assertRaises(ValueError):
            studio.environment(cfg)
if __name__=="__main__":
    unittest.main()
