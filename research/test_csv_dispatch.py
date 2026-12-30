import json,unittest,tempfile,pathlib
from test_csv_profile import profile
from test_auto_csv import auto_analyze
from test_group_runtime import solve as group_solve
from test_constrained_runtime import unique,local_complete

def solve(root,name,question,complete=local_complete):
    meta=profile(root,name)
    modes=["single","group","unsupported"]
    schema={"type":"object","properties":{"mode":{"type":"string","enum":modes}},"required":["mode"],"additionalProperties":False}
    payload={"model":"qwen3-local","messages":[{"role":"system","content":"Choose single for one numeric column aggregation, group for aggregation by a category, unsupported for other requests. CSV schema: "+json.dumps(meta,ensure_ascii=False)},{"role":"user","content":question+" /no_think"}],"temperature":0,"max_tokens":128,"response_format":{"type":"json_schema","json_schema":{"name":"csv_mode","schema":schema}}}
    obj=json.loads(complete(payload)["choices"][0]["message"]["content"].split("</think>")[-1],object_pairs_hook=unique)
    if not isinstance(obj,dict) or set(obj)!={"mode"} or obj["mode"] not in modes: raise ValueError("invalid mode")
    mode=obj["mode"]
    if mode=="unsupported": return {"status":"unsupported","answer":None}
    handler=auto_analyze if mode=="single" else group_solve
    return {"mode":mode,**handler(root,name,question,complete)}

class Tests(unittest.TestCase):
    def test_dispatch(self):
        with tempfile.TemporaryDirectory() as d:
            pathlib.Path(d,"a.csv").write_text("lift,speed\na,0.1\na,0.2\n",encoding="utf-8")
            for replies,expected in [([{"mode":"group"},{"plan":"1"}],{"a":"3/20"}),([{"mode":"single"},{"column":"0"},{"tool":"mean"}],"3/20")]:
                it=iter(replies)
                result=solve(d,"a.csv","average speed",lambda _:{"choices":[{"message":{"content":json.dumps(next(it))}}]})
                self.assertEqual(result["answer"],expected)
