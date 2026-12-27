def fix16(x):
    return ((x + 32768) % 65536) - 32768


def add_num(a, b):
    return fix16(a + b)


def sub_num(a, b):
    return fix16(a - b)


def mul_num(a, b):
    return fix16(a * b)


def div_num(a, b, line):
    if b == 0:
        raise ValueError(f"Error (line {line}): division by zero")
    return fix16(int(a / b))


def and_num(a, b):
    return fix16((a & 65535) & (b & 65535))


def or_num(a, b):
    return fix16((a & 65535) | (b & 65535))


def not_num(a):
    return fix16((~a) & 65535)
