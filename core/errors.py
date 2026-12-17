class MainMathError(Exception):
    def __init__(self, message, column):
        self.message = message
        self.column = column
        super().__init__(message)

    def __str__(self):
        return f"MainMathError: {type(self).__name__} at col -> {self.column}: {self.message}"