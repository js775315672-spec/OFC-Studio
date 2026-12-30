import json, unittest
from fractions import Fraction

class Registry:
    def __init__(self): self.tools={}
    def register(self,name,description,fn):
        if name in self.tools or not name.isidentifier(): raise ValueError("invalid tool")
        self.tools[name]=(description,fn)
    def schema(self):
        return {"type":"object","properties":{"tool":{"type":"string","enum":list(self.tools)}},"required":["tool"],"additionalProperties":False}
    def execute(self,name,values):
        if not isinstance(values,list) or any(type(v) is not int for v in values): raise ValueError("integer list required")
        return self.tools[name][1](tuple(values))
    def catalog(self):
        return json.dumps({k:v[0] for k,v in self.tools.items()},ensure_ascii=False)

def standard():
    r=Registry()
    r.register("sum","Add all entries",sum)
    r.register("distinct","Count unique entries",lambda v:len(set(v)))
    r.register("sort_unique","Return sorted unique entries",lambda v:sorted(set(v)))
    r.register("mean","Exact arithmetic mean",lambda v:str(Fraction(sum(v),len(v))))
    r.register("minimum","Smallest entry",min)
    r.register("maximum","Largest entry",max)
    return r

class Tests(unittest.TestCase):
    def test_tools(self):
        r=standard()
        self.assertEqual([r.execute(t,[3,3,-1]) for t in r.tools],[5,2,[-1,3],"5/3",-1,3])
    def test_schema(self):
        r=standard()
        self.assertEqual(set(r.schema()["properties"]["tool"]["enum"]),set(r.tools))
        with self.assertRaises(ValueError): r.register("sum","duplicate",sum)
    def test_invalid(self):
        r=standard()
        with self.assertRaises(ValueError): r.execute("sum",[True])
        with self.assertRaises(KeyError): r.execute("shell",[])
        with self.assertRaises(ZeroDivisionError): r.execute("mean",[])
