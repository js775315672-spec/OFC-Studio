"""Experimental local CLI. Run python research/ofc_cli.py with JSON on stdin."""
import json,sys
from test_multidomain import solve
from test_constrained_runtime import unique

def main(stdin=sys.stdin,stdout=sys.stdout,solver=solve):
    try:
        req=json.loads(stdin.read(1048577),object_pairs_hook=unique)
        if not isinstance(req,dict) or set(req)!={"request","data"} or not isinstance(req["request"],str): raise ValueError("expected request and data")
        result=solver(req["request"],req["data"])
        print(json.dumps(result,ensure_ascii=False),file=stdout)
        return 0
    except Exception as e:
        print(json.dumps({"status":"error","error":str(e)},ensure_ascii=False),file=stdout)
        return 1

if __name__=="__main__": sys.exit(main())
