from core.tokens import Token, TokenType

class Lexer:
    def __init__(self, source: str):
        """
        Initialize Lexer class instance variables.

        Arguments:
            source: The math source line who we want to tokenize it.
            position: The position of line. For example: "Hello" -> position of 'H' -> 1
        """

        self.source = source
        self.position = 0

    def peek(self):
        """
        Returns current character.
        """

        return self.source[self.position]

    def is_at_end(self):
        """
        Returns True when 'position' is at the end of source.
        """
        
        return self.position == len(self.source) - 1