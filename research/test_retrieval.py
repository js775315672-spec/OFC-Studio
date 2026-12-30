import unittest
import re
import unicodedata
from difflib import SequenceMatcher

def normalize(s):
    return " ".join(re.findall(r"\w+",unicodedata.normalize("NFKC",s).casefold()))

def retrieve(query, entries, threshold=.85, margin=.10):
    q=normalize(query)
    if not q: return None
    scores={}
    for phrase,tool in entries:
        p=normalize(phrase)
        if not p: continue
        score=SequenceMatcher(None,q,p,autojunk=False).ratio()
        scores[tool]=max(scores.get(tool,0),score)
    ranked=sorted(scores.items(),key=lambda x:(-x[1],x[0]))
    if not ranked or ranked[0][1]<threshold: return None
    if len(ranked)>1 and ranked[0][1]-ranked[1][1]<margin: return None
    return ranked[0][0]

class Tests(unittest.TestCase):
    def test_exact(self):
        self.assertEqual(retrieve("COUNT UNIQUE!",[("count unique","distinct")]),"distinct")
    def test_unknown(self):
        self.assertIsNone(retrieve("weather",[("count unique","distinct")]))
    def test_conflict(self):
        self.assertIsNone(retrieve("total",[("total","sum"),("total","distinct")]))
    def test_same_tool_aliases(self):
        self.assertEqual(retrieve("total",[("total","sum"),("total!","sum")]),"sum")
    def test_empty(self):
        self.assertIsNone(retrieve("",[("","sum")]))
