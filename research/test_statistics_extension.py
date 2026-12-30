import unittest
from fractions import Fraction
from collections import Counter
from test_registry import standard

def median(v):
    if not v: raise ValueError("empty input")
    s=sorted(v); n=len(s)
    return str(Fraction(s[(n-1)//2]+s[n//2],2))

def modes(v):
    if not v: raise ValueError("empty input")
    c=Counter(v); m=max(c.values())
    return sorted(k for k,n in c.items() if n==m)

def extended():
    r=standard()
    r.register("median","Middle value of sorted entries; average middle pair if even",median)
    r.register("mode","All most frequent values, sorted",modes)
    r.register("range","Maximum minus minimum",lambda v:max(v)-min(v))
    return r

class Tests(unittest.TestCase):
    def test_observed_failure(self):
        r=extended()
        self.assertEqual(r.execute("median",[1,3,8]),"3")
        self.assertEqual(r.execute("mean",[1,3,8]),"4")
    def test_even(self):
        self.assertEqual(median([8,-1,2,3]),"5/2")
    def test_modes(self):
        self.assertEqual(modes([3,1,3,1,8]),[1,3])
    def test_range(self):
        self.assertEqual(extended().execute("range",[-3,8]),11)
    def test_empty(self):
        for t in ("median","mode","range"):
            with self.assertRaises(ValueError): extended().execute(t,[])
