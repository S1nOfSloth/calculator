import operator

OPERATIONS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
}


def calculate(a, b, op):
    if op not in OPERATIONS:
        raise ValueError("неизвестная операция")
    if op == "/" and b == 0:
        raise ZeroDivisionError("деление на ноль")
    return OPERATIONS[op](a, b)
