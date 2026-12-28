import pytest

from math_interpreter.core.parser import Parser
from math_interpreter.core.errors import SyntaxMathError
from math_interpreter.core.tokens import Token, TokenType
from math_interpreter.core.ast import (
    IntLiteral,
    FloatLiteral,
    ColumnLocation,
    UnaryExpression,
    BinaryExpression,
    Line
)


def test_parser_init():
    tokens = [
        Token(
            value="2",
            type=TokenType.INT,
            column=1
        ),

        Token(
            value="+",
            type=TokenType.PLUS,
            column=2
        ),

        Token(
            value="3",
            type=TokenType.INT,
            column=3
        )
    ]

    p = Parser(
        tokens=tokens
    )

    assert p.tokens == tokens
    assert p.position == 0


def test_parser_current():
    tokens = [
        Token(
            value="2",
            type=TokenType.INT,
            column=1
        ),

        Token(
            value="+",
            type=TokenType.PLUS,
            column=2
        ),

        Token(
            value="3",
            type=TokenType.INT,
            column=3
        )
    ]

    p = Parser(
        tokens=tokens
    )

    assert p.current == tokens[0]
    p.position += 1
    assert p.current == tokens[1]


def test_parser_is_at_end():
    tokens = [
        Token(
            value="2",
            type=TokenType.INT,
            column=1
        ),

        Token(
            value="+",
            type=TokenType.PLUS,
            column=2
        ),

        Token(
            value="3",
            type=TokenType.INT,
            column=3
        )
    ]

    p = Parser(
        tokens=tokens
    )

    assert not p.is_at_end()

    p.position = 3

    assert p.is_at_end()


def test_parser_advance():
    tokens = [
        Token(
            value="2",
            type=TokenType.INT,
            column=1
        ),

        Token(
            value="+",
            type=TokenType.PLUS,
            column=2
        ),

        Token(
            value="3",
            type=TokenType.INT,
            column=3
        )
    ]

    p = Parser(
        tokens=tokens
    )

    assert p.position == 0
    assert p.advance() == tokens[0]
    assert p.position == 1
    assert p.advance() == tokens[1]
    assert p.position == 2
    assert p.advance() == tokens[2]
    assert p.position == 3
    assert p.advance() is None


def test_int_parsing():
    tokens = [
        Token(
            value="3",
            type=TokenType.INT,
            column=3
        )
    ]

    parser = Parser(
        tokens=tokens
    )

    ast = parser.parse_literal()

    assert isinstance(ast, IntLiteral)
    assert isinstance(ast.value, int)
    assert isinstance(ast.column, ColumnLocation)
    assert isinstance(ast.column.column, int)

    assert ast.value == 3
    assert ast.column == ColumnLocation(3)


def test_float_parsing():
    tokens = [
        Token(
            value="3.14",
            type=TokenType.FLOAT,
            column=5
        )
    ]

    parser = Parser(
        tokens=tokens
    )

    ast = parser.parse_literal()
    
    assert isinstance(ast, FloatLiteral)
    assert isinstance(ast.value, float)
    assert isinstance(ast.column, ColumnLocation)
    assert isinstance(ast.column.column, int)

    assert ast.value == 3.14
    assert ast.column == ColumnLocation(5)


def test_parse_expr_parsing_int_literal():
    tokens = [
        Token(
            value="3",
            type=TokenType.INT,
            column=3
        )
    ]

    parser = Parser(
        tokens=tokens
    )

    result = parser.parse_expr()

    assert result == IntLiteral(
        column=ColumnLocation(3),
        value=3
    )


def test_parse_expr_parsing_float_literal():
    tokens = [
        Token(
            value="3.14",
            type=TokenType.FLOAT,
            column=7
        )
    ]

    parser = Parser(
        tokens=tokens
    )

    assert parser.parse_expr() == FloatLiteral(
        column=ColumnLocation(7),
        value=3.14
    )


def test_parse_expr_parsing_multiple_literals():
    tokens = [
        Token(
            value="3.14",
            type=TokenType.FLOAT,
            column=7
        ),

        Token(
            value="2",
            type=TokenType.INT,
            column=2
        )
    ]

    parser = Parser(
        tokens=tokens
    )


    assert parser.parse_expr() == FloatLiteral(
        column=ColumnLocation(7),
        value=3.14
    )

    assert parser.parse_expr() == IntLiteral(
        column=ColumnLocation(2),
        value=2
    )


def test_parse_unary():
    tokens = [
        Token(
            value="-",
            type=TokenType.MINUS,
            column=4
        ),

        Token(
            value="12",
            type=TokenType.INT,
            column=5
        )
    ]

    parser = Parser(
        tokens=tokens
    )

    assert parser.parse_expr() == UnaryExpression(
        column=ColumnLocation(4),
        operator=TokenType.MINUS,
        operand=IntLiteral(
            column=ColumnLocation(5),
            value=12
        )
    )


def test_parse_nested_unary():
    tokens = [
        Token(
            value="-",
            type=TokenType.MINUS,
            column=4
        ),

        Token(
            value="-",
            type=TokenType.MINUS,
            column=5
        ),

        Token(
            value="12",
            type=TokenType.INT,
            column=6
        )
    ]

    parser = Parser(
        tokens=tokens
    )

    assert parser.parse_expr() == UnaryExpression(
        column=ColumnLocation(4),
        operator=TokenType.MINUS,
        operand=UnaryExpression(
            column=ColumnLocation(5),
            operator=TokenType.MINUS,
            operand=IntLiteral(
                column=ColumnLocation(6),
                value=12
            )
        )
    )


def test_parse_binary_expression():
    tokens = [
        Token(
            value="2",
            type=TokenType.INT,
            column=1
        ),

        Token(
            value="+",
            type=TokenType.PLUS,
            column=3
        ),

        Token(
            value="3",
            type=TokenType.INT,
            column=5
        )
    ]

    parser = Parser(
        tokens=tokens
    )

    assert parser.parse_expr() == BinaryExpression(
        column=ColumnLocation(1),
        left=IntLiteral(column=ColumnLocation(1), value=2),
        operator=TokenType.PLUS,
        right=IntLiteral(column=ColumnLocation(5), value=3)
    )


def test_nested_binary_expression():
    tokens = [
        Token(
            value="2",
            type=TokenType.INT,
            column=1
        ),

        Token(
            value="+",
            type=TokenType.PLUS,
            column=3
        ),

        Token(
            value="3",
            type=TokenType.INT,
            column=5
        ),

        Token(
            value="*",
            type=TokenType.STAR,
            column=7
        ),

        Token(
            value="4",
            type=TokenType.INT,
            column=9
        )
    ]

    parser = Parser(
        tokens=tokens
    )

    assert parser.parse_expr() == BinaryExpression(
        column=ColumnLocation(1),
        left=IntLiteral(column=ColumnLocation(1), value=2),
        operator=TokenType.PLUS,
        right=BinaryExpression(
            column=ColumnLocation(5),
            left=IntLiteral(column=ColumnLocation(5), value=3),
            operator=TokenType.STAR,
            right=IntLiteral(column=ColumnLocation(9), value=4)
        )
    )


def test_parse():
    tokens = [
        Token(
            value="2",
            type=TokenType.INT,
            column=1
        ),

        Token(
            value="+",
            type=TokenType.PLUS,
            column=3
        ),

        Token(
            value="3",
            type=TokenType.INT,
            column=5
        )
    ]

    parser = Parser(
        tokens=tokens
    )

    result = parser.parse()

    assert isinstance(result, Line)
    assert isinstance(result.expression, BinaryExpression)

    assert result.expression == BinaryExpression(
        column=ColumnLocation(1),
        left=IntLiteral(column=ColumnLocation(1), value=2),
        operator=TokenType.PLUS,
        right=IntLiteral(column=ColumnLocation(5), value=3)
    )

@pytest.mark.parametrize(
        ("tokens", "err_msg"),
        [
            (
                [
                    Token(
                        value="we",
                        type=TokenType.STAR,
                        column=4
                    )
                ],
                "SyntaxMathError at column 4: invalid literal: 'we'"
            ),

            (
                [
                    Token(
                        value="2",
                        type=TokenType.INT,
                        column=4
                    ),

                    Token(
                        value="4",
                        type=TokenType.INT,
                        column=6
                    )
                ],
                "SyntaxMathError at column 6: can not define more than one expression, got more."
            )
        ]
)
def test_raising_errors(tokens, err_msg):
    with pytest.raises(SyntaxMathError) as exc:
        Parser(tokens=tokens).parse()

    assert str(exc.value) == err_msg