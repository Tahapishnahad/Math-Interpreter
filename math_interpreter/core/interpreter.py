from math_interpreter.core.tokens import TokenType
from math_interpreter.core.errors import RuntimeMathError
from math_interpreter.core.ast import (
    Expression,
    Line,
    IntLiteral,
    FloatLiteral,
    BinaryExpression,
    UnaryExpression
)

class Interpreter:

    def execute_line(self, line: Line):
        return self.execute_expression(line.expression)

    def execute_expression(self, expr: Expression):
        if (
            isinstance(expr, IntLiteral)
            or isinstance(expr, FloatLiteral)
        ):

            return expr.value

        elif isinstance(expr, BinaryExpression):
            left = self.execute_expression(expr=expr.left)
            right = self.execute_expression(expr=expr.right)

            match expr.operator:
                case TokenType.PLUS:
                    return left + right

                case TokenType.MINUS:
                    return left - right

                case TokenType.STAR:
                    return left * right

                case TokenType.SLASH:
                    if right == 0:
                        raise RuntimeMathError.division_by_zero(
                            column=expr.column.column
                        )

                    return left / right

                case TokenType.PERCENT:
                    if right == 0:
                        raise RuntimeMathError.division_by_zero(
                            column=expr.column.column
                        )

                    return left % right

        elif isinstance(expr, UnaryExpression):
            operand = self.execute_expression(expr=expr.operand)

            if expr.operator == TokenType.MINUS:
                return -operand
