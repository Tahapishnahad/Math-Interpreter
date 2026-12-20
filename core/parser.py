from core.tokens import Token, TokenType

class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.position = 0 


    @property
    def current(self):
        return None if self.is_at_end() else self.tokens[self.position]


    def is_at_end(self):
        return self.position == len(self.tokens) - 1