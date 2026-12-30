import json,sys
from test_request_parser import parse
from test_multidomain import solve

def run(stdin=sys.stdin,stdout=sys.stdout,solver=solve):
    for line in stdin:
        line=line.strip()
        if line in ("exit","quit"): break
        if not line: continue
        try:
            req=parse(line)
            result=solver(req["request"],req["data"])
        except Exception as e:
            result={"status":"error","error":str(e)}
        print(json.dumps(result,ensure_ascii=False),file=stdout,flush=True)
    return 0

if __name__=="__main__": sys.exit(run())
