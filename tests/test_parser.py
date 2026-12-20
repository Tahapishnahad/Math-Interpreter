from core.parser import Parser
from core.tokens import Token, TokenType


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

    p.position = 2

    assert p.is_at_end()