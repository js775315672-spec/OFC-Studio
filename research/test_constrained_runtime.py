import json
import urllib.request
import unittest

TOOLS={"sum":sum,"distinct":lambda values:len(set(values))}
SCHEMA={"type":"object","properties":{"tool":{"type":"string","enum":list(TOOLS)}},"required":["tool"],"additionalProperties":False}

def unique(pairs):
    out={}
    for k,v in pairs:
        if k in out: raise ValueError("duplicate key")
        out[k]=v
    return out

def solve(question,values,complete):
    if not isinstance(values,list) or any(type(x) is not int for x in values): raise ValueError("integer list required")
    snapshot=tuple(values)
    payload={"model":"qwen3-local","messages":[{"role":"user","content":"Select sum or distinct. Return only the tool selection. "+question+" "+json.dumps(snapshot)+" /no_think"}],"temperature":0,"max_tokens":128,"response_format":{"type":"json_schema","json_schema":{"name":"selection","schema":SCHEMA}}}
    raw=complete(payload)
    obj=json.loads(raw["choices"][0]["message"]["content"].split("</think>")[-1],object_pairs_hook=unique)
    if not isinstance(obj,dict) or set(obj)!={"tool"} or not isinstance(obj["tool"],str) or obj["tool"] not in TOOLS: raise ValueError("invalid tool")
    return {"tool":obj["tool"],"answer":TOOLS[obj["tool"]](snapshot)}

def local_complete(payload):
    req=urllib.request.Request("http://127.0.0.1:8080/v1/chat/completions",data=json.dumps(payload).encode(),headers={"Content-Type":"application/json"})
    with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(req,timeout=120) as r: return json.load(r)

class Tests(unittest.TestCase):
    def response(self,s): return lambda p:{"choices":[{"message":{"content":s}}]}
    def test_sum(self): self.assertEqual(solve("합계",[2,2,-1],self.response('{"tool":"sum"}'))["answer"],3)
    def test_distinct(self): self.assertEqual(solve("종류",[2,2,-1],self.response('{"tool":"distinct"}'))["answer"],2)
    def test_reject(self):
        for s in ['{"tool":"shell"}','{"tool":"sum","tool":"distinct"}','{"tool":"sum","extra":1}']:
            with self.assertRaises(ValueError): solve("x",[],self.response(s))
    def test_types(self):
        with self.assertRaises(ValueError): solve("x",[True],self.response('{"tool":"sum"}'))
