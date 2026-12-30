import csv,io,re,unittest
from test_workspace import read_text

def column(root,name,key,decimal=False):
    reader=csv.reader(io.StringIO(read_text(root,name)),strict=True)
    header=next(reader,[])
    if len(set(header))!=len(header) or key not in header: raise ValueError("missing or ambiguous column")
    idx=header.index(key)
    values=[]
    for row in reader:
        if len(row)!=len(header): raise ValueError("ragged row")
        v=row[idx].strip()
        if decimal:
            from test_decimal_tools import parse_decimal
            parse_decimal(v)
            values.append(v)
            continue
        if not re.fullmatch(r"[+-]?[0-9]{1,100}",v): raise ValueError("integer column required")
        values.append(int(v))
    return {"decimals":values} if decimal else values

class Tests(unittest.TestCase):
    def test_column(self):
        import tempfile,pathlib
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/"a.csv"
            p.write_text("name,value\na,2\nb,-3\n",encoding="utf-8")
            self.assertEqual(column(d,"a.csv","value"),[2,-3])
            p.write_text("value,value\n1,2\n",encoding="utf-8")
            with self.assertRaises(ValueError): column(d,"a.csv","value")
            p.write_text("value\n1.5\n",encoding="utf-8")
            with self.assertRaises(ValueError): column(d,"a.csv","value")

    def test_decimal_column(self):
        import tempfile,pathlib
        with tempfile.TemporaryDirectory() as d:
            pathlib.Path(d,"a.csv").write_text("value\n0.1\n2\n-0.2\n",encoding="utf-8")
            self.assertEqual(column(d,"a.csv","value",decimal=True),{"decimals":["0.1","2","-0.2"]})
