from math_interpreter.core.ast import (
    Expression,
    Line,
    IntLiteral,
    FloatLiteral
)

class Interpreter:
    def __init__(self, line: Line):
        """
        Init function for runtime interpreter.

        line: The line AST.
        """

        self.line = line

    def execute_line(self):
        return self.execute_expression(self.line.expression)

    def execute_expression(self, expr: Expression):
        if (
            isinstance(expr, IntLiteral)
            or isinstance(expr, FloatLiteral)
        ):

            return expr.value
