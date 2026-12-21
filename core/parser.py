from core.tokens import Token, TokenType
from core.ast import (
    IntLiteral,
    FloatLiteral,
    ColumnLocation
)

class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.position = 0 


    def parse_literal(self):
        match self.current.type:
            case TokenType.INT:
                return self.parse_int()

            case TokenType.FLOAT:
                return self.parse_float()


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