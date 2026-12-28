from arithmetic import fix16


def make_mem():
    m = []
    for i in range(4096):
        m.append({"kind": "empty", "val": 0, "op": "", "arg": 0, "txt": "", "line": 0})
    return m


def get_val(m, addr, line):
    if addr < 0 or addr > 4095:
        raise ValueError(f"Error (line {line}): address out of range")
    if m[addr]["kind"] == "inst":
        raise ValueError(f"Error (line {line}): cannot read instruction as data")
    if m[addr]["kind"] == "data":
        return m[addr]["val"]
    return 0


def set_val(m, addr, val, line):
    if addr < 0 or addr > 4095:
        raise ValueError(f"Error (line {line}): address out of range")
    old_line = m[addr]["line"]
    if old_line == 0:
        old_line = line
    m[addr] = {"kind": "data", "val": fix16(val), "op": "", "arg": 0, "txt": "", "line": old_line}


def get_inst(m, addr, last_line):
    if addr < 0 or addr > 4095:
        raise ValueError(f"Error (line {last_line}): executing unused memory")
    if m[addr]["kind"] == "data":
        ln = m[addr]["line"]
        if ln == 0:
            ln = last_line
        raise ValueError(f"Error (line {ln}): executing data")
    if m[addr]["kind"] == "empty":
        raise ValueError(f"Error (line {last_line}): executing unused memory")
    return m[addr]
