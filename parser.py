from ast_nodes import *

def print_ast(node, indent=0):
    prefix = "  " * indent
    if isinstance(node, FunctionDef):
        print(f"{prefix}FunctionDef({node.name})")
        for stmt in node.body:
            print_ast(stmt, indent + 1)
    elif isinstance(node, VarDecl):
        print(f"{prefix}VarDecl({node.name})")
    elif isinstance(node, CoutStmt):
        print(f"{prefix}Cout << {', '.join(node.vars)}")
    elif isinstance(node, IncludeStmt):
        print(f"{prefix}Include({node.header})")
    elif isinstance(node, UsingNamespaceStmt):
        print(f"{prefix}UsingNamespace({node.namespace})")

class Parser:
    def __init__(self, lexer):
        self.tokens = lexer.tokenize()
        self.pos = 0

    def peek(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    def advance(self):
        self.pos += 1

    def parse_program(self):
        stmts = []
        while self.pos < len(self.tokens):
            tok = self.peek()
            if not tok:
                break
            if tok.type == "INCLUDE":
                stmts.append(self.parse_include())
            elif tok.type == "USING":
                stmts.append(self.parse_using_namespace())
            elif tok.type == "INT":
                stmts.append(self.parse_function_or_var())
            elif tok.type == "IDENT" and tok.value == "cout":
                stmts.append(self.parse_cout())
            else:
                self.advance()
        return stmts

    def parse_include(self):
        self.advance()  # skip '#include'
        lt = self.peek()
        if lt.type != "LT":
            raise SyntaxError("Expected '<' after #include")
        self.advance()  # skip '<'
        header_tok = self.peek()
        self.advance()
        gt = self.peek()
        if gt.type != "GT":
            raise SyntaxError("Expected '>' after header name")
        self.advance()
        semicolon = self.peek()
        if semicolon.type == "SEMICOLON":
            raise SyntaxError("Remove ';' after #include")
        # self.advance()
        return IncludeStmt(header_tok.value)

    def parse_using_namespace(self):
        self.advance()  # skip 'using'
        ns_keyword = self.peek()
        if not ns_keyword or ns_keyword.type != "NAMESPACE":
            raise SyntaxError("Expected 'namespace' after 'using'")
        self.advance()  # skip 'namespace'
        ns_tok = self.peek()
        if not ns_tok:
            raise SyntaxError("Expected namespace identifier")
        self.advance()
        semicolon = self.peek()
        if not semicolon or semicolon.type != "SEMICOLON":
            raise SyntaxError("Expected ';' after using namespace")
        self.advance()
        return UsingNamespaceStmt(ns_tok.value)

    def parse_function_or_var(self):
        self.advance()  # skip 'int'
        name_tok = self.peek()
        self.advance()
        tok = self.peek()
        if tok.type == "LPAREN":
            # function definition
            self.advance()  # skip '('
            args = []
            self.advance()  # skip ')'
            self.advance()  # skip '{'
            body = []
            while self.peek().type != "RBRACE":
                stmt = self.parse_statement()
                if stmt:
                    body.append(stmt)
            self.advance()  # skip '}'
            return FunctionDef(name_tok.value, args, body)
        else:
            # variable declaration
            expr = None
            if tok.type == "ASSIGN":
                self.advance()
                expr = self.parse_expr()
            semicolon = self.peek()
            if not semicolon or semicolon.type != "SEMICOLON":
                raise SyntaxError(f"Expected ';' after variable declaration of {name_tok.value}")
            self.advance()
            return VarDecl(name_tok.value, expr)

    def parse_cout(self):
        self.advance()  # skip 'cout'
        vars = []
        while self.peek() and self.peek().type != "SEMICOLON":
            tok = self.peek()
            if tok.type == "IDENT" and tok.value != "cout":
                vars.append(tok.value)
            self.advance()
        semicolon = self.peek()
        if not semicolon or semicolon.type != "SEMICOLON":
            raise SyntaxError("Expected ';' after cout statement")
        self.advance()
        return CoutStmt(vars)

    def parse_expr(self):
        left = self.parse_term()
        while self.peek() and self.peek().type in ("PLUS", "MINUS"):
            op_tok = self.peek()
            self.advance()
            right = self.parse_term()
            left = BinaryExpr(left, op_tok.value, right)
        return left

    def parse_term(self):
        left = self.parse_factor()
        while self.peek() and self.peek().type in ("MUL", "DIV"):
            op_tok = self.peek()
            self.advance()
            right = self.parse_factor()
            left = BinaryExpr(left, op_tok.value, right)
        return left

    def parse_factor(self):
        tok = self.peek()
        if not tok:
            raise SyntaxError("Unexpected end of input in expression")
        if tok.type == "NUMBER":
            self.advance()
            return NumberExpr(int(tok.value))
        elif tok.type == "IDENT":
            self.advance()
            return VariableExpr(tok.value)
        else:
            raise SyntaxError(f"Unexpected token in expression: {tok}")

    def parse_statement(self):
        tok = self.peek()
        if not tok:
            return None
        if tok.type == "INT":
            return self.parse_function_or_var()
        elif tok.type == "IDENT" and tok.value == "cout":
            return self.parse_cout()
        else:
            self.advance()
            return None
