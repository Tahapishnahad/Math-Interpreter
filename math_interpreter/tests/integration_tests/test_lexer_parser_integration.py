from math_interpreter.core.lexer import Lexer
from math_interpreter.core.parser import Parser
from math_interpreter.core.ast import (
    Line
)


# Helpers
def make_ast(source: str) -> Line:
    lexer = Lexer(source=source)
    parser = Parser(tokens=lexer.scan())

    return parser.parse()

print(
    make_ast(
        "2 + 2"
    )
)