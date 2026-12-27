from math_interpreter.core.tokens import Token, TokenType
from math_interpreter.core.errors import LexicalMathError

OPERATORS = {
    "+",
    "-",
    "*",
    "/",
    "%"
}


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
        self.column = 1

    def scan(self):
        """Scans all tokens in the line and returns them."""

        while not self.is_at_end():
            self.skip_whitespace()

            if self.is_at_end():
                break

            if self.is_digit():
                self.add_token(
                    self.scan_number()
                )

            elif self.is_operator():
                self.add_token(
                    self.scan_operator()
                )

            else:
                raise LexicalMathError.invalid_token(
                    token_value=self.peek(),
                    column=self.column
                )

        self.tokens.append(
            Token(
                value="",
                type=TokenType.EOL,
                column=self.column
            )
        )

        return self.tokens

    def scan_operator(self):
        """Scans operators and returns them."""

        match self.peek():
            case "+":
                return self.use_token(
                    Token(
                        value="+",
                        type=TokenType.PLUS,
                        column=self.column
                    )
                )

            case "-":
                return self.use_token(
                    Token(
                        value="-",
                        type=TokenType.MINUS,
                        column=self.column
                    )
                )

            case "*":
                return self.use_token(
                    Token(
                        value="*",
                        type=TokenType.STAR,
                        column=self.column
                    )
                )

            case "/":
                return self.use_token(
                    Token(
                        value="/",
                        type=TokenType.SLASH,
                        column=self.column
                    )
                )

            case "%":
                return self.use_token(
                    Token(
                        value="%",
                        type=TokenType.PERCENT,
                        column=self.column
                    )
                )


    def scan_number(self):
        """Scans a number(int or float) and returns its token."""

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
                    raise LexicalMathError.double_dots_used_in_float_token(
                        column=self.column
                    )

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
        self.column += 1

        return token

    def peek(self):
        """
        Returns current character.                                                                                                                                                                                  
        """

        return self.source[self.column - 1] if not self.is_at_end() else None

    def is_at_end(self):
        """
        Returns True when 'column' is at the end of source.
        """
    
        return self.column == len(self.source) + 1

    def skip_whitespace(self):
        """
        Skips white spaces
        """

        while not self.is_at_end() and self.peek() in (" ", "\t"):
            self.advance()

    def is_digit(self):
        """
        Checks if current character a digit.
        """

        return self.peek() in "0987654321" if not self.is_at_end() else None

    def is_operator(self):
        """
        Checks if current character in operators.
        """

        return self.peek() in OPERATORS

    def add_token(self, token: Token):
        """Addes a token to the 'self.tokens'."""

        self.tokens.append(
            token
        )

    # Maybe deleted use_token
    def use_token(self, token: Token):
        """Uses a token by skipping and returning it."""

        self.advance()

        return token