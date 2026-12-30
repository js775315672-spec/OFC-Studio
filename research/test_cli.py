import io,json,unittest
from ofc_cli import main
class Tests(unittest.TestCase):
    def test_success(self):
        out=io.StringIO()
        self.assertEqual(main(io.StringIO('{"request":"sum","data":[1,2]}'),out,lambda q,v:{"answer":sum(v)}),0)
        self.assertEqual(json.loads(out.getvalue()),{"answer":3})
    def test_invalid(self):
        out=io.StringIO()
        self.assertEqual(main(io.StringIO('{"request":"x"}'),out),1)
        self.assertEqual(json.loads(out.getvalue())["status"],"error")
    def test_duplicate(self):
        self.assertEqual(main(io.StringIO('{"request":"x","request":"y","data":[]}'),io.StringIO()),1)
