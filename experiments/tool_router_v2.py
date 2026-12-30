import re
import operator
OPS={'ADD':operator.add,'SUB':operator.sub,'MUL':operator.mul,'DIV':operator.truediv}
def route(response: str):
    raw=response.strip()
    m=re.fullmatch(r'(ADD|SUB|MUL|DIV) (-?[0-9]{1,12}) (-?[0-9]{1,12})',raw)
    if m:
        try: return {'kind':'tool','value':OPS[m[1]](int(m[2]),int(m[3]))}
        except ZeroDivisionError: return {'kind':'invalid','value':None,'error':'division by zero'}
    if raw.split(maxsplit=1) and raw.split(maxsplit=1)[0] in OPS:
        return {'kind':'invalid','value':None}
    return {'kind':'direct','value':response}
