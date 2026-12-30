from math_interpreter.core.lexer import Lexer
from math_interpreter.core.parser import Parser
from math_interpreter.core.interpreter import Interpreter
from math_interpreter.core.errors import MainMathError

def main():
    while True:
        user_expr = input(">>> ")

        try:
            print(executing_expression(user_expr))
        except MainMathError as e:
            print(str(e))
            break

def executing_expression(source: str):
    lexer = Lexer(source=source)
    parser = Parser(tokens=lexer.scan())
    interpreter = Interpreter()

    return interpreter.execute_line(parser.parse())

main()