import os
import sys
from parser import parse_file_text
from loader import load_prog, is_num
from executor import run_prog


def main():
    args = sys.argv[1:]
    if len(args) == 0:
        print("Error: missing file", file=sys.stderr)
        sys.exit(1)

    fname = ""
    inp = []
    trace = False
    i = 0

    try:
        while i < len(args):
            a = args[i]
            if a == "--trace":
                trace = True
                i = i + 1
            elif a == "--input":
                i = i + 1
                while i < len(args) and not args[i].startswith("--"):
                    if fname == "" and args[i].lower().endswith(".mas"):
                        break
                    if not is_num(args[i]):
                        raise ValueError("Error: invalid input")
                    n = int(args[i])
                    if n < -32768 or n > 32767:
                        raise ValueError("Error: input out of range")
                    inp.append(n)
                    i = i + 1
            elif a.startswith("-"):
                raise ValueError("Error: unknown option " + a)
            else:
                if fname != "":
                    raise ValueError("Error: extra argument")
                fname = a
                i = i + 1

        if fname == "":
            raise ValueError("Error: missing file")
        if not os.path.isfile(fname):
            raise ValueError("Error: file not found")

        f = open(fname, "r", encoding="utf-8-sig")
        txt = f.read()
        f.close()

        rows = parse_file_text(txt)
        mem, sym = load_prog(rows)
        run_prog(mem, inp, trace)

    except Exception as e:
        sys.stdout.flush()
        msg = str(e)
        if not msg.startswith("Error"):
            msg = "Error: " + msg
        print(msg, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
