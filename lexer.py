# lexer.py
import re
from collections import namedtuple

Token = namedtuple("Token", ["type", "value"])

class Lexer:
    def __init__(self, code):
        self.code = code

    token_specification = [
        ('INCLUDE',  r'#include\b'),
        ('USING',    r'using\b'),
        ('NAMESPACE',r'namespace\b'),
        ('STD',      r'std\b'),
        ('INT',      r'int\b'),
        ('RETURN',   r'return\b'),
        ('IDENT',    r'[A-Za-z_]\w*'),
        ('NUMBER',   r'\d+'),
        ('ASSIGN',   r'='),
        ('PLUS',     r'\+'),
        ('MINUS',    r'-'),
        ('MUL',      r'\*'),
        ('DIV',      r'/'),
        ('SHIFT',    r'<<'),
        ('LPAREN',   r'\('),
        ('RPAREN',   r'\)'),
        ('LBRACE',   r'\{'),
        ('RBRACE',   r'\}'),
        ('SEMICOLON',r';'),
        ('LT',       r'<'),
        ('GT',       r'>'),
        ('SKIP',     r'[ \t]+'),
        ('NEWLINE',  r'\n'),
    ]

    def tokenize(self):
        tok_regex = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in self.token_specification)
        get_token = re.compile(tok_regex).match
        pos = 0
        tokens = []
        while pos < len(self.code):
            mo = get_token(self.code, pos)
            if not mo:
                raise SyntaxError(f"Unexpected character: {self.code[pos]} at position {pos}")
            kind = mo.lastgroup
            value = mo.group(kind)
            if kind not in ('SKIP', 'NEWLINE'):
                tokens.append(Token(kind, value))
            pos = mo.end()
        return tokens
