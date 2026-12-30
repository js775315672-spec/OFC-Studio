import unittest,tempfile,pathlib,json
from test_auto_csv import auto_analyze
from test_csv_profile import profile
from test_csv_runtime import analyze
from test_constrained_runtime import local_complete

def resume(root,name,question,choice,complete=local_complete):
    cols=profile(root,name)["columns"]
    if choice not in cols or cols[choice] not in ("integer","decimal"):
        raise ValueError("invalid numeric column")
    return {"column":choice,**analyze(root,name,choice,question,complete,decimal=cols[choice]=="decimal")}

class Tests(unittest.TestCase):
    def test_resume(self):
        with tempfile.TemporaryDirectory() as d:
            pathlib.Path(d,"a.csv").write_text("reps,speed\n5,0.1\n6,0.2\n",encoding="utf-8")
            first=auto_analyze(d,"a.csv","sum",lambda _:self.fail("unexpected inference"))
            self.assertEqual(first["candidates"],["reps","speed"])
            result=resume(d,"a.csv","sum","speed",lambda _:{"choices":[{"message":{"content":"{\"tool\":\"sum\"}"}}]})
            self.assertEqual(result["answer"],"3/10")
            with self.assertRaises(ValueError): resume(d,"a.csv","sum","missing",lambda _:self.fail("invalid inference"))
