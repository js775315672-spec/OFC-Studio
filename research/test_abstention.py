import json, unittest
from test_registry import standard
from test_registry_runtime import solve

def solve_or_abstain(question,values,registry,complete):
    def select(payload):
        payload["response_format"]["json_schema"]["schema"]["properties"]["tool"]["enum"].append("unsupported")
        payload["messages"][0]["content"]+=". Choose unsupported if no listed tool fully satisfies the request."
        raw=complete(payload)
        from test_constrained_runtime import unique
        obj=json.loads(raw["choices"][0]["message"]["content"].split("</think>")[-1],object_pairs_hook=unique)
        if obj=={"tool":"unsupported"}: raise Unsupported()
        return raw
    try: return {"status":"ok",**solve(question,values,registry,select)}
    except Unsupported: return {"status":"unsupported","tool":None,"answer":None}

class Unsupported(Exception): pass

class Tests(unittest.TestCase):
    def response(self,t): return lambda p:{"choices":[{"message":{"content":json.dumps({"tool":t})}}]}
    def test_abstain(self): self.assertEqual(solve_or_abstain("weather",[],standard(),self.response("unsupported"))["status"],"unsupported")
    def test_normal(self): self.assertEqual(solve_or_abstain("sum",[1,2],standard(),self.response("sum"))["answer"],3)
    def test_invalid(self):
        with self.assertRaises(ValueError): solve_or_abstain("x",[],standard(),self.response("shell"))
