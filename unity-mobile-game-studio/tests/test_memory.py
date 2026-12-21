from pathlib import Path
import sys, tempfile, unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import project_memory as m

class Memory(unittest.TestCase):
    def setUp(self):
        d=tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.r=Path(d.name)
        for name in ("Assets","ProjectSettings"):
            (self.r/name).mkdir()
        (self.r/m.VERSION).write_text("2022")
        self.source="Assets/Scene.unity"
        (self.r/self.source).write_text("old")
        self.folder=self.r/"Docs/AI/Memory"

    def resume(self):
        return m.resume(self.r,"one",m.ORDER,3000)

    def test_all_and_reuse(self):
        notes={k:"record "+k for k in m.FILES}
        self.assertEqual(len(m.save(self.r,"one",notes,[self.source])),7)
        self.assertEqual(m.save(self.r,"one",notes,[self.source]),[])
        self.assertEqual(len(self.resume().splitlines()),7)

    def test_narrow(self):
        self.assertIn("NO MATCH",self.resume())
        self.assertFalse(self.folder.exists())
        for topic in ("shared","one","two"):
            m.save(self.r,topic,dict(decision=topic,task="work"),[])
        self.assertEqual(m.resume(self.r,"one",["decision"],300),"shared.decision shared\none.decision one")

    def test_drift(self):
        m.save(self.r,"one",dict(check="obsolete"),[self.source])
        m.save(self.r,"one",dict(decision="valid"),[])
        (self.r/self.source).write_text("new")
        self.assertNotIn("obsolete",self.resume())
        self.assertIn("valid",self.resume())
        (self.r/self.source).unlink()
        self.assertIn("STALE",self.resume())
        (self.r/m.VERSION).write_text("new")
        self.assertEqual(self.resume().count("STALE"),2)

    def test_branch(self):
        with patch.object(m,"branch",return_value="branch-a"):
            m.save(self.r,"one",dict(task="finish"),[])
        with patch.object(m,"branch",return_value="branch-b"):
            self.assertIn("STALE",self.resume())

    def test_no_overwrite(self):
        self.folder.mkdir(parents=True)
        p=self.folder/"DecisionLog.md"
        p.write_text("custom")
        with self.assertRaises(ValueError):
            m.save(self.r,"one",dict(task="new",decision="new"),[])
        self.assertEqual(p.read_text(),"custom")
        self.assertFalse((self.folder/"ActiveTask.md").exists())

    def test_inventory(self):
        self.assertIn("Assets/Scene.unity",m.inventory(self.r))
        for i in range(26):
            (self.r/"Assets"/(str(i)+".cs")).touch()
        self.assertIn("focused",m.inventory(self.r))

    def test_wiring(self):
        body="--- !u!104 &2\nRenderSettings:\n  m_Fog: 0\n--- !u!114 &3\nMonoBehaviour:\n  m_Enabled: 0\n  m_GameObject: {fileID: 5}\n  m_MethodName: Visit\n--- !u!1001 &8\nPrefabInstance:\n  propertyPath: enter\n  value: 0.32"
        (self.r/self.source).write_text(body)
        result=m.evidence(self.r)
        self.assertNotIn("m_Fog",result)
        for value in ("m_Enabled: 0","fileID: 5","Visit","propertyPath: enter","0.32"):
            self.assertIn(value,result)
        self.assertEqual((self.r/self.source).read_text(),body)

    def test_subset(self):
        c=self.r/"Assets/Controller.cs"
        c.write_text("public class Controller {}")
        (c.parent/"Controller.cs.meta").write_text("guid: "+"b"*32)
        result=m.evidence(self.r,["Assets/Controller.cs"]*2)
        self.assertEqual(result.count("public class Controller"),1)
        self.assertIn("guid="+"b"*32,result)
        self.assertNotIn(self.source,result)
        self.assertRaises(ValueError,m.evidence,self.r,["Assets/../outside.cs"])
        self.assertRaises(ValueError,m.evidence,self.r,["Docs/AI/Secret.cs"])

    def test_boundaries(self):
        (self.r/self.source).write_bytes(b"\x00")
        (self.r/"Assets/Large.cs").write_text("z"*70000)
        (self.r/"Assets/Small.cs").write_text("entry")
        result=m.evidence(self.r)
        self.assertIn("INSPECT DIRECTLY Assets/Scene.unity",result)
        self.assertIn("INSPECT DIRECTLY Assets/Large.cs",result)
        self.assertIn("entry",result)
        self.assertNotIn("zzzz",result)

    def test_limits(self):
        for sources in ([],["Assets/../outside"],["Assets/absent"],["Docs/AI/Memory/ProjectContext.md"]):
            with self.assertRaises(ValueError):
                m.save(self.r,"one",dict(check="pass"),sources)
        m.save(self.r,"one",dict(task="a"*220),[])
        with self.assertRaises(ValueError):
            m.resume(self.r,"one",["task"],200)
        (self.folder/".writing").touch()
        with self.assertRaises(ValueError):
            self.resume()
        with self.assertRaises(FileExistsError):
            m.save(self.r,"one",dict(task="other"),[])

if __name__=="__main__":
    unittest.main()
