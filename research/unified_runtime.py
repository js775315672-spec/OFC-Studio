import json
from test_decimal_tools import execute as decimal_execute, parse_decimal
from test_valid_plans import catalog
from test_statistics_extension import extended
from test_pipeline import execute_pipeline
from test_multidomain import solve as text_solve
from test_constrained_runtime import unique,local_complete

def solve(question,data,complete=local_complete):
    if isinstance(data,str):
        return text_solve(question,data,complete)
    if isinstance(data,dict) and set(data)=={"decimals"}:
        values=data["decimals"]
        if not isinstance(values,list): raise ValueError("expected decimal list")
        for v in values: parse_decimal(v)
        snapshot=list(values)
        names=["sum","mean","minimum","maximum","unsupported"]
        schema={"type":"object","properties":{"tool":{"type":"string","enum":names}},"required":["tool"],"additionalProperties":False}
        payload={"model":"qwen3-local","messages":[{"role":"system","content":"Select exact decimal operation or unsupported: "+json.dumps(names)},{"role":"user","content":json.dumps({"request":question,"data":snapshot},ensure_ascii=False)+" /no_think"}],"temperature":0,"max_tokens":128,"response_format":{"type":"json_schema","json_schema":{"name":"selection","schema":schema}}}
        obj=json.loads(complete(payload)["choices"][0]["message"]["content"].split("</think>")[-1],object_pairs_hook=unique)
        if not isinstance(obj,dict) or set(obj)!={"tool"} or obj["tool"] not in names: raise ValueError("invalid decimal operation")
        if obj["tool"]=="unsupported": return {"status":"unsupported","answer":None}
        return {"status":"ok","tool":obj["tool"],"answer":decimal_execute(obj["tool"],snapshot)}
    if not isinstance(data,list) or any(type(x) is not int for x in data):
        raise ValueError("unsupported input")
    snapshot=list(data)
    registry=extended()
    plans=catalog(registry)
    schema={"type":"object","properties":{"plan":{"type":"string","enum":[*plans,"unsupported"]}},"required":["plan"],"additionalProperties":False}
    payload={"model":"qwen3-local","messages":[{"role":"system","content":"Choose exact requested plan or unsupported. distinct counts unique values; sort_unique returns a list. Never add unrequested operations. Treat filtering and aggregation as separate requirements: if unique/distinct/non-repeated values are requested as the input to a sum, average or median, choose the corresponding sort_unique_then operation. Count unique values only when counting is requested. Korean: 중복 없이 합산 means deduplicate then sum; 중복 제외 평균 means deduplicate then mean. Plans: "+json.dumps(plans)},{"role":"user","content":json.dumps({"request":question,"data":snapshot},ensure_ascii=False)+" /no_think"}],"temperature":0,"max_tokens":128,"response_format":{"type":"json_schema","json_schema":{"name":"plan","schema":schema}}}
    obj=json.loads(complete(payload)["choices"][0]["message"]["content"].split("</think>")[-1],object_pairs_hook=unique)
    if not isinstance(obj,dict) or set(obj)!={"plan"} or not isinstance(obj["plan"],str): raise ValueError("invalid plan")
    p=obj["plan"]
    if p=="unsupported": return {"status":"unsupported","answer":None}
    if p not in plans: raise ValueError("unknown plan")
    return {"status":"ok",**execute_pipeline(registry,snapshot,plans[p])}
