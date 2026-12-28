from math_interpreter.core.tokens import Token, TokenType
from math_interpreter.core.errors import SyntaxMathError
from math_interpreter.core.ast import (
    Line,
    IntLiteral,
    FloatLiteral,
    ColumnLocation,
    UnaryExpression,
    BinaryExpression
)

LITERALS = {
    TokenType.INT,
    TokenType.FLOAT
}

UNARY_OPERATORS = {
    TokenType.MINUS
}

PRECEDENCE = {
    TokenType.PLUS: 1,
    TokenType.MINUS: 1,
    TokenType.STAR: 2,
    TokenType.SLASH: 2,
    TokenType.PERCENT: 2
}


class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.position = 0

    def parse(self):
        expression = []

        while (not self.is_at_end()) and self.current.type != TokenType.EOL:
            expression.append(self.parse_expr())

        if len(expression) != 1:
            raise SyntaxMathError.more_than_one_expression(
                column=expression[-1].column.column
            )

        return Line(
            expression=expression[0]
        )

    def parse_expr(self):
        return self.parse_binary_expression(min_precedence=1)

    def parse_binary_expression(self, min_precedence: int):
        left = self.parse_unary()

        while not self.is_at_end():
            current_token = self.current

            if current_token.type not in PRECEDENCE:
                break

            precedence = PRECEDENCE[current_token.type]

            if precedence < min_precedence:
                break

            operator_token = self.advance()
            right = self.parse_binary_expression(precedence + 1)

            left = BinaryExpression(
                left=left,
                operator=operator_token.type,
                right=right,
                column=left.column
            )

        return left

    def parse_literal(self):
        match self.current.type:
            case TokenType.INT:
                token = self.parse_int()
                self.advance()
                return token

            case TokenType.FLOAT:
                token = self.parse_float()
                self.advance()
                return token

            case _:
                raise SyntaxMathError.invalid_literal(
                    column=self.current.column,
                    literal=self.current.value
                )

    def parse_int(self):
        return IntLiteral(
            column=ColumnLocation(self.current.column),
            value=int(self.current.value)
        )

    def parse_float(self):
        return FloatLiteral(
            column=ColumnLocation(self.current.column),
            value=float(self.current.value)
        )

    def parse_unary(self):
        current_token = self.current
        column = ColumnLocation(current_token.column)

        if current_token.type in UNARY_OPERATORS:
            self.advance()
            operand = self.parse_unary()

            return UnaryExpression(
                operand=operand, operator=current_token.type, column=column
            )

        return self.parse_literal()

    @property
    def current(self):
        return None if self.is_at_end() else self.tokens[self.position]

    def is_at_end(self):
        return self.position >= len(self.tokens)

    def advance(self):
        if self.is_at_end():
            return None

        token = self.current

        self.position += 1
        return token