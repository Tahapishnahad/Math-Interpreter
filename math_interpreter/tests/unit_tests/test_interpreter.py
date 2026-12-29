from math_interpreter.core.interpreter import Interpreter
from math_interpreter.core.tokens import TokenType
from math_interpreter.core.ast import (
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


def int(value: int):
    return IntLiteral(value=value)


def float(value: float):
    return FloatLiteral(value=value)


def binary(left: Expression, operator: TokenType, right: Expression):
    return BinaryExpression(left=left, operator=operator, right=right)


def unary(operator: TokenType, operand: Expression):
    return UnaryExpression(operator=operator, operand=operand)