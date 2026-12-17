from core.errors import MainMathError


def test_math_error():
    error = MainMathError(
        message="Some error",
        column=3
    )

    assert error.message == "Some error"
    assert str(error) == "MainMathError: MainMathError at col -> 3: Some error"
    assert error.column == 3