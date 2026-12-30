import json,unittest,tempfile,pathlib,re
from test_csv_profile import profile
from test_csv_grouped import grouped
from test_constrained_runtime import unique,local_complete

def solve(root,name,question,complete=local_complete):
    cols=profile(root,name)["columns"]
    plans={}
    for g in cols:
        # Numeric categories are permitted only when explicitly identified.
        escaped=re.escape(g)
        explicit=bool(re.search(r"\b(?:by|per|each)\s+"+escaped+r"(?!\w)|(?<!\w)"+escaped+r"\s*별",question,re.IGNORECASE))
        if cols[g]!="text" and not explicit: continue
        for v in cols:
            if g==v: continue
            for op in ("sum","mean","count"):
                if op!="count" and cols[v] not in ("integer","decimal"): continue
                plans[str(len(plans))]=(g,v,op)
                if len(plans)>512: raise ValueError("too many candidate plans")
    if not plans: return {"status":"unsupported","answer":None}
    schema={"type":"object","properties":{"plan":{"type":"string","enum":list(plans)+["unsupported"]}},"required":["plan"],"additionalProperties":False}
    payload={"model":"qwen3-local","messages":[{"role":"system","content":"Select exact categorical group column, value column and operation. Group is the category after by/per/each or before 별; value is the quantity being aggregated. Korean 운동별 반복 횟수 means group by exercise, aggregate repetitions. Reject ambiguity or unsupported requests. Plans: "+json.dumps(plans,ensure_ascii=False)},{"role":"user","content":question+" /no_think"}],"temperature":0,"max_tokens":128,"response_format":{"type":"json_schema","json_schema":{"name":"group_plan","schema":schema}}}
    obj=json.loads(complete(payload)["choices"][0]["message"]["content"].split("</think>")[-1],object_pairs_hook=unique)
    if not isinstance(obj,dict) or set(obj)!={"plan"} or obj["plan"] not in schema["properties"]["plan"]["enum"]: raise ValueError("invalid group plan")
    if obj["plan"]=="unsupported": return {"status":"unsupported","answer":None}
    g,v,op=plans[obj["plan"]]
    return {"status":"ok","group":g,"column":v,"operation":op,"answer":grouped(root,name,g,v,op)}

class Tests(unittest.TestCase):
    def test_group(self):
        with tempfile.TemporaryDirectory() as d:
            pathlib.Path(d,"a.csv").write_text("lift,speed\na,0.1\na,0.2\nb,0.4\n",encoding="utf-8")
            result=solve(d,"a.csv","average speed by lift",lambda _:{"choices":[{"message":{"content":"{\"plan\":\"1\"}"}}]})
            self.assertEqual(result["answer"],{"a":"3/20","b":"2/5"})

    def test_numeric_group(self):
        with tempfile.TemporaryDirectory() as d:
            pathlib.Path(d,"a.csv").write_text("year,speed\n2025,0.1\n2025,0.2\n",encoding="utf-8")
            result=solve(d,"a.csv","average speed by year",lambda _:{"choices":[{"message":{"content":"{\"plan\":\"1\"}"}}]})
            self.assertEqual(result["answer"],{"2025":"3/20"})
