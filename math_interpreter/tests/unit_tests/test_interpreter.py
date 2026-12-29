import pytest

from math_interpreter.core.interpreter import Interpreter
from math_interpreter.core.tokens import TokenType
from math_interpreter.core.ast import (
    ColumnLocation,
    Line, 
    Expression,
    IntLiteral,
    FloatLiteral,
    BinaryExpression,
    UnaryExpression
)

# helper
def line(expression: Expression):
    return Line(
        expression=expression
    )


def column(column: int = 1):
    return ColumnLocation(column=column)


def int(value: int):
    return IntLiteral(value=value, column=column())


def float(value: float):
    return FloatLiteral(value=value, column=column())


def binary(left: Expression, operator: TokenType, right: Expression):
    return BinaryExpression(
        left=left, operator=operator, right=right, column=column()
    )


def unary(operator: TokenType, operand: Expression):
    return UnaryExpression(operator=operator, operand=operand, column=column())


@pytest.fixture
def interpreter():
    return Interpreter()

# tests

def test_execute_expression_int(interpreter):
    expr = int(2)

    assert interpreter.execute_expression(expr=expr) == 2


def test_execute_expression_float(interpreter):
    expr = float(2.13)

    assert interpreter.execute_expression(expr=expr) == 2.13


def test_execute_expression_binary(interpreter):
    expr = binary(
        left=int(2),
        operator=TokenType.PLUS,
        right=int(4)
    )

    assert interpreter.execute_expression(expr=expr) == 6


def test_execute_expression_nested_binary(interpreter):
    expr = binary(
        left=binary(
            left=int(2),
            operator=TokenType.PLUS,
            right=int(3)
        ),
        operator=TokenType.STAR,
        right=int(4)
    )

    assert interpreter.execute_expression(expr=expr) == 20


def test_execute_expression_unary(interpreter):
    expr = unary(
        operator=TokenType.MINUS,
        operand=int(6)
    )

    assert interpreter.execute_expression(expr=expr) == -6


def test_execute_expression_nested_unary(interpreter):
    expr = unary(
        operator=TokenType.MINUS,
        operand=unary(
            operator=TokenType.MINUS,
            operand=int(4)
        )
    )

    assert interpreter.execute_expression(expr=expr) == 4


def test_execute_line(interpreter):
    line_ast = line(
        expression=binary(
            left=int(2),
            operator=TokenType.PLUS,
            right=int(4)
        )
    )

    assert interpreter.execute_line(line=line_ast) == 6