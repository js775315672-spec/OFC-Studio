import unittest,re
from collections import Counter

def words(text):
    if not isinstance(text,str): raise ValueError("text required")
    return re.findall(r"[^\W_]+(?:['’-][^\W_]+)*",text,re.UNICODE)

def execute(tool,text):
    if not isinstance(text,str): raise ValueError("text required")
    if tool=="word_count": return len(words(text))
    if tool=="line_count": return len(text.splitlines())
    if tool=="word_frequency": return dict(Counter(w.casefold() for w in words(text)))
    if tool=="unique_lines": return list(dict.fromkeys(text.splitlines()))
    raise ValueError("unknown text tool")

class Tests(unittest.TestCase):
    def test_korean(self): self.assertEqual(execute("word_count","안녕 세계! 안녕"),3)
    def test_frequency(self): self.assertEqual(execute("word_frequency","Hello hello WORLD"),{"hello":2,"world":1})
    def test_lines(self): self.assertEqual(execute("unique_lines","a\nb\na"),["a","b"])
    def test_empty(self): self.assertEqual(execute("line_count",""),0)
    def test_invalid(self):
        with self.assertRaises(ValueError): execute("shell","x")
