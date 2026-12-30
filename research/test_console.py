import io,json,unittest
from ofc_console import run
class Tests(unittest.TestCase):
    def test_session(self):
        out=io.StringIO()
        run(io.StringIO('bad\nsum :: [1,2]\nexit\nsum :: [9]\n'),out,lambda q,v:{"answer":sum(v)})
        rows=[json.loads(s) for s in out.getvalue().splitlines()]
        self.assertEqual(len(rows),2)
        self.assertEqual(rows[0]["status"],"error")
        self.assertEqual(rows[1]["answer"],3)
