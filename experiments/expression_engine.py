import ast
from fractions import Fraction
import operator
OPS={ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,ast.Div:operator.truediv}
def calculate(expression):
    if len(expression)>256: raise ValueError('expression too long')
    tree=ast.parse(expression,mode='eval')
    if sum(1 for _ in ast.walk(tree))>64: raise ValueError('too complex')
    def visit(n):
        if isinstance(n,ast.Constant) and type(n.value) is int and abs(n.value)<=10**12: return Fraction(n.value)
        if isinstance(n,ast.UnaryOp) and isinstance(n.op,ast.USub): return -visit(n.operand)
        if isinstance(n,ast.BinOp) and type(n.op) in OPS:
            v=OPS[type(n.op)](visit(n.left),visit(n.right))
            if max(v.numerator.bit_length(),v.denominator.bit_length())>256: raise ValueError('result too large')
            return v
        raise ValueError('unsupported expression')
    return visit(tree.body)
