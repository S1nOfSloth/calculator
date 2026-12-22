import operator

OPERATIONS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "^": operator.pow,
    "%": operator.mod,
}


def calculate(a, b, op):
    if op not in OPERATIONS:
        raise ValueError("неизвестная операция")
    if op in ("/", "%") and b == 0:
        raise ZeroDivisionError("деление на ноль")
    result = OPERATIONS[op](a, b)
    if isinstance(result, complex):
        raise ValueError("результат не является действительным числом")
    return result
