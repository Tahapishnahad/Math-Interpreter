from math_interpreter.core.interpreter import Interpreter
from math_interpreter.core.ast import Line, Expression

# helper
def line(expression: Expression):
    Line(
        expression=expression
    )


