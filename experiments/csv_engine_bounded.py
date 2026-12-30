import csv, io, re
from fractions import Fraction

def aggregate(data, column, operation):
    if len(data)>1000000: raise ValueError('input too large')
    reader=csv.DictReader(io.StringIO(data))
    if not reader.fieldnames or len(set(reader.fieldnames))!=len(reader.fieldnames) or column not in reader.fieldnames: raise ValueError('invalid header')
    values=[]
    for row in reader:
        if None in row or any(v is None for v in row.values()): raise ValueError('invalid row')
        if len(row[column])>64: raise ValueError('value too long')
        value=row[column].strip()
        if not re.fullmatch(r'[+-]?[0-9]{1,18}(?:\.[0-9]{1,12})?', value): raise ValueError('unsupported numeric format')
        values.append(Fraction(value))
    if not values: raise ValueError('empty data')
    return {'sum':lambda:sum(values),'mean':lambda:sum(values)/len(values),'min':lambda:min(values),'max':lambda:max(values)}[operation]()
