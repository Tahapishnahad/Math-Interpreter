import pytest

from math_interpreter.core.lexer import Lexer
from math_interpreter.core.tokens import TokenType, Token
from math_interpreter.core.errors import LexicalMathError


def test_lexer_stores_values_truly():
    lexer = Lexer("2 + 3")

    assert lexer.source == "2 + 3"                      
    assert lexer.column == 1


def test_peek_returns_value():
    lexer = Lexer("2 + 3")

    assert lexer.source == "2 + 3" 
    assert lexer.column == 1
    assert lexer.peek() == "2"


def test_is_at_end_returns_false():
    lexer = Lexer("2 + 3")

    assert lexer.source == "2 + 3" 
    assert lexer.column == 1
    assert not lexer.is_at_end()


def test_is_at_end_returns_true():
    lexer = Lexer("2 + 3")
    lexer.column = 6

    assert lexer.source == "2 + 3" 
    assert lexer.is_at_end()


def test_advance():
    lexer = Lexer("2 + 3")

    assert lexer.column == 1
    assert lexer.advance() == "2"
    assert lexer.column == 2


def test_skip_whitespace():
    lexer = Lexer("  1")
    lexer.skip_whitespace()

    assert lexer.column == 3
    assert not lexer.is_at_end()


def test_is_digit():
    lexer = Lexer("3")

    assert lexer.is_digit()


def test_read_int():
    lexer = Lexer("234")

    assert lexer.read_int() == "234"
    assert lexer.column == 4


def test_read_number():
    lexer = Lexer("322")

    assert lexer.read_number() == "322"
    assert lexer.column == 4


def test_read_number_breaks_with_invalid_type_in_an_int():
    lexer = Lexer("322i")

    assert lexer.read_number() == "322"
    assert lexer.column == 4


def test_read_number_breaks_with_invalid_type_in_an_dot():
    lexer = Lexer("322.3")

    assert lexer.read_number() == "322.3"
    assert lexer.column == 6


def test_read_number_breaks_with_invalid_type_in_an_dot():
    lexer = Lexer("322.3")

    assert lexer.read_number() == "322.3"
    assert lexer.column == 6


def test_read_number_with_a_dot():
    lexer = Lexer("322.3")

    assert lexer.read_number() == "322.3"
    assert lexer.column == 6


def test_read_number_with_two_dots():
    lexer = Lexer("322..3")

    with pytest.raises(LexicalMathError) as exc:
        assert lexer.read_number()

    lexer = Lexer("322.3.")

    assert str(exc.value) == "LexicalMathError at column 5: can not use two '.' in a float token."

    with pytest.raises(LexicalMathError) as exc:
        assert lexer.read_number()

    assert str(exc.value) == "LexicalMathError at column 6: can not use two '.' in a float token."


def test_read_number_with_dots_and_incalid_characters():
    lexer = Lexer("234.3char")

    assert lexer.read_number() == "234.3"
    assert lexer.column == 6


def test_scan_number():
    lexer = Lexer("23")
    num = lexer.scan_number()

    assert isinstance(num, Token)
    assert isinstance(num.type, TokenType)
    assert isinstance(num.column, int)
    assert isinstance(num.value, str)

    assert num.column == 1
    assert num.value == "23"
    assert num.type == TokenType.INT


def test_scan_number_with_float_value():
    lexer = Lexer("3.14")
    num = lexer.scan_number()

    assert isinstance(num, Token)
    assert isinstance(num.type, TokenType)
    assert isinstance(num.column, int)
    assert isinstance(num.value, str)

    assert num.column == 1
    assert num.type == TokenType.FLOAT
    assert num.value == "3.14"


def test_scan_number_with_invalid_datas():
    lexer = Lexer("3hello2hello")
    num = lexer.scan_number()

    assert isinstance(num, Token)
    assert isinstance(num.type, TokenType)
    assert isinstance(num.column, int)
    assert isinstance(num.value, str)

    assert num.column == 1
    assert num.type == TokenType.INT
    assert num.value == "3"

def test_scan_with_int():
    lexer = Lexer("+234+")
    generated_tokens = lexer.scan()
    expected_token = Token(
        value="234",
        type=TokenType.INT,
        column=2
    )

    assert expected_token in generated_tokens


def test_scan_with_float():
    lexer = Lexer("-234.3-")
    generated_tokens = lexer.scan()
    expected_token = Token(
        value="234.3",
        type=TokenType.FLOAT,
        column=2
    )

    assert expected_token in generated_tokens


def test_scan_with_multiple_numbers():
    lexer = Lexer("-23-4.3-")
    generated_tokens = lexer.scan()
    expected_tokens = [
        Token(
            value="23",
            type=TokenType.INT,
            column=2
        ),

        Token(
            value="4.3",
            type=TokenType.FLOAT,
            column=4
        ),

        Token(
            value="",
            type=TokenType.EOL,
            column=5
        )
    ]

    assert any(map(lambda v: v in expected_tokens, generated_tokens))


def test_scan_skips_white_spaces():
    lexer = Lexer("   234.3   ")
    generated_tokens = lexer.scan()
    expected_token = Token(
        value="234.3",
        type=TokenType.FLOAT,
        column=4
    )

    assert expected_token in generated_tokens


@pytest.mark.parametrize(
    ("source", "op_token"),
    [
        (
            "2 + 3",
            Token(
                value="+",
                type=TokenType.PLUS,
                column=3
            )
        ),

        (
            "2 - 3",
            Token(
                value="-",
                type=TokenType.MINUS,
                column=3
            )
        ),

        (
            "2 * 3",
            Token(
                value="*",
                type=TokenType.STAR,
                column=3
            )
        ),

        (
            "2 / 3",
            Token(
                value="/",
                type=TokenType.SLASH,
                column=3
            )
        ),

        (
            "2 % 3",
            Token(
                value="%",
                type=TokenType.PERCENT,
                column=3
            )
        )
    ]
)
def test_scan_operators(source, op_token):
    lexer = Lexer(source)
    generated_tokens = lexer.scan()

    assert op_token in generated_tokens

@pytest.mark.parametrize(
    ("source", "invalid_token_value", "column"),
    [
        ("23a", "a", 3),
        ("2 + 4 * 32 - 45 # 30", "#", 17)
    ]
)
def test_scan_raises_with_invalid_token(source, invalid_token_value, column):
    lexer = Lexer(source)

    with pytest.raises(LexicalMathError) as exc:
        lexer.scan()

    assert str(exc.value) == f"LexicalMathError at column {column}: {invalid_token_value!r} is an invalid token."


# Integrated Test

@pytest.mark.parametrize(
    ("source", "expected_tokens"),
    [
        (
            "2 + 3",
            [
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
                    value="",
                    type=TokenType.EOL,
                    column=6
                )
            ]
        ),

        (
            " 2 - 3",
            [
                Token(
                    value="2",
                    type=TokenType.INT,
                    column=2
                ),

                Token(
                    value="-",
                    type=TokenType.MINUS,
                    column=4
                ),

                Token(
                    value="3",
                    type= TokenType.INT,
                    column=6
                ),

                Token(
                    value="",
                    type=TokenType.EOL,
                    column=7
                )
            ]
        ),

        (
            "2   *  3",
            [
                Token(
                    value="2",
                    type=TokenType.INT,
                    column=1
                ),

                Token(
                    value="*",
                    type=TokenType.STAR,
                    column=5
                ),

                Token(
                    value="3",
                    type= TokenType.INT,
                    column=8
                ),

                Token(
                    value="",
                    type=TokenType.EOL,
                    column=9
                )
            ]
        ),

        (
            "2  / 3  ",
            [
                Token(
                    value="2",
                    type=TokenType.INT,
                    column=1
                ),

                Token(
                    value="/",
                    type=TokenType.SLASH,
                    column=4
                ),

                Token(
                    value="3",
                    type= TokenType.INT,
                    column=6
                ),

                Token(
                    value="",
                    type=TokenType.EOL,
                    column=9
                )
            ]
        ),

        (
            "2   % 3",
            [
                Token(
                    value="2",
                    type=TokenType.INT,
                    column=1
                ),

                Token(
                    value="%",
                    type=TokenType.PERCENT,
                    column=5
                ),

                Token(
                    value="3",
                    type= TokenType.INT,
                    column=7
                ),

                Token(
                    value="",
                    type=TokenType.EOL,
                    column=8
                )
            ]
        ),

        (
            "25.6 % 4 - 13",
            [
                Token(
                    value="25.6",
                    type=TokenType.FLOAT,
                    column=1
                ),

                Token(
                    value="%",
                    type=TokenType.PERCENT,
                    column=6
                ),

                Token(
                    value="4",
                    type= TokenType.INT,
                    column=8
                ),

                Token(
                    value="-",
                    type= TokenType.MINUS,
                    column=10
                ),

                Token(
                    value="13",
                    type= TokenType.INT,
                    column=12
                ),

                Token(
                    value="",
                    type=TokenType.EOL,
                    column=14
                )
            ]
        ),

        (
            "12 12.2 + - * / %",
            [
                Token(
                    value="12",
                    type=TokenType.INT,
                    column=1
                ),

                Token(
                    value="12.2",
                    type=TokenType.FLOAT,
                    column=4
                ),

                Token(
                    value="+",
                    type= TokenType.PLUS,
                    column=9
                ),

                Token(
                    value="-",
                    type= TokenType.MINUS,
                    column=11
                ),

                Token(
                    value="*",
                    type= TokenType.STAR,
                    column=13
                ),

                Token(
                    value="/",
                    type=TokenType.SLASH,
                    column=15
                ),

                Token(
                    value="%",
                    type=TokenType.PERCENT,
                    column=17
                ),

                Token(
                    value='',
                    type=TokenType.EOL,
                    column=18,
                ),
            ]
        ),


    ]
)
def test_lexer(source, expected_tokens):
    lexer = Lexer(source)
    tokens = lexer.scan()

    assert expected_tokens == tokens