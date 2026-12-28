import sys
from arithmetic import add_num, sub_num, mul_num, div_num, and_num, or_num, not_num, fix16
from memory import get_inst, get_val, set_val


def run_prog(mem, inp, trace):
    ac = 0
    pc = 0
    steps = 0
    last_line = 1
    nums = list(inp)
    idx = 0

    while True:
        cur_pc = pc
        inst = get_inst(mem, cur_pc, last_line)
        ln = inst["line"]

        if steps >= 100000:
            raise ValueError(f"Error (line {ln}): too many steps")

        op = inst["op"]
        x = inst["arg"]
        pc = pc + 1

        if op == "Load":
            ac = get_val(mem, x, ln)
        elif op == "Store":
            set_val(mem, x, ac, ln)
        elif op == "Clear":
            ac = 0
        elif op == "Add":
            ac = add_num(ac, get_val(mem, x, ln))
        elif op == "Subt":
            ac = sub_num(ac, get_val(mem, x, ln))
        elif op == "Mult":
            ac = mul_num(ac, get_val(mem, x, ln))
        elif op == "Div":
            ac = div_num(ac, get_val(mem, x, ln), ln)
        elif op == "And":
            ac = and_num(ac, get_val(mem, x, ln))
        elif op == "Or":
            ac = or_num(ac, get_val(mem, x, ln))
        elif op == "Not":
            ac = not_num(ac)
        elif op == "Input":
            if idx >= len(nums):
                raise ValueError(f"Error (line {ln}): no input left")
            ac = fix16(nums[idx])
            idx = idx + 1
        elif op == "Output":
            print(ac, flush=True)
        elif op == "Jump":
            pc = x
        elif op == "Skipcond":
            if x == "000" and ac < 0:
                pc = pc + 1
            elif x == "400" and ac == 0:
                pc = pc + 1
            elif x == "800" and ac > 0:
                pc = pc + 1
        elif op == "LoadI":
            p = get_val(mem, x, ln)
            if p < 0 or p > 4095:
                raise ValueError(f"Error (line {ln}): address out of range")
            ac = get_val(mem, p, ln)
        elif op == "StoreI":
            p = get_val(mem, x, ln)
            if p < 0 or p > 4095:
                raise ValueError(f"Error (line {ln}): address out of range")
            set_val(mem, p, ac, ln)
        elif op == "AddI":
            p = get_val(mem, x, ln)
            if p < 0 or p > 4095:
                raise ValueError(f"Error (line {ln}): address out of range")
            ac = add_num(ac, get_val(mem, p, ln))

        steps = steps + 1
        last_line = ln

        if trace:
            print(f"{cur_pc:03X}  {inst['txt']}   AC={ac}", file=sys.stderr)

        if op == "Halt":
            break
