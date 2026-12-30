import json, statistics, unittest
from pathlib import Path

def metrics(rows):
    pairs={}
    for r in rows:
        key=(r["case"],r["arm"])
        if key in pairs or r["arm"] not in ("direct","tool"): raise ValueError("invalid pair")
        pairs[key]=r
    ids={k[0] for k in pairs}
    if not ids or len(pairs)!=2*len(ids): raise ValueError("incomplete pairs")
    out={}
    for arm in ("direct","tool"):
        group=[pairs[i,arm] for i in ids]
        out[arm]={"n":len(group),"correct":sum(r["correct"] for r in group),"mean_seconds":statistics.mean(r["seconds"] for r in group),"mean_tokens":statistics.mean(r["raw"]["usage"]["completion_tokens"] for r in group)}
    out["wins"]=sum(pairs[i,"tool"]["correct"] and not pairs[i,"direct"]["correct"] for i in ids)
    out["losses"]=sum(pairs[i,"direct"]["correct"] and not pairs[i,"tool"]["correct"] for i in ids)
    return out

class Tests(unittest.TestCase):
    def test_pair(self):
        rows=[dict(case=0,arm=a,correct=a=="tool",seconds=2,raw={"usage":{"completion_tokens":4}}) for a in ("direct","tool")]
        self.assertEqual(metrics(rows)["wins"],1)
        self.assertEqual(metrics(rows)["tool"]["mean_tokens"],4)
        with self.assertRaises(ValueError): metrics(rows[:1])
        with self.assertRaises(ValueError): metrics(rows+rows)

if __name__=="__main__":
    import sys
    if len(sys.argv)==2:
        print(json.dumps(metrics(json.loads(Path(sys.argv[1]).read_text())),indent=2))
    else:
        unittest.main()
