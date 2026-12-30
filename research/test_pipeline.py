import unittest
from test_registry import standard

def execute_pipeline(registry,values,steps):
    if not isinstance(steps,list) or not 1<=len(steps)<=4: raise ValueError("invalid plan length")
    if any(not isinstance(s,str) or s not in registry.tools for s in steps): raise ValueError("unknown tool")
    if any(s!="sort_unique" for s in steps[:-1]): raise ValueError("non-list intermediate")
    current=values
    trace=[]
    for step in steps:
        current=registry.execute(step,current)
        trace.append({"tool":step,"result":current})
    return {"answer":current,"trace":trace}

def schema(registry):
    return {"type":"object","properties":{"steps":{"type":"array","minItems":1,"maxItems":4,"items":{"type":"string","enum":list(registry.tools)}}},"required":["steps"],"additionalProperties":False}

class Tests(unittest.TestCase):
    def test_compose(self):
        self.assertEqual(execute_pipeline(standard(),[2,2,5],["sort_unique","sum"])["answer"],7)
        self.assertEqual(execute_pipeline(standard(),[2,2,5],["sort_unique","mean"])["answer"],"7/2")
    def test_reject(self):
        for steps in [[],["sum","maximum"],["sort_unique","shell"],["sort_unique"]*5]:
            with self.assertRaises(ValueError): execute_pipeline(standard(),[1,2],steps)
    def test_trace(self):
        self.assertEqual(execute_pipeline(standard(),[3,1,3],["sort_unique","maximum"])["trace"][0]["result"],[1,3])
