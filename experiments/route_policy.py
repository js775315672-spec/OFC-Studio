"""Experimental conservative routing; no execution or authorization implied."""
from enum import Enum
class Route(str, Enum):
    DIRECT = 'direct'
    AGENT = 'agent'
    CLARIFY = 'clarify'

def route(*, requires_tool: bool | None, has_required_inputs: bool = True) -> Route:
    if not has_required_inputs or requires_tool is None:
        return Route.CLARIFY
    return Route.AGENT if requires_tool else Route.DIRECT

if __name__ == '__main__':
    import unittest
    class Tests(unittest.TestCase):
        def test_matrix(self):
            for tool in (True, False, None):
                for inputs in (True, False):
                    expected = Route.CLARIFY if not inputs or tool is None else Route.AGENT if tool else Route.DIRECT
                    self.assertEqual(route(requires_tool=tool, has_required_inputs=inputs), expected)
    unittest.main()
