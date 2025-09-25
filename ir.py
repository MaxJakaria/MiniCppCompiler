# ir.py
from typing import List

class IRInstr:
    def __init__(self, op, arg1=None, arg2=None, result=None):
        # op: "MOV", "+", "-", "*", "/", "PRINT"
        # arg1, arg2: operands (strings: var name or literal)
        # result: destination (string)
        self.op = op
        self.arg1 = arg1
        self.arg2 = arg2
        self.result = result

    def __repr__(self):
        if self.op == "MOV":
            return f"MOV {self.result}, {self.arg1}"
        if self.op == "PRINT":
            return f"PRINT {self.arg1}"
        if self.arg2 is not None:
            return f"{self.result} = {self.arg1} {self.op} {self.arg2}"
        else:
            return f"{self.op} {self.arg1} -> {self.result}"


class IRGenerator:
    def __init__(self):
        self.instructions: List[IRInstr] = []
        self.temp_count = 0

    def new_temp(self):
        self.temp_count += 1
        return f"t{self.temp_count}"

    def gen_expr(self, expr):
        """
        Returns a string referencing either:
         - a literal like '10'
         - a variable name like 'x'
         - a temporary like 't1'
        and appends IR instructions as needed.
        """
        from ast_nodes import NumberExpr, VariableExpr, BinaryExpr

        if isinstance(expr, NumberExpr):
            # return literal directly (as string)
            return str(expr.value)
        if isinstance(expr, VariableExpr):
            # variable name
            return expr.name.replace("std::", "")
        if isinstance(expr, BinaryExpr):
            left = self.gen_expr(expr.left)
            right = self.gen_expr(expr.right)
            tmp = self.new_temp()
            # op string: keep + - * /
            self.instructions.append(IRInstr(expr.op, left, right, tmp))
            return tmp

        raise RuntimeError("Unknown expr in IR generation")

    def gen_stmt(self, stmt):
        from ast_nodes import VarDecl, CoutStmt, FunctionDef, IncludeStmt, UsingNamespaceStmt

        if isinstance(stmt, IncludeStmt) or isinstance(stmt, UsingNamespaceStmt):
            # IR doesn't need includes/using; ignore
            return

        if isinstance(stmt, FunctionDef):
            # generate IR for every statement in the function body
            for s in stmt.body:
                self.gen_stmt(s)
            return

        if isinstance(stmt, VarDecl):
            if stmt.expr:
                value_ref = self.gen_expr(stmt.expr)
                # emit MOV var, value_ref
                self.instructions.append(IRInstr("MOV", value_ref, None, stmt.name))
            else:
                # default initialize to 0
                self.instructions.append(IRInstr("MOV", "0", None, stmt.name))
            return

        if isinstance(stmt, CoutStmt):
            for v in stmt.vars:
                # variable names may come with std:: prefix in parser/semantic; normalize
                name = v.replace("std::", "")
                self.instructions.append(IRInstr("PRINT", name, None, None))
            return

        # unknown statement: ignore
        return

    def gen_program(self, stmts):
        self.instructions = []
        self.temp_count = 0
        for s in stmts:
            self.gen_stmt(s)
        return self.instructions
