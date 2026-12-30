import pathlib,tempfile,unittest

def read_text(root,name,limit=262144):
    root=pathlib.Path(root).resolve(strict=True)
    rel=pathlib.Path(name)
    if rel.is_absolute() or ".." in rel.parts: raise ValueError("relative workspace path required")
    p=(root/rel).resolve(strict=True)
    if not p.is_relative_to(root) or not p.is_file() or p.suffix.lower() not in {".txt",".md",".csv"}: raise ValueError("unsupported workspace file")
    with p.open("rb") as f: data=f.read(limit+1)
    if len(data)>limit: raise ValueError("file too large")
    return data.decode("utf-8")

class Tests(unittest.TestCase):
    def test_read(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/"a.txt"
            p.write_text("hello",encoding="utf-8")
            self.assertEqual(read_text(d,"a.txt"),"hello")
            with self.assertRaises(ValueError): read_text(d,"a.txt",2)
            with self.assertRaises(ValueError): read_text(d,"../a.txt")
            with self.assertRaises(ValueError): read_text(d,str(p))
    def test_extension(self):
        with tempfile.TemporaryDirectory() as d:
            (pathlib.Path(d)/"a.exe").touch()
            with self.assertRaises(ValueError): read_text(d,"a.exe")
