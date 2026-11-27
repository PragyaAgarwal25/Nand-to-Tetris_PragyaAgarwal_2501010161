
import sys
import re

DEST = {
    "": "000", "M": "001", "D": "010", "MD": "011",
    "A": "100", "AM": "101", "AD": "110", "AMD": "111"
}

JUMP = {
    "": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"
}

COMP = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "M": "1110000",
    "!D": "0001101", "!A": "0110001", "!M": "1110001",
    "-D": "0001111", "-A": "0110011", "-M": "1110011",
    "D+1": "0011111", "A+1": "0110111", "M+1": "1110111",
    "D-1": "0001110", "A-1": "0110010", "M-1": "1110010",
    "D+A": "0000010", "D+M": "1000010",
    "D-A": "0010011", "D-M": "1010011",
    "A-D": "0000111", "M-D": "1000111",
    "D&A": "0000000", "D&M": "1000000",
    "D|A": "0010101", "D|M": "1010101"
}

SYMBOLS = {
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576
}

for i in range(16):
    SYMBOLS["R" + str(i)] = i


def clean_lines(filename):
    with open(filename, "r") as file:
        lines = file.readlines()

    result = []

    for line_no, line in enumerate(lines, start=1):
        line = line.split("//")[0].strip()
        line = line.replace(" ", "").replace("\t", "")

        if line:
            result.append((line_no, line))

    return result


def first_pass(lines):
    rom_address = 0

    for line_no, line in lines:
        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1]

            if not re.fullmatch(r"[A-Za-z_.$:][A-Za-z0-9_.$:]*", label):
                raise ValueError(f"Line {line_no}: Invalid label '{line}'")

            if label in SYMBOLS:
                raise ValueError(
                    f"Line {line_no}: Duplicate or reserved label '{label}'"
                )

            SYMBOLS[label] = rom_address
        else:
            if line.startswith("(") or line.endswith(")"):
                raise ValueError(f"Line {line_no}: Invalid label syntax")
            rom_address += 1


def assemble_a(line, line_no, next_variable):
    value = line[1:]

    if value.isdigit():
        address = int(value)
    else:
        if not re.fullmatch(r"[A-Za-z_.$:][A-Za-z0-9_.$:]*", value):
            raise ValueError(f"Line {line_no}: Invalid A-instruction '{line}'")

        if value not in SYMBOLS:
            SYMBOLS[value] = next_variable[0]
            next_variable[0] += 1

        address = SYMBOLS[value]

    if not 0 <= address <= 32767:
        raise ValueError(f"Line {line_no}: Address out of range")

    return format(address, "016b")


def assemble_c(line, line_no):
    if line.count("=") > 1 or line.count(";") > 1:
        raise ValueError(f"Line {line_no}: Invalid C-instruction '{line}'")

    if ";" in line:
        instruction, jump = line.split(";")
    else:
        instruction, jump = line, ""

    if "=" in instruction:
        dest, comp = instruction.split("=")
    else:
        dest, comp = "", instruction

    if comp not in COMP:
        raise ValueError(f"Line {line_no}: Invalid comp '{comp}'")

    if dest not in DEST:
        raise ValueError(f"Line {line_no}: Invalid dest '{dest}'")

    if jump not in JUMP:
        raise ValueError(f"Line {line_no}: Invalid jump '{jump}'")

    return "111" + COMP[comp] + DEST[dest] + JUMP[jump]


def assemble(filename):
    lines = clean_lines(filename)

    # First pass: collect label addresses
    first_pass(lines)

    # Second pass: generate machine code
    machine_code = []
    next_variable = [16]

    for line_no, line in lines:
        if line.startswith("(") and line.endswith(")"):
            continue

        if line.startswith("@"):
            machine_code.append(
                assemble_a(line, line_no, next_variable)
            )
        else:
            machine_code.append(
                assemble_c(line, line_no)
            )

    output_file = filename.rsplit(".", 1)[0] + ".hack"

    with open(output_file, "w") as file:
        file.write("\n".join(machine_code) + "\n")

    print("Assembly completed successfully!")
    print("Output file:", output_file)
    print("Total instructions:", len(machine_code))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python assembler.py filename.asm")
        sys.exit(1)

    try:
        assemble(sys.argv[1])
    except (ValueError, OSError) as error:
        print("Assembler Error:", error)
        sys.exit(1)
