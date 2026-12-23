"""Flow rules of a small weir, used for a demonstration."""


def level(raw):
    return float(raw)


def rule(expression):
    return eval(expression)
