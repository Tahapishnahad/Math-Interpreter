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

