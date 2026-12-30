import pathlib,tempfile,unittest,json
from test_workspace import read_text
from test_multidomain import solve
from test_constrained_runtime import local_complete

def analyze(root,name,question,complete=local_complete):
    text=read_text(root,name)
    return solve(question,text,complete)

class Tests(unittest.TestCase):
    def test_file(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/"notes.md"
            p.write_text("hello hello world",encoding="utf-8")
            def complete(payload):
                return {"choices":[{"message":{"content":json.dumps({"tool":"word_frequency"})}}]}
            result=analyze(d,"notes.md","word frequencies",complete)
            self.assertEqual(result["answer"],{"hello":2,"world":1})
            self.assertEqual(p.read_text(encoding="utf-8"),"hello hello world")
    def test_no_inference_on_invalid_path(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError): analyze(d,"../secret.txt","count",lambda p:self.fail("unexpected inference"))
