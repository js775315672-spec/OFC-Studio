import unittest
from test_skill_memory import Skill, SkillMemory
from test_retrieval import retrieve

def select(memory, query, version, fallback):
    entries=[(intent,skill.tool) for (intent,v),skill in memory.skills.items() if v==version]
    cached=retrieve(query,entries)
    if cached is not None:
        return cached,"memory"
    candidate=fallback(query)
    if candidate not in memory.allowed:
        return None,"rejected"
    return candidate,"model"

class Integration(unittest.TestCase):
    def setUp(self):
        self.m=SkillMemory(["sum","distinct"])
        self.m.promote(Skill("count unique","distinct","v1",("a","b","c")),dict.fromkeys("abc",True))
    def test_hit(self):
        def fail(q): raise AssertionError("fallback should not run")
        self.assertEqual(select(self.m,"count unique","v1",fail),("distinct","memory"))
    def test_miss(self):
        self.assertEqual(select(self.m,"add entries","v1",lambda q:"sum"),("sum","model"))
    def test_stale(self):
        self.assertEqual(select(self.m,"count unique","v2",lambda q:"distinct"),("distinct","model"))
    def test_reject(self):
        self.assertEqual(select(self.m,"unknown","v1",lambda q:"shell"),(None,"rejected"))
    def test_invalidated(self):
        self.m.invalidate("count unique","v1")
        self.assertEqual(select(self.m,"count unique","v1",lambda q:"distinct"),("distinct","model"))
