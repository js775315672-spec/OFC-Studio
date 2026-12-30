import unittest
from dataclasses import dataclass

@dataclass(frozen=True)
class Skill:
    intent: str
    tool: str
    version: str
    evidence: tuple

class SkillMemory:
    def __init__(self, allowed):
        self.allowed=frozenset(allowed)
        self.skills={}
    def promote(self, skill, checks):
        if skill.tool not in self.allowed or not skill.version:
            return False
        if len(set(skill.evidence))<3 or set(checks)!=set(skill.evidence):
            return False
        if not all(v is True for v in checks.values()):
            return False
        self.skills[(skill.intent,skill.version)]=skill
        return True
    def retrieve(self,intent,version):
        return self.skills.get((intent,version))
    def invalidate(self,intent,version):
        self.skills.pop((intent,version),None)

class Tests(unittest.TestCase):
    def setUp(self):
        self.m=SkillMemory(["sum","distinct"])
        self.s=Skill("unique","distinct","v1",("a","b","c"))
    def test_reuse(self):
        self.assertTrue(self.m.promote(self.s,dict.fromkeys("abc",True)))
        self.assertEqual(self.m.retrieve("unique","v1"),self.s)
    def test_failure(self):
        self.assertFalse(self.m.promote(self.s,{"a":True,"b":True,"c":False}))
    def test_version(self):
        self.m.promote(self.s,dict.fromkeys("abc",True))
        self.assertIsNone(self.m.retrieve("unique","v2"))
    def test_invalidate(self):
        self.m.promote(self.s,dict.fromkeys("abc",True))
        self.m.invalidate("unique","v1")
        self.assertIsNone(self.m.retrieve("unique","v1"))
    def test_unknown(self):
        self.assertFalse(self.m.promote(Skill("x","shell","v1",("a","b","c")),dict.fromkeys("abc",True)))
