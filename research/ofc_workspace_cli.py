import argparse,json,sys
from test_file_runtime import analyze as text_analyze
from test_csv_runtime import analyze as csv_analyze

def main(argv=None):
    p=argparse.ArgumentParser()
    p.add_argument("--root",required=True)
    p.add_argument("--file",required=True)
    p.add_argument("--column")
    p.add_argument("request")
    a=p.parse_args(argv)
    try:
        result=csv_analyze(a.root,a.file,a.column,a.request) if a.column is not None else text_analyze(a.root,a.file,a.request)
        print(json.dumps(result,ensure_ascii=False))
        return 0
    except Exception as e:
        print(json.dumps({"status":"error","error":str(e)},ensure_ascii=False))
        return 1

if __name__=="__main__": sys.exit(main())
