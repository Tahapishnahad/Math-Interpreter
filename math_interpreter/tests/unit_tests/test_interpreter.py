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
    Line(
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

# tests

def test_execute_expression_int():
    expr = int(2)
    interpreter = Interpreter()

    assert interpreter.execute_expression(expr=expr) == 2


def test_execute_expression_float():
    expr = float(2.13)
    interpreter = Interpreter()

    assert interpreter.execute_expression(expr=expr) == 2.13