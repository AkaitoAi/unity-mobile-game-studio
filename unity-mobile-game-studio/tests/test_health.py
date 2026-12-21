import sys,unittest,tempfile,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import studio,health

class Health(unittest.TestCase):
    def test_cycle(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            a=root/"Assets"
            a.mkdir()
            (root/"ProjectSettings").mkdir()
            (root/"ProjectSettings/ProjectVersion.txt").write_text("m_EditorVersion: test")
            for name,target in [("A","GUID:"+"c"*32),("B","A")]:
                (a/(name+".asmdef")).write_text(json.dumps(dict(name=name,references=[target])))
                (a/(name+".mat")).write_text("%YAML\nsame")
            (a/"B.asmdef.meta").write_text("guid: "+"c"*32)
            d=health.detail(root,studio.scan(root))
            self.assertEqual(d["cycles"],[["A","B","A"]])
            self.assertEqual(len(d["identicalMaterialFiles"]),1)
            self.assertIn("A → B → A",health.render(d))
if __name__=="__main__":
    unittest.main()
