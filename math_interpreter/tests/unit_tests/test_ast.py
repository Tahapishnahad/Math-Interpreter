from math_interpreter.core.ast import (
    ColumnLocation,
    Line,
    Expression,
    IntLiteral,
    FloatLiteral,
    BinaryExpression,
    UnaryExpression,
)
from math_interpreter.core.tokens import TokenType


def test_column_location():
    loc = ColumnLocation(column=3)

    assert isinstance(loc, ColumnLocation)
    assert isinstance(loc.column, int)

    assert  loc.column == 3


def test_line():
    line = Line(
        expression=IntLiteral(column=ColumnLocation(3), value=20)
    )

    assert isinstance(line, Line)
    assert isinstance(line.expression, IntLiteral)
    assert isinstance(line.expression.column, ColumnLocation)
    assert isinstance(line.expression.column.column, int)

    assert line.expression.column.column == 3
    assert line.expression.value == 20


def test_number_literal():
    number = IntLiteral(
        column=ColumnLocation(2),
        value=30
    )

    assert isinstance(number, IntLiteral)
    assert isinstance(number.column, ColumnLocation)
    assert isinstance(number.column.column, int)
    assert isinstance(number.value, int)

    assert number.value == 30
    assert number.column.column == 2


def test_binary_expression():
    expr = BinaryExpression(
        column=ColumnLocation(column=3),
        left=IntLiteral(column=ColumnLocation(column=3), value=10),
        operator=TokenType.PLUS,
        right=IntLiteral(column=ColumnLocation(column=7), value=30)
    )

    assert isinstance(expr, BinaryExpression)
    assert isinstance(expr.left, IntLiteral)
    assert isinstance(expr.operator, TokenType)
    assert isinstance(expr.right, IntLiteral)

    assert expr.column == ColumnLocation(3)
    assert expr.left.column == ColumnLocation(3)
    assert expr.right.column == ColumnLocation(7)

    assert expr.operator == TokenType.PLUS

    assert expr.left.value == 10
    assert expr.right.value == 30


def test_unary_expression():
    expr = UnaryExpression(
        column=ColumnLocation(4),
        operator=TokenType.MINUS,
        operand=IntLiteral(column=ColumnLocation(5), value=55)
    )

    assert isinstance(expr, UnaryExpression)
    assert isinstance(expr.operator, TokenType)
    assert isinstance(expr.operand, IntLiteral)
    assert isinstance(expr.operand.value, int)

    assert expr.column == ColumnLocation(4)
    assert expr.operand.column == ColumnLocation(5)

    assert expr.operand.value == 55
    assert expr.operator == TokenType.MINUS


def test_float_literal():
    expr = FloatLiteral(
        column=ColumnLocation(column=2),
        value=2.33
    )

    assert isinstance(expr, FloatLiteral)
    assert isinstance(expr.value, float)
    assert isinstance(expr.column.column, int)

    assert expr.value == 2.33
    assert expr.column == ColumnLocation(column=2)