import json,re,unittest
from test_constrained_runtime import unique

def parse(line):
    if not isinstance(line,str): raise ValueError("text required")
    # Explicit separator avoids guessing which numbers belong to data.
    request,sep,data=line.partition("::")
    if not sep or not request.strip(): raise ValueError("use request :: JSON data")
    value=json.loads(data,object_pairs_hook=unique)
    if not isinstance(value,str) and not (isinstance(value,list) and all(type(x) is int for x in value)): raise ValueError("expected text or integer list")
    return {"request":request.strip(),"data":value}

class Tests(unittest.TestCase):
    def test_numeric(self): self.assertEqual(parse("중앙값 :: [1,3,8]"),{"request":"중앙값","data":[1,3,8]})
    def test_text(self): self.assertEqual(parse('단어 수 :: "a b"')["data"],"a b")
    def test_ambiguous(self):
        for s in ["sum 1 2","sum :: [true]","sum :: {}"]:
            with self.assertRaises(ValueError): parse(s)
