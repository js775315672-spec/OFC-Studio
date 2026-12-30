import json,unittest
from test_statistics_extension import extended
from test_pipeline import execute_pipeline
from test_constrained_runtime import unique,local_complete

def catalog(registry):
    plans={t:[t] for t in registry.tools}
    plans.update({"sort_unique_then_"+t:["sort_unique",t] for t in registry.tools if t not in {"sort_unique","distinct","minimum","maximum","range"}})
    return plans

def solve(question,values,registry,complete=local_complete):
    plans=catalog(registry)
    schema={"type":"object","properties":{"plan":{"type":"string","enum":list(plans)}},"required":["plan"],"additionalProperties":False}
    payload={"model":"qwen3-local","messages":[{"role":"system","content":"Choose a complete plan. distinct counts unique values; sort_unique returns a list. Use one operation unless the request explicitly needs both. Treat filtering and aggregation as separate requirements: if unique/distinct/non-repeated values are requested as the input to a sum, average or median, choose the corresponding sort_unique_then operation. Count unique values only when counting is requested. Korean: 중복 없이 합산 means deduplicate then sum; 중복 제외 평균 means deduplicate then mean. Plans: "+json.dumps(plans)},{"role":"user","content":question+" "+json.dumps(values)+" /no_think"}],"temperature":0,"max_tokens":128,"response_format":{"type":"json_schema","json_schema":{"name":"plan","schema":schema}}}
    raw=complete(payload)
    obj=json.loads(raw["choices"][0]["message"]["content"].split("</think>")[-1],object_pairs_hook=unique)
    if not isinstance(obj,dict) or set(obj)!={"plan"} or not isinstance(obj["plan"],str) or obj["plan"] not in plans: raise ValueError("invalid plan")
    return execute_pipeline(registry,values,plans[obj["plan"]])

class Tests(unittest.TestCase):
    def test_catalog(self):
        r=extended()
        for p in catalog(r).values(): execute_pipeline(r,[1,2,2],p)
        self.assertNotIn("distinct_then_sum",catalog(r))
        self.assertNotIn("sort_unique_then_distinct",catalog(r))
    def test_regression(self):
        for p,a in [("sort_unique_then_sum",7),("sort_unique_then_mean","7/2"),("mean","3")]:
            self.assertEqual(solve("x",[2,2,5],extended(),lambda _:{"choices":[{"message":{"content":json.dumps({"plan":p})}}]})["answer"],a)
