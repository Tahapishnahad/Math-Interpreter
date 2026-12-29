from math_interpreter.core.errors import (
    MainMathError,
    LexicalMathError,
    SyntaxMathError,
    RuntimeMathError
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


def test_lexical_math_error_double_dots_used_in_float_token():
    error = LexicalMathError.double_dots_used_in_float_token(
        column=3
    )

    assert error.message == "can not use two '.' in a float token."
    assert str(error) == "LexicalMathError at column 3: can not use two '.' in a float token."
    assert error.column == 3


def test_syntax_math_error():
    error = SyntaxMathError(
        message="ERROR_MSG",
        column=5
    )

    assert isinstance(error, SyntaxMathError)
    assert isinstance(error.message, str)
    assert isinstance(error.column, int)
    assert str(error) == "SyntaxMathError at column 5: ERROR_MSG"

    assert error.message == "ERROR_MSG"
    assert error.column == 5


def test_syntax_math_error_more_than_one_expression():
    error = SyntaxMathError.more_than_one_expression(
        column=10
    )

    assert isinstance(error, SyntaxMathError)
    assert isinstance(error.message, str)
    assert isinstance(error.column, int)
    assert str(error) == "SyntaxMathError at column 10: can not define more than one expression, got more."


def test_syntax_math_error_invalid_literal():
    error = SyntaxMathError.invalid_literal(
        column=12,
        literal="e"
    )

    assert isinstance(error, SyntaxMathError)
    assert isinstance(error.message, str)
    assert isinstance(error.column, int)
    assert str(error) == "SyntaxMathError at column 12: invalid literal: 'e'"


def test_runtime_math_error():
    error = RuntimeMathError(
        message="ERR MSG",
        column=2
    )

    assert isinstance(error, RuntimeMathError)
    assert isinstance(error.message, str)
    assert isinstance(error.column, int)
    assert str(error) == "RuntimeMathError at column 2: ERR MSG"

def test_runtime_math_devision_by_zero():
    error = RuntimeMathError.division_by_zero(
        column=2
    )

    assert isinstance(error, RuntimeMathError)
    assert isinstance(error.message, str)
    assert isinstance(error.column, int)
    assert str(error) == "RuntimeMathError at column 2: Division by zero."
