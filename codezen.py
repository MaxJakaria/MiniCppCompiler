# codegen.py
from ir import IRInstr

class CodeGenerator:
    def __init__(self, ir_list):
        self.ir = ir_list

    def generate(self):
        lines = []
        for instr in self.ir:
            if instr.op == "MOV":
                # MOV dest, src
                lines.append(f"MOV {instr.result}, {instr.arg1}")
            elif instr.op in ("+", "-", "*", "/"):
                op_map = {"+": "ADD", "-": "SUB", "*": "MUL", "/": "DIV"}
                lines.append(f"{op_map[instr.op]} {instr.result}, {instr.arg1}, {instr.arg2}")
            elif instr.op == "PRINT":
                lines.append(f"OUT {instr.arg1}")
            else:
                lines.append(f"# UNKNOWN {instr}")
        return "\n".join(lines)
