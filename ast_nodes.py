class NumberExpr:
    def __init__(self, value):
        self.value = int(value)

class VariableExpr:
    def __init__(self, name):
        self.name = name

class BinaryExpr:
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right

class VarDecl:
    def __init__(self, name, expr=None):
        self.name = name
        self.expr = expr

class FunctionDef:
    def __init__(self, name, args, body):
        self.name = name
        self.args = args
        self.body = body

class IncludeStmt:
    def __init__(self, header):
        self.header = header

class UsingNamespaceStmt:
    def __init__(self, namespace):
        self.namespace = namespace

class CoutStmt:
    def __init__(self, vars):
        self.vars = vars  # list of variable names or literals
