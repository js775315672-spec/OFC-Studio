import json, unittest
from test_pipeline import schema, execute_pipeline
from test_registry import standard
from test_constrained_runtime import unique, local_complete

def plan(question,values,registry,complete=local_complete):
    payload={"model":"qwen3-local","messages":[{"role":"system","content":"Choose ordered tools from "+registry.catalog()+". Only sort_unique can precede another tool. Return JSON steps."},{"role":"user","content":question+" "+json.dumps(values)+" /no_think"}],"temperature":0,"max_tokens":128,"response_format":{"type":"json_schema","json_schema":{"name":"plan","schema":schema(registry)}}}
    raw=complete(payload)
    obj=json.loads(raw["choices"][0]["message"]["content"].split("</think>")[-1],object_pairs_hook=unique)
    if not isinstance(obj,dict) or set(obj)!={"steps"}: raise ValueError("invalid plan")
    return execute_pipeline(registry,values,obj["steps"])

class Tests(unittest.TestCase):
    def response(self,steps):
        return lambda p:{"choices":[{"message":{"content":json.dumps({"steps":steps})}}]}
    def test_compound(self):
        self.assertEqual(plan("unique then mean",[2,2,5],standard(),self.response(["sort_unique","mean"]))["answer"],"7/2")
    def test_bad_order(self):
        with self.assertRaises(ValueError): plan("x",[1,2],standard(),self.response(["sum","mean"]))
    def test_unknown(self):
        with self.assertRaises(ValueError): plan("x",[1,2],standard(),self.response(["shell"]))
