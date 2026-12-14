from core.tokens import Token, TokenType

class Lexer:
    def __init__(self, source: str):
        """
        Initialize Lexer class instance variables.

        Arguments:
            source: The math source line who we want to tokenize it.
            tokens: Tokens who must get generated.
            column: The column of line. For example: "Hello" -> column of 'H' -> 1
        """

        self.source = source
        self.tokens: list[Token] = []
        self.column = 0

    def advance(self):
        """
        Advances column and returns token.
        """

        if self.is_at_end():
            return None

        token = self.peek()
        self.column += 1

        return token

    def peek(self):
        """
        Returns current character.                                                                                                                                                                                  
        """

        return self.source[self.column] if not self.is_at_end() else None

    def is_at_end(self):
        """
        Returns True when 'column' is at the end of source.
        """
        
        return self.column == len(self.source)