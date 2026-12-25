from math_interpreter.core.tokens import Token, TokenType


def test_token_stores_data_truely():
    int_token = Token(
        value="1",
        type=TokenType.INT,
        column=3
    )

    assert isinstance(int_token.value, str)
    assert isinstance(int_token.type, TokenType)
    assert isinstance(int_token.column, int)

    assert int_token.value == "1"
    assert int_token.type == TokenType.INT
    assert int_token.column == 3