# MARIE275 Interpreter

Python interpreter for MARIE275 assembly programs (`.mas`). It supports all 15 required instructions, 16-bit two's-complement arithmetic (`-32768` to `32767`), `--input`, `--trace`, error checking, and the 3 bonus array instructions (`LoadI`, `StoreI`, `AddI`).

## Requirements

- Python 3 (uses standard library only, no extra packages needed).

## Project Files

- `interpreter.py`: main file that reads command-line arguments and runs the program.
- `parser.py`: reads the `.mas` file line by line, removes comments, and splits labels, instructions, and operands.
- `loader.py`: two-pass loader that builds the symbol table and loads instructions and data (`Dec` and `Hex`) into memory.
- `memory.py`: 4096-word memory (`000` to `FFF`) and functions to read/write data and fetch instructions.
- `arithmetic.py`: 16-bit signed arithmetic and bitwise logic functions.
- `executor.py`: fetch-decode-execute loop for all instructions.

## How to Run

Normal run:
```bash
python interpreter.py program.mas
```

Run with input values:
```bash
python interpreter.py program.mas --input 6 7
```

Run with trace mode (printed on `stderr`):
```bash
python interpreter.py program.mas --trace
```

Run with both input and trace:
```bash
python interpreter.py test_cases/test16.mas --input 5 --trace
```

## Supported Instructions

- Data and Arithmetic: `Load X`, `Store X`, `Clear`, `Add X`, `Subt X`, `Mult X`, `Div X`
- Logic: `And X`, `Or X`, `Not`
- Input / Output: `Input`, `Output`
- Control Flow: `Jump X`, `Skipcond C` (`000`, `400`, `800`), `Halt`
- Bonus Array Instructions: `LoadI X`, `StoreI X`, `AddI X`
- Data Words: `Dec n` (`-32768` to `32767`), `Hex h` (`0000` to `FFFF`)

## Running the Test Cases

To run any test case manually from the terminal:

1. Open `test_cases/testN.mas` and check its first line for the required input values (`/ Input: ...` or `/ Input: none`).
2. Run `interpreter.py` with `--input` if values are listed, or without `--input` if the first line says `/ Input: none`:

```bash
# When the first line has input values (e.g., / Input: 6 7):
python interpreter.py test_cases/test1.mas --input 6 7

# When the first line is / Input: none:
python interpreter.py test_cases/test1.mas
```

3. To save the output (both `stdout` and `stderr`) directly into `test_cases/testN_output.txt`, redirect both streams with `> ... 2>&1`:

```bash
python interpreter.py test_cases/test1.mas --input 6 7 > test_cases/test1_output.txt 2>&1
```
