import json, os, tempfile, unittest
from pathlib import Path
from test_skill_memory import Skill, SkillMemory

def save(memory,path):
    path=Path(path)
    rows=[dict(intent=s.intent,tool=s.tool,version=s.version,evidence=list(s.evidence)) for s in memory.skills.values()]
    fd,tmp=tempfile.mkstemp(dir=path.parent)
    try:
        with os.fdopen(fd,"w",encoding="utf-8") as f:
            json.dump({"schema":1,"skills":rows},f,ensure_ascii=False)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)

def load(path,allowed):
    data=json.loads(Path(path).read_text(encoding="utf-8"))
    if data["schema"]!=1: raise ValueError("schema")
    m=SkillMemory(allowed)
    for row in data["skills"]:
        if not all(isinstance(row[k],str) and row[k] for k in ("intent","tool","version")): raise ValueError("invalid fields")
        e=row["evidence"]
        if not isinstance(e,list) or not all(isinstance(x,str) and x for x in e): raise ValueError("invalid evidence")
        s=Skill(row["intent"],row["tool"],row["version"],tuple(e))
        if s.tool not in m.allowed or len(set(e))<3: raise ValueError("invalid skill")
        key=(s.intent,s.version)
        if key in m.skills: raise ValueError("duplicate")
        m.skills[key]=s
    return m

class Tests(unittest.TestCase):
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"skills.json"
            m=SkillMemory(["sum"])
            s=Skill("합계","sum","v1",("a","b","c"))
            m.promote(s,dict.fromkeys("abc",True))
            save(m,p)
            self.assertEqual(load(p,["sum"]).retrieve("합계","v1"),s)
            with self.assertRaises(ValueError): load(p,["distinct"])
            m.invalidate("합계","v1")
            save(m,p)
            self.assertIsNone(load(p,["sum"]).retrieve("합계","v1"))
    def test_corrupt(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"skills.json"
            p.write_text("{")
            with self.assertRaises(ValueError): load(p,["sum"])
