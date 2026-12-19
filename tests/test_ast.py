from core.ast import (
    ColumnLocation,
    Line,
    NumberLiteral,
    BinaryExpression,
    UnaryExpression,
)


def test_column_location():
    loc = ColumnLocation(column=3)

    assert isinstance(loc, ColumnLocation)
    assert isinstance(loc.column, int)

    assert  loc.column == 3
