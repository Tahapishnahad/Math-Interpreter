from ...core.lexer import Lexer
from ...core.parser import Parser
from ...core.ast import (
    Line
)


# Helpers
def make_ast(source: str) -> Line:
    lexer = Lexer(source=source)
    parser = Parser(tokens=lexer.scan())

    return parser.parse()

