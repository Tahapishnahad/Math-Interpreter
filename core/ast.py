from dataclasses import dataclass

@dataclass
class ColumnLocation:
    """
    Locates the AST's  column location for errors.

    Attributes:
        column: The column of the AST
    """

    column: int


class Expression:
    """
    Base class for expressions.

    Attributes:
        column: The column location of the expression.
    """

    column: ColumnLocation


class Line:
    """
    The line who we need to execute.

    Attributes:
        expression: The expresison on the line.
    """

    expression: Expression


class NumberLiteral:
    """
    A Number.

    Attributes:
        number: The number
    """

    number: int
