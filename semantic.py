from ast_nodes import *

class SemanticError(Exception):
    pass

class SemanticAnalyzer:
    def __init__(self):
        self.symbol_table = {}
        self.has_main = False
        self.headers = set()          # track included headers
        self.used_namespaces = set()  # track used namespaces

    def eval_expr(self, expr):
        if isinstance(expr, NumberExpr):
            return expr.value
        elif isinstance(expr, VariableExpr):
            name = expr.name.replace("std::","")
            if name not in self.symbol_table:
                raise SemanticError(f"Variable '{name}' used before declaration")
            return self.symbol_table[name]
        elif isinstance(expr, BinaryExpr):
            left = self.eval_expr(expr.left)
            right = self.eval_expr(expr.right)
            if expr.op == '+': return left + right
            if expr.op == '-': return left - right
            if expr.op == '*': return left * right
            if expr.op == '/':
                if right == 0:
                    raise SemanticError("error: Division by zero")
                return left // right
        else:
            raise SemanticError("Invalid expression")

    def exec_stmt(self, stmt):
        if isinstance(stmt, IncludeStmt):
            self.headers.add(stmt.header.replace('<','').replace('>',''))

        elif isinstance(stmt, UsingNamespaceStmt):
            self.used_namespaces.add(stmt.namespace)  # track namespace

        elif isinstance(stmt, FunctionDef):
            if stmt.name == "main":
                self.has_main = True
            for s in stmt.body:
                self.exec_stmt(s)

        elif isinstance(stmt, VarDecl):
            if stmt.name in self.symbol_table:
                raise SemanticError(f"Variable '{stmt.name}' already declared")
            val = self.eval_expr(stmt.expr) if stmt.expr else 0
            self.symbol_table[stmt.name] = val
            print(f"[Semantic] Declare {stmt.name} = {val}")

        elif isinstance(stmt, CoutStmt):
            # Check header
            if "iostream" not in self.headers:
                raise SemanticError("Header <iostream> required for 'cout'")
            # Check namespace if std:: not used
            for var in stmt.vars:
                if not var.startswith("std::") and "std" not in self.used_namespaces:
                    raise SemanticError("Namespace std required for 'cout'")
            # Evaluate variables
            output = []
            for var in stmt.vars:
                name = var.replace("std::","")
                if name not in self.symbol_table:
                    raise SemanticError(f"Variable '{name}' used before declaration")
                output.append(f"{name} = {self.symbol_table[name]}")
            print("[Output]", ", ".join(output))

    def exec_program(self, stmts):
        for s in stmts:
            self.exec_stmt(s)
        if not self.has_main:
            raise SemanticError("No 'main()' function found")
