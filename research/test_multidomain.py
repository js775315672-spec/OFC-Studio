import json, unittest
from test_statistics_extension import extended
from test_document_tools import execute
from test_constrained_runtime import unique,local_complete

TEXT={"word_count":"Count words","line_count":"Count lines","word_frequency":"Count occurrences of each word","unique_lines":"Remove duplicate lines"}
def solve(question,data,complete=local_complete):
    if isinstance(data,str):
        catalog=TEXT
        run=lambda t:execute(t,data)
    elif isinstance(data,list) and all(type(v) is int for v in data):
        r=extended()
        catalog=json.loads(r.catalog())
        snapshot=list(data)
        run=lambda t:r.execute(t,snapshot)
    else: raise ValueError("unsupported input type")
    schema={"type":"object","properties":{"tool":{"type":"string","enum":[*catalog,"unsupported"]}},"required":["tool"],"additionalProperties":False}
    payload={"model":"qwen3-local","messages":[{"role":"system","content":"Select an exact operation or unsupported. Catalog: "+json.dumps(catalog)},{"role":"user","content":json.dumps({"request":question,"data":data},ensure_ascii=False)+" /no_think"}],"temperature":0,"max_tokens":128,"response_format":{"type":"json_schema","json_schema":{"name":"selection","schema":schema}}}
    raw=complete(payload)
    obj=json.loads(raw["choices"][0]["message"]["content"].split("</think>")[-1],object_pairs_hook=unique)
    if not isinstance(obj,dict) or set(obj)!={"tool"} or not isinstance(obj["tool"],str): raise ValueError("invalid selection")
    t=obj["tool"]
    if t=="unsupported": return {"status":"unsupported","answer":None}
    if t not in catalog: raise ValueError("wrong domain")
    return {"status":"ok","tool":t,"answer":run(t)}

class Tests(unittest.TestCase):
    def mock(self,t): return lambda p:{"choices":[{"message":{"content":json.dumps({"tool":t})}}]}
    def test_text(self): self.assertEqual(solve("count","a b",self.mock("word_count"))["answer"],2)
    def test_numeric(self): self.assertEqual(solve("median",[1,3,8],self.mock("median"))["answer"],"3")
    def test_cross_domain(self):
        with self.assertRaises(ValueError): solve("x","abc",self.mock("sum"))
    def test_abstain(self): self.assertEqual(solve("translate","abc",self.mock("unsupported"))["status"],"unsupported")
