import json,unittest,tempfile,pathlib
from test_csv_profile import profile
from test_csv_runtime import analyze
from test_constrained_runtime import unique,local_complete

def auto_analyze(root,name,question,complete=local_complete):
    meta=profile(root,name)
    cols={k:v for k,v in meta["columns"].items() if v in ("integer","decimal")}
    if not cols: return {"status":"unsupported","answer":None}
    # Index choices avoid collisions with actual header names.
    names=list(cols)
    schema={"type":"object","properties":{"column":{"type":"string","enum":[str(i) for i in range(len(names))]+["unsupported"]}},"required":["column"],"additionalProperties":False}
    payload={"model":"qwen3-local","messages":[{"role":"system","content":"Choose exactly one numeric column requested, or unsupported if ambiguous or multiple columns needed. Columns: "+json.dumps(dict(enumerate(names)),ensure_ascii=False)},{"role":"user","content":question+" /no_think"}],"temperature":0,"max_tokens":128,"response_format":{"type":"json_schema","json_schema":{"name":"column","schema":schema}}}
    obj=json.loads(complete(payload)["choices"][0]["message"]["content"].split("</think>")[-1],object_pairs_hook=unique)
    if not isinstance(obj,dict) or set(obj)!={"column"} or obj["column"] not in schema["properties"]["column"]["enum"]: raise ValueError("invalid column selection")
    if obj["column"]=="unsupported": return {"status":"unsupported","answer":None}
    key=names[int(obj["column"])]
    return {"column":key,**analyze(root,name,key,question,complete,decimal=cols[key]=="decimal")}

class Tests(unittest.TestCase):
    def test_auto(self):
        with tempfile.TemporaryDirectory() as d:
            pathlib.Path(d,"a.csv").write_text("reps,speed\n5,0.1\n6,0.2\n",encoding="utf-8")
            replies=iter([{"column":"1"},{"tool":"mean"}])
            result=auto_analyze(d,"a.csv","average speed",lambda _:{"choices":[{"message":{"content":json.dumps(next(replies))}}]})
            self.assertEqual((result["column"],result["answer"]),("speed","3/20"))
    def test_ambiguous(self):
        with tempfile.TemporaryDirectory() as d:
            pathlib.Path(d,"a.csv").write_text("a,b\n1,2\n",encoding="utf-8")
            self.assertEqual(auto_analyze(d,"a.csv","sum",lambda _:{"choices":[{"message":{"content":"{\"column\":\"unsupported\"}"}}]})["status"],"unsupported")
