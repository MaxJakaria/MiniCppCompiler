from ir import IRInstr

class Optimizer:
    def __init__(self, ir_list):
        self.ir = ir_list

    def is_int_literal(self, s):
        try:
            int(s)
            return True
        except Exception:
            return False

    def constant_folding(self):
        new_ir = []
        for instr in self.ir:
            # fold binary ops only when both args are integer literals
            if instr.op in ("+", "-", "*", "/") and instr.arg1 is not None and instr.arg2 is not None:
                if self.is_int_literal(instr.arg1) and self.is_int_literal(instr.arg2):
                    a = int(instr.arg1)
                    b = int(instr.arg2)
                    if instr.op == "+":
                        val = a + b
                    elif instr.op == "-":
                        val = a - b
                    elif instr.op == "*":
                        val = a * b
                    elif instr.op == "/":
                        val = a // b
                    # replace with MOV result, literal
                    new_ir.append(IRInstr("MOV", str(val), None, instr.result))
                    continue
           
            new_ir.append(instr)
        self.ir = new_ir
        return self.ir

    
    def run_all(self):
        self.constant_folding()
        return self.ir
