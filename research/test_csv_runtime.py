import json,tempfile,pathlib,unittest
from test_csv_input import column
from unified_runtime import solve
from test_constrained_runtime import local_complete

def analyze(root,name,key,question,complete=local_complete,decimal=False):
    return solve(question,column(root,name,key,decimal=decimal),complete)

class Tests(unittest.TestCase):
    def test_analysis(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/"data.csv"
            original="item,value\na,100\nb,200\nc,300\nd,200\n"
            p.write_text(original,encoding="utf-8")
            def complete(payload):
                return {"choices":[{"message":{"content":json.dumps({"plan":"sum"})}}]}
            self.assertEqual(analyze(d,"data.csv","value","total",complete)["answer"],800)
            self.assertEqual(analyze(d,"data.csv","value","unique total",lambda _:{"choices":[{"message":{"content":json.dumps({"plan":"sort_unique_then_sum"})}}]})["answer"],600)
            self.assertEqual(p.read_text(encoding="utf-8"),original)
            with self.assertRaises(ValueError): analyze(d,"data.csv","missing","total",lambda _:self.fail("unexpected inference"))

    def test_decimal_analysis(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/"decimal.csv"
            p.write_text("value\n0.1\n0.2\n",encoding="utf-8")
            result=analyze(d,"decimal.csv","value","sum",lambda _:{"choices":[{"message":{"content":json.dumps({"tool":"sum"})}}]},decimal=True)
            self.assertEqual(result["answer"],"3/10")
