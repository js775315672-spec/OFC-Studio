import unittest

def assess(expected_tool, selected_tool, values):
    tools={"sum":sum,"distinct":lambda x:len(set(x))}
    if expected_tool not in tools:
        raise ValueError("unknown expected tool")
    expected=tools[expected_tool](values)
    actual=tools[selected_tool](values) if selected_tool in tools else None
    return {"intent_correct":selected_tool==expected_tool,
            "answer_correct":actual==expected,
            "accepted":selected_tool==expected_tool and actual==expected}

class SemanticTests(unittest.TestCase):
    def test_collision(self):
        r=assess("distinct","sum",[1])
        self.assertTrue(r["answer_correct"])
        self.assertFalse(r["accepted"])
    def test_correct(self):
        self.assertTrue(assess("distinct","distinct",[4,4,2])["accepted"])
    def test_unknown(self):
        self.assertFalse(assess("sum","invented",[1])["accepted"])
    def test_wrong(self):
        self.assertFalse(assess("sum","distinct",[5,5])["answer_correct"])
