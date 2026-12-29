from math_interpreter.core.interpreter import Interpreter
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