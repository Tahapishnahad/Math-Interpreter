class MainMathError(Exception):
    def __init__(self, message, column):
        self.message = message
        self.column = column
        super().__init__(message)

    def __str__(self):
        return f"{type(self).__name__} at column {self.column}: {self.message}"


class LexicalMathError(MainMathError):
    def __init__(self, message, column):
        super().__init__(message, column)