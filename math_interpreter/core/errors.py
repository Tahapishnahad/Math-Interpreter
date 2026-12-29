class MainMathError(Exception):
    """
    Main class for raising errors.

    Parent Class:
        Exception
    """

    def __init__(self, message, column):
        self.message = message
        self.column = column
        super().__init__(message)

    def __str__(self):
        return f"{type(self).__name__} at column {self.column}: {self.message}"


class LexicalMathError(MainMathError):
    """
    Class for raising errors who will be raised in the lexer.
    For Instance:
        '@' -> raises invalid token

    Parent Class:
        MainMathError
    """

    def __init__(self, message, column):
        super().__init__(message, column)

    @classmethod
    def invalid_token(cls, token_value, column):
        return cls(
            message=f"{token_value!r} is an invalid token.",
            column=column
        )

    @classmethod
    def double_dots_used_in_float_token(
        cls,
        column
    ):
        return cls(
            message="can not use two '.' in a float token.",
            column=column
        )


class SyntaxMathError(MainMathError):
    """
    Class for raising errors who will be raised in the parser.
    For Instance:
        '2 2' -> raises more than one expression.

    Parent Class:
        MainMathError
    """

    def __init__(self, message, column):
        super().__init__(message, column)

    @classmethod
    def more_than_one_expression(cls, column):
        return cls(f"can not define more than one expression, got more.", column)

    @classmethod
    def invalid_literal(cls, column, literal):
        return cls(f"invalid literal: {literal!r}", column)


class RuntimeMathError(MainMathError):
    """
    Class for raising errors who will be raised in runtime.
    For Instance:
        '2 / 0' -> raises devision by zero.

    Parent Class:
        MainMathError
    """

    def __init__(self, message, column):
        super().__init__(message, column)

    @classmethod
    def division_by_zero(cls, column):
        return cls("Division by zero.", column)