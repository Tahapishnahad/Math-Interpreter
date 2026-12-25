from math_interpreter.core.lexer import Lexer
from math_interpreter.core.parser import Parser
from math_interpreter.core.ast import (
    Line,
    IntLiteral,
    FloatLiteral,
    ColumnLocation
)


# Helpers
def make_ast(source: str) -> Line:
    lexer = Lexer(source=source)
    parser = Parser(tokens=lexer.scan())

    return parser.parse()


# Integration Tests
def test_parsing_int():
    source = "25"
    expression = make_ast(source).expression

    assert isinstance(expression, IntLiteral)
    assert isinstance(expression.value, int)
    assert expression.column == ColumnLocation(1)
    assert expression.value == 25


def test_parsing_float():
    source = "2.14"
    expression = make_ast(source).expression

    assert isinstance(expression, FloatLiteral)
    assert isinstance(expression.value, float)
    assert expression.column == ColumnLocation(1)
    assert expression.value == 2.14