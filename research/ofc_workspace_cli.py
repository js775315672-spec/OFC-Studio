import argparse,json,sys
from test_csv_dispatch import solve as dispatch_csv
from test_auto_csv import auto_analyze
from test_csv_resume import resume
from test_group_runtime import solve as group_analyze
from test_file_runtime import analyze as text_analyze
from test_csv_runtime import analyze as csv_analyze

def main(argv=None):
    p=argparse.ArgumentParser()
    p.add_argument("--root",required=True)
    p.add_argument("--file",required=True)
    p.add_argument("--column")
    p.add_argument("--smart",action="store_true",help="automatically select CSV analysis type")
    p.add_argument("--resume-column",help="resolve an ambiguous numeric column without repeating selection")
    p.add_argument("--group",action="store_true",help="AI grouped CSV analysis")
    p.add_argument("--auto",action="store_true",help="select numeric CSV column automatically")
    p.add_argument("--decimal",action="store_true",help="exact decimal CSV arithmetic")
    p.add_argument("request")
    a=p.parse_args(argv)
    try:
        if a.smart:
            if a.group or a.auto or a.column is not None or a.decimal or a.resume_column is not None: raise ValueError("--smart conflicts with other modes")
            print(json.dumps(dispatch_csv(a.root,a.file,a.request),ensure_ascii=False))
            return 0
        if a.resume_column is not None:
            if a.group or a.auto or a.column is not None or a.decimal: raise ValueError("--resume-column conflicts with other modes")
            print(json.dumps(resume(a.root,a.file,a.request,a.resume_column),ensure_ascii=False))
            return 0
        if a.group:
            if a.auto or a.column is not None or a.decimal: raise ValueError("--group conflicts with other analysis modes")
            print(json.dumps(group_analyze(a.root,a.file,a.request),ensure_ascii=False))
            return 0
        if a.auto:
            if a.column is not None or a.decimal: raise ValueError("--auto conflicts with --column or --decimal")
            print(json.dumps(auto_analyze(a.root,a.file,a.request),ensure_ascii=False))
            return 0
        if a.decimal and a.column is None: raise ValueError("--decimal requires --column")
        result=csv_analyze(a.root,a.file,a.column,a.request,decimal=a.decimal) if a.column is not None else text_analyze(a.root,a.file,a.request)
        print(json.dumps(result,ensure_ascii=False))
        return 0
    except Exception as e:
        print(json.dumps({"status":"error","error":str(e)},ensure_ascii=False))
        return 1

if __name__=="__main__": sys.exit(main())
