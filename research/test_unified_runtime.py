import json,unittest
from unified_runtime import solve
def mock(obj):
    return lambda _:{"choices":[{"message":{"content":json.dumps(obj)}}]}
class Tests(unittest.TestCase):
    def test_composition(self):
        self.assertEqual(solve("unique sum",[2,2,5],mock({"plan":"sort_unique_then_sum"}))["answer"],7)
    def test_text(self):
        self.assertEqual(solve("words","a b",mock({"tool":"word_count"}))["answer"],2)
    def test_abstention(self):
        self.assertEqual(solve("variance",[1,2],mock({"plan":"unsupported"}))["status"],"unsupported")
    def test_invalid(self):
        with self.assertRaises(ValueError): solve("x",[1],mock({"plan":"unknown"}))

    def test_decimal(self):
        self.assertEqual(solve("sum",{"decimals":["0.1","0.2"]},mock({"tool":"sum"}))["answer"],"3/10")
