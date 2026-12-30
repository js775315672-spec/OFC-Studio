import json, unittest
from test_registry import standard
from test_constrained_runtime import unique, local_complete

def solve(question,values,registry,complete=local_complete):
    if not isinstance(values,list) or any(type(v) is not int for v in values): raise ValueError("integer list required")
    snapshot=list(values)
    payload={"model":"qwen3-local","messages":[{"role":"system","content":"Select one tool from this catalog: "+registry.catalog()},{"role":"user","content":question+" "+json.dumps(snapshot)+" /no_think"}],"temperature":0,"max_tokens":128,"response_format":{"type":"json_schema","json_schema":{"name":"selection","schema":registry.schema()}}}
    raw=complete(payload)
    obj=json.loads(raw["choices"][0]["message"]["content"].split("</think>")[-1],object_pairs_hook=unique)
    if not isinstance(obj,dict) or set(obj)!={"tool"} or not isinstance(obj["tool"],str) or obj["tool"] not in registry.tools: raise ValueError("invalid tool")
    return {"tool":obj["tool"],"answer":registry.execute(obj["tool"],snapshot)}

class Tests(unittest.TestCase):
    def test_all(self):
        r=standard()
        for name in r.tools:
            def complete(p):
                self.assertIn(name,p["response_format"]["json_schema"]["schema"]["properties"]["tool"]["enum"])
                return {"choices":[{"message":{"content":json.dumps({"tool":name})}}]}
            self.assertEqual(solve("test",[2,2,5],r,complete)["answer"],r.execute(name,[2,2,5]))
    def test_extension(self):
        r=standard()
        r.register("length","Count entries",len)
        self.assertEqual(solve("count",[1,2],r,lambda p:{"choices":[{"message":{"content":'{"tool":"length"}'}}]})["answer"],2)
    def test_reject(self):
        with self.assertRaises(ValueError): solve("x",[],standard(),lambda p:{"choices":[{"message":{"content":'{"tool":"shell"}'}}]})
