from arithmetic import fix16
from memory import make_mem


def is_hex(s):
    if s == "":
        return False
    hx = "0123456789abcdefABCDEF"
    for c in s:
        if c not in hx:
            return False
    return True


def is_num(s):
    if s == "":
        return False
    if s[0] == "-" or s[0] == "+":
        s = s[1:]
    return s.isdigit()


def get_addr(arg, sym, line):
    if arg in sym:
        return sym[arg]
    if arg.startswith("-") and is_hex(arg[1:]):
        raise ValueError(f"Error (line {line}): address out of range")
    if is_hex(arg):
        a = int(arg, 16)
        if a >= 0 and a <= 4095:
            return a
        if arg[0].isdigit() or arg.isupper():
            raise ValueError(f"Error (line {line}): address out of range")
    raise ValueError(f"Error (line {line}): undefined label {arg}")


def load_prog(rows):
    sym = {}
    for i in range(len(rows)):
        ln = rows[i]["line"]
        if i > 4095:
            raise ValueError(f"Error (line {ln}): address out of range")
        lbl = rows[i]["label"]
        if lbl != "":
            if lbl in sym:
                raise ValueError(f"Error (line {ln}): duplicate label {lbl}")
            sym[lbl] = i

    mem = make_mem()

    for i in range(len(rows)):
        r = rows[i]
        op = r["op"]
        arg = r["arg"]
        ln = r["line"]

        if op == "Dec":
            if not is_num(arg):
                raise ValueError(f"Error (line {ln}): invalid number")
            v = int(arg)
            if v < -32768 or v > 32767:
                raise ValueError(f"Error (line {ln}): number out of range")
            mem[i] = {"kind": "data", "val": v, "op": "", "arg": 0, "txt": "", "line": ln}

        elif op == "Hex":
            if arg.startswith("-") and is_hex(arg[1:]):
                raise ValueError(f"Error (line {ln}): number out of range")
            if not is_hex(arg):
                raise ValueError(f"Error (line {ln}): invalid hex number")
            v = int(arg, 16)
            if v < 0 or v > 65535:
                raise ValueError(f"Error (line {ln}): number out of range")
            mem[i] = {"kind": "data", "val": fix16(v), "op": "", "arg": 0, "txt": "", "line": ln}

        elif op == "Skipcond":
            if arg != "000" and arg != "400" and arg != "800":
                raise ValueError(f"Error (line {ln}): invalid skipcond value")
            mem[i] = {"kind": "inst", "val": 0, "op": op, "arg": arg, "txt": op + " " + arg, "line": ln}

        elif arg == "":
            mem[i] = {"kind": "inst", "val": 0, "op": op, "arg": 0, "txt": op, "line": ln}

        else:
            adr = get_addr(arg, sym, ln)
            mem[i] = {"kind": "inst", "val": 0, "op": op, "arg": adr, "txt": op + " " + arg, "line": ln}

    return mem, sym
