from core.errors import (
    MainMathError,
    LexicalMathError
)


def test_math_error():
    error = MainMathError(
        message="Some error",
        column=3
    )

    assert error.message == "Some error"
    assert str(error) == "MainMathError at column 3: Some error"
    assert error.column == 3


def test_lexical_math_error():
    error = LexicalMathError(
        message="Some error",
        column=3
    )

    assert error.message == "Some error"
    assert str(error) == "LexicalMathError at column 3: Some error"
    assert error.column == 3


def test_lexical_math_error_invalid_token():
    error = LexicalMathError.invalid_token(
        token_value="invalid",
        column=3
    )

    assert error.message == "'invalid' is an invalid token."
    assert str(error) == "LexicalMathError at column 3: 'invalid' is an invalid token."
    assert error.column == 3