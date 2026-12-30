import unittest
from math import comb

def paired_gate(control, candidate):
    if len(control) != len(candidate) or not control:
        raise ValueError("paired nonempty observations required")
    if any(type(x) is not bool for x in [*control,*candidate]):
        raise ValueError("boolean correctness required")
    wins=sum(not a and b for a,b in zip(control,candidate))
    losses=sum(a and not b for a,b in zip(control,candidate))
    n=wins+losses
    p=min(1.0,2*sum(comb(n,k) for k in range(min(wins,losses)+1))/2**n)
    return dict(wins=wins,losses=losses,p=p,gain=(wins-losses)/len(control))

class TestGate(unittest.TestCase):
    def test_no_change(self):
        self.assertEqual(paired_gate([True],[True])["p"],1)
    def test_six_wins(self):
        self.assertEqual(paired_gate([False]*6,[True]*6)["p"],0.03125)
    def test_mixed(self):
        self.assertEqual(paired_gate([True,False],[False,True])["gain"],0)
    def test_invalid(self):
        with self.assertRaises(ValueError): paired_gate([1],[True])
    def test_unequal(self):
        with self.assertRaises(ValueError): paired_gate([True],[])
