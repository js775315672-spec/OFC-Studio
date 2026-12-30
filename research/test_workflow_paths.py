import pathlib,re,unittest
class Tests(unittest.TestCase):
    def test_research_workflow_self_trigger(self):
        root=pathlib.Path(__file__).resolve().parents[1]
        for p in (root/".github/workflows").glob("research-*.yml"):
            for line in p.read_text(encoding="utf-8").splitlines():
                if re.match(r"\s*paths:",line):
                    names=re.findall(r"\.github/workflows/[\w.-]+\.yml",line)
                    if names:
                        with self.subTest(workflow=p.name):
                            self.assertIn(p.relative_to(root).as_posix(),names)
