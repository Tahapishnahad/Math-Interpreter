from core.tokens import Token, TokenType

class Lexer:
    def __init__(self, source: str):
        """
        Initialize Lexer class instance variables.

        Arguments:
            source: The math source line who we want to tokenize it.
            tokens: Tokens who must get generated.
            column: The column of line. For example: "Hello" -> column of 'H' -> 1
            position: The actual value of line iteration.
        """

        self.source = source
        self.tokens: list[Token] = []
        self.position = 0
        self.column = 1

    def scan(self):
        while not self.is_at_end():
            if self.is_digit():
                self.tokens.append(
                    self.scan_number()
                )

            else:
                self.advance()

    def scan_number(self):
        column = self.column
        number = self.read_number()

        if "." in number:
            return Token(
                value=number,
                type=TokenType.FLOAT,
                column=column
            )

        return Token(
            value=number,
            type=TokenType.INT,
            column=column
        )


    def read_number(self):
        """
        Reades an int or a float and returns it.

        Note: No lexing! just reading a number.
        """

        is_dot_used = False
        result = ""

        while self.is_digit() or self.peek() == ".":
            if self.is_digit():
                result += self.read_int()

            elif self.peek() == ".":

                if is_dot_used:
                    raise ValueError("Can't use a dot in number twice.") # Will be changed with special errors.

                result += "."
                self.advance()
                is_dot_used = True

        return result

    def read_int(self):
        """
        Reads an integer and returns it as a str
        """

        result = ""

        while self.is_digit():
            result += self.advance()

        return result

    def advance(self):
        """
        Advances column and returns token.
        """

        if self.is_at_end():
            return None

        token = self.peek()
        self.position += 1
        self.column += 1

        return token

    def peek(self):
        """
        Returns current character.                                                                                                                                                                                  
        """

        return self.source[self.position] if not self.is_at_end() else None

    def is_at_end(self):
        """
        Returns True when 'position' is at the end of source.
        """
        
        return self.position == len(self.source)

    def skip_whitespace(self):
        """
        Skips white spaces
        """

        while not self.is_at_end() and self.peek() in (" ", "\t"):
            self.advance()

    def is_digit(self):
        """
        Checks is current character a digit.
        """

        return self.peek() in "0987654321" if not self.is_at_end() else None