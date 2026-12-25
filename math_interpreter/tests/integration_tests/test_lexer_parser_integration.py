from math_interpreter.core.lexer import Lexer
from math_interpreter.core.parser import Parser
from math_interpreter.core.tokens import TokenType
from math_interpreter.core.ast import (
    Line,
    IntLiteral,
    FloatLiteral,
    ColumnLocation,
    UnaryExpression,
    BinaryExpression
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


def test_parsing_unary_with_int_operand():
    source = "-34"
    expression = make_ast(source).expression

    assert isinstance(expression, UnaryExpression)
    assert isinstance(expression.operand, IntLiteral)
    assert isinstance(expression.operand.value, int)
    assert isinstance(expression.operator, TokenType)

    assert expression.column == ColumnLocation(1)
    assert expression.operand.column == ColumnLocation(2)

    assert expression.operator == TokenType.MINUS
    assert expression.operand.value == 34


def test_parsing_unary_with_float_operand():
    source = "-3.2"
    expression = make_ast(source).expression

    assert isinstance(expression, UnaryExpression)
    assert isinstance(expression.operand, FloatLiteral)
    assert isinstance(expression.operand.value, float)
    assert isinstance(expression.operator, TokenType)

    assert expression.column == ColumnLocation(1)
    assert expression.operand.column == ColumnLocation(2)

    assert expression.operator == TokenType.MINUS
    assert expression.operand.value == 3.2

def test_parsing_nested_unary():
    source = "--5"
    expression = make_ast(source).expression

    assert isinstance(expression, UnaryExpression)
    assert isinstance(expression.operand, UnaryExpression)
    assert isinstance(expression.operator, TokenType)
    assert isinstance(expression.operand.operand, IntLiteral)
    assert isinstance(expression.operand.operator, TokenType)

    assert expression.column == ColumnLocation(1)
    assert expression.operand.column == ColumnLocation(2)
    assert expression.operand.operand.column == ColumnLocation(3)

    assert expression.operator == TokenType.MINUS
    assert expression.operand.operator == TokenType.MINUS
    assert expression.operand.operand.value == 5


def test_parsing_binary_with_int_values():
    source = "2 + 3"
    expression = make_ast(source).expression

    assert isinstance(expression, BinaryExpression)
    assert isinstance(expression.left, IntLiteral)
    assert isinstance(expression.left.value, int)
    assert isinstance(expression.right, IntLiteral)
    assert isinstance(expression.right.value, int)
    assert isinstance(expression.operator, TokenType)

    assert expression.column == ColumnLocation(1)
    assert expression.left.column == ColumnLocation(1)
    assert expression.right.column == ColumnLocation(5)

    assert expression.left.value == 2
    assert expression.operator == TokenType.PLUS
    assert expression.right.value == 3


def test_parsing_binary_with_float_values():
    source = "2.2 + 3.1"
    expression = make_ast(source).expression

    assert isinstance(expression, BinaryExpression)
    assert isinstance(expression.left, FloatLiteral)
    assert isinstance(expression.left.value, float)
    assert isinstance(expression.right, FloatLiteral)
    assert isinstance(expression.right.value, float)
    assert isinstance(expression.operator, TokenType)

    assert expression.column == ColumnLocation(1)
    assert expression.left.column == ColumnLocation(1)
    assert expression.right.column == ColumnLocation(7)

    assert expression.operator == TokenType.PLUS
    assert expression.left.value == 2.2
    assert expression.right.value == 3.1


def test_parsing_nested_binary():
    source = "6 + 3 - 5"
    expression = make_ast(source).expression

    assert isinstance(expression, BinaryExpression)
    assert isinstance(expression.left, BinaryExpression)
    assert isinstance(expression.left.left, IntLiteral)
    assert isinstance(expression.left.left.value, int)
    assert isinstance(expression.left.right, IntLiteral)
    assert isinstance(expression.left.right.value, int)
    assert isinstance(expression.left.operator, TokenType)
    assert isinstance(expression.operator, TokenType)
    assert isinstance(expression.right, IntLiteral)
    assert isinstance(expression.right.value,  int)

    assert expression.column == ColumnLocation(1)
    assert expression.left.left.column == ColumnLocation(1)
    assert expression.left.right.column == ColumnLocation(5)
    assert expression.right.column == ColumnLocation(9)

    assert expression.left.left.value == 6
    assert expression.left.operator == TokenType.PLUS
    assert expression.left.right.value == 3
    assert expression.operator == TokenType.MINUS
    assert expression.right.value == 5