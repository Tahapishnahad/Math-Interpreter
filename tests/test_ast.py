from core.ast import (
    ColumnLocation,
    Line,
    Expression,
    NumberLiteral,
    BinaryExpression,
    UnaryExpression,
)


def test_column_location():
    loc = ColumnLocation(column=3)

    assert isinstance(loc, ColumnLocation)
    assert isinstance(loc.column, int)

    assert  loc.column == 3


def test_line():
    line = Line(
        expression=NumberLiteral(column=ColumnLocation(3), value=20)
    )

    assert isinstance(line, Line)
    assert isinstance(line.expression, NumberLiteral)
    assert isinstance(line.expression.column, ColumnLocation)
    assert isinstance(line.expression.column.column, int)

    assert line.expression.column.column == 3
    assert line.expression.value == 20
