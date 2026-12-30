import pathlib,subprocess,sys,tempfile,json,unittest
class Tests(unittest.TestCase):
    def test_invalid_column(self):
        with tempfile.TemporaryDirectory() as d:
            (pathlib.Path(d)/"data.csv").write_text("value\n1\n",encoding="utf-8")
            cli=pathlib.Path(__file__).with_name("ofc_workspace_cli.py")
            p=subprocess.run([sys.executable,str(cli),"--root",d,"--file","data.csv","--column","missing","sum"],capture_output=True,text=True,timeout=10)
            self.assertEqual(p.returncode,1)
            self.assertEqual(json.loads(p.stdout)["status"],"error")
