no_arg = ["clear", "not", "input", "output", "halt"]
one_arg = ["load", "store", "add", "subt", "mult", "div", "and", "or", "jump", "skipcond", "dec", "hex", "loadi", "storei", "addi"]


def check_label(s):
    if s == "":
        return False
    letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    ok = letters + "0123456789_"
    if s[0] not in letters:
        return False
    for c in s:
        if c not in ok:
            return False
    return True


def parse_file_text(text):
    res = []
    line_no = 0

    for raw in text.splitlines():
        line_no = line_no + 1
        s = raw.split("/")[0].strip()
        if s == "":
            continue

        lbl = ""
        if "," in s:
            p = s.split(",", 1)
            left = p[0].strip()
            right = p[1].strip()

            lw = left.split()
            if len(lw) > 1:
                first = lw[0].lower()
                if first in no_arg or first in one_arg:
                    raise ValueError(f"Error (line {line_no}): extra operand")

            if not check_label(left):
                raise ValueError(f"Error (line {line_no}): bad label name")
            if right == "":
                raise ValueError(f"Error (line {line_no}): label without instruction")
            if "," in right:
                raise ValueError(f"Error (line {line_no}): invalid line syntax")

            lbl = left
            s = right

        words = s.split()
        w = words[0].lower()

        if w in no_arg:
            if len(words) > 1:
                raise ValueError(f"Error (line {line_no}): extra operand")
            arg = ""
        elif w in one_arg:
            if len(words) < 2:
                raise ValueError(f"Error (line {line_no}): missing operand")
            if len(words) > 2:
                raise ValueError(f"Error (line {line_no}): extra operand")
            arg = words[1]
        else:
            raise ValueError(f"Error (line {line_no}): unknown instruction {words[0]}")

        if w == "loadi":
            op = "LoadI"
        elif w == "storei":
            op = "StoreI"
        elif w == "addi":
            op = "AddI"
        else:
            op = w.capitalize()

        res.append({"line": line_no, "label": lbl, "op": op, "arg": arg})

    return res
