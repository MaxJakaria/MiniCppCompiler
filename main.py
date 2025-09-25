from lexer import Lexer
from parser import Parser, print_ast
from semantic import SemanticAnalyzer
from ir import IRGenerator
from optimizer import Optimizer
from codezen import CodeGenerator

def main():
    with open("input.cpp") as f:
        code = f.read()

    print("=== Step 1: Lexical Analysis ===")
    lexer = Lexer(code)
    tokens = lexer.tokenize()
    for token in tokens:
        print(token)

    print("\n=== Step 2: Parsing (AST) ===")
    parser = Parser(Lexer(code))
    program = parser.parse_program()
    for stmt in program:
        print_ast(stmt)

    print("\n=== Step 3: Semantic Analysis ===")
    sem = SemanticAnalyzer()
    sem.exec_program(program)

    print("\n=== Step 4: IR Generation ===")
    irgen = IRGenerator()
    ir_list = irgen.gen_program(program)
    for instr in ir_list:
        print(instr)
    
    print("\n=== Step 5: Optimization ===")
    opt = Optimizer(ir_list)
    ir_list = opt.run_all()
    for instr in ir_list:
        print(instr)
    
    print("\n=== Step 6: Code Generation ===")
    codegen = CodeGenerator(ir_list)
    asm = codegen.generate()
    print(asm)

if __name__ == "__main__":
    main()
