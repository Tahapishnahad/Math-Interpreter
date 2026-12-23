from core.tokens import Token, TokenType
from core.ast import (
    IntLiteral,
    FloatLiteral,
    ColumnLocation,
    UnaryExpression
)

LITERALS = {
    TokenType.INT,
    TokenType.FLOAT
}

UNARY_OPERATORS = {
    TokenType.MINUS
}

class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.position = 0

    def parse_expr(self):
        expr = []

        while not self.is_at_end():
            if self.current.type in LITERALS:
                expr.append(self.parse_literal())

            elif self.current.type in UNARY_OPERATORS:
                expr.append(self.parse_unary())

        return expr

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
        column = ColumnLocation(self.current.column)
        operator = self.advance()
        operand = self.parse_expr()[0]

        return UnaryExpression(
            column=column,
            operand=operand,
            operator=operator.type
        )

    @property
    def current(self):
        return None if self.is_at_end() else self.tokens[self.position]

    def is_at_end(self):
        return self.position == len(self.tokens)

    def advance(self):
        if self.is_at_end():
            return None

        token = self.current

        self.position += 1
        return token