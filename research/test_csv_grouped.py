import csv,io,unittest,tempfile,pathlib
from fractions import Fraction
from test_workspace import read_text
from test_decimal_tools import parse_decimal

def grouped(root,name,group,value,operation):
    if operation not in ("sum","mean","count"): raise ValueError("unsupported aggregation")
    reader=csv.reader(io.StringIO(read_text(root,name)),strict=True)
    header=next(reader,[])
    if len(set(header))!=len(header) or group not in header or value not in header or group==value:
        raise ValueError("invalid columns")
    gi,vi=header.index(group),header.index(value)
    totals={}
    for row in reader:
        if len(row)!=len(header): raise ValueError("ragged row")
        key=row[gi]
        if not key.strip(): raise ValueError("empty group")
        n,total=totals.get(key,(0,Fraction(0)))
        totals[key]=(n+1,total+(parse_decimal(row[vi].strip()) if operation!="count" else 0))
    return {k:(n if operation=="count" else str(total/n if operation=="mean" else total)) for k,(n,total) in totals.items()}

class Tests(unittest.TestCase):
    def test_grouped(self):
        with tempfile.TemporaryDirectory() as d:
            pathlib.Path(d,"a.csv").write_text("lift,speed\nsquat,0.1\nsquat,0.2\ndeadlift,0.4\n",encoding="utf-8")
            self.assertEqual(grouped(d,"a.csv","lift","speed","mean"),{"squat":"3/20","deadlift":"2/5"})
            self.assertEqual(grouped(d,"a.csv","lift","speed","sum"),{"squat":"3/10","deadlift":"2/5"})
            self.assertEqual(grouped(d,"a.csv","lift","speed","count"),{"squat":2,"deadlift":1})
    def test_invalid(self):
        with tempfile.TemporaryDirectory() as d:
            pathlib.Path(d,"a.csv").write_text("lift,speed\nsquat,NaN\n",encoding="utf-8")
            with self.assertRaises(ValueError): grouped(d,"a.csv","lift","speed","mean")
