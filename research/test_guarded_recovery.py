import re
import unittest

def guarded(content):
    if '<think>' in content and '</think>' not in content: return None
    answer=content.rsplit('</think>',1)[-1].strip().casefold()
    names=set(re.findall(r'\b(?:sum|distinct)\b',answer))
    if len(names)!=1: return None
    tool=next(iter(names))
    if answer==tool: return tool
    if re.search(r"\b(?:not|never|avoid|wrong|incorrect|cannot|don't|instead|maybe|perhaps|if|unless)\b",answer): return None
    plain=answer.replace('*','').replace('`','')
    if re.search(r'\b(?:use(?: the)?|select\s*:?)\s+'+tool+r'\b',plain): return tool
    return None

class Tests(unittest.TestCase):
    def test_positive(self):
        for s,t in [('use the DISTINCT function','distinct'),('select sum','sum'),('Select: DISTINCT','distinct'),('use the SUM function','sum')]:
            self.assertEqual(guarded(s),t)
    def test_negative(self):
        for s in ['Do not use SUM','Never select distinct','Maybe use sum','Use sum or distinct','<think>use sum','The sum is wrong','if needed use sum','sum is available','Use summary']:
            self.assertIsNone(guarded(s))
