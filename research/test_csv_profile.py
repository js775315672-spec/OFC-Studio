import csv,io,re,unittest,tempfile,pathlib
from test_workspace import read_text
from test_decimal_tools import parse_decimal

def profile(root,name):
    reader=csv.reader(io.StringIO(read_text(root,name)),strict=True)
    header=next(reader,[])
    if not header or any(not h.strip() for h in header) or len(set(header))!=len(header):
        raise ValueError("invalid header")
    kinds=["integer"]*len(header)
    count=0
    for row in reader:
        if len(row)!=len(header): raise ValueError("ragged row")
        count+=1
        for i,v in enumerate(row):
            v=v.strip()
            if kinds[i]=="text": continue
            try: parse_decimal(v)
            except ValueError: kinds[i]="text"; continue
            if "." in v: kinds[i]="decimal"
    return {"rows":count,"columns":dict(zip(header,kinds if count else ["unknown"]*len(header)))}

class Tests(unittest.TestCase):
    def test_profile(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d,"a.csv")
            p.write_text("name,reps,speed\na,5,0.4\nb,6,1\n",encoding="utf-8")
            self.assertEqual(profile(d,"a.csv"),{"rows":2,"columns":{"name":"text","reps":"integer","speed":"decimal"}})
    def test_empty(self):
        with tempfile.TemporaryDirectory() as d:
            pathlib.Path(d,"a.csv").write_text("x\n",encoding="utf-8")
            self.assertEqual(profile(d,"a.csv")["columns"],{"x":"unknown"})
