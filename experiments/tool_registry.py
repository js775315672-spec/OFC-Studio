from experiments.expression_engine import calculate
from experiments.csv_engine_bounded import aggregate

def execute(name, arguments):
    if type(arguments) is not dict:
        raise ValueError("expected object")
    if name == "calculate":
        if set(arguments) != {"expression"} or type(arguments["expression"]) is not str:
            raise ValueError("invalid arguments")
        return str(calculate(arguments["expression"]))
    if name == "csv_aggregate":
        if set(arguments) != {"data", "column", "operation"} or any(type(v) is not str for v in arguments.values()):
            raise ValueError("invalid arguments")
        if arguments["operation"] not in {"sum", "mean", "min", "max"}:
            raise ValueError("unsupported operation")
        return str(aggregate(**arguments))
    raise ValueError("unknown tool")
