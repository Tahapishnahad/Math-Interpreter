from dataclasses import dataclass
from math_interpreter.core.tokens import TokenType

@dataclass
class ColumnLocation:
    """
    Locates the AST's  column location for errors.

    Attributes:
        column: The column of the AST
    """

    column: int


@dataclass
class Expression:
    """
    Base class for expressions.

    Attributes:
        column: The column location of the expression.
    """

    column: ColumnLocation


@dataclass
class Line:
    """
    The line who we need to execute.

    Attributes:
        expression: The expresison on the line.
    """

    expression: Expression


@dataclass
class IntLiteral(Expression):
    """
    A Integer.

    Attributes:
        value: The integer.
    """

    value: int


@dataclass
class FloatLiteral(Expression):
    """
    A Float.

    Attributes:
        value: The float.
    """

    value: float


@dataclass
class BinaryExpression(Expression):
    """
    Defines a binary expression like 2 + 2, ...

    Attributes:
        left: An Expression for left value of the binary expression.
        operator: The operator of the binary expression.
        right: An Expression for right value of the binary expression.
    """

    left: Expression
    operator: TokenType
    right: Expression


@dataclass
class UnaryExpression(Expression):
    """
    Defines a unary expression like -3, ...

    Attributes:
        operator: The exression's operator like: "-"
        operand: The expression's operand like: "3"
    """

    operator: TokenType
    operand: Expression