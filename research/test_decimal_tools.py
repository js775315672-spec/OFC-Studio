import re,unittest
from fractions import Fraction
def parse_decimal(value):
    if type(value) is not str or not re.fullmatch(r"[+-]?[0-9]{1,100}(?:\.[0-9]{1,100})?",value):
        raise ValueError("expected bounded decimal string")
    return Fraction(value)
def execute(tool,values):
    if not isinstance(values,list): raise ValueError("expected list")
    data=[parse_decimal(v) for v in values]
    if tool=="sum": return str(sum(data,Fraction(0)))
    if tool=="mean" and data: return str(sum(data,Fraction(0))/len(data))
    if tool=="minimum" and data: return str(min(data))
    if tool=="maximum" and data: return str(max(data))
    raise ValueError("unsupported operation or empty input")
class Tests(unittest.TestCase):
    def test_exact(self):
        self.assertEqual(execute("sum",["0.1","0.2"]),"3/10")
        self.assertEqual(execute("mean",["1.25","2.75"]),"2")
    def test_negative(self):
        self.assertEqual(execute("minimum",["-2.5","-0.1"]),"-5/2")
    def test_invalid(self):
        for x in ["NaN","1e3","1/2","",1.2]:
            with self.assertRaises(ValueError): execute("sum",[x])
