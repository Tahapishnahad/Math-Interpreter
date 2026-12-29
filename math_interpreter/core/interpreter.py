from math_interpreter.core.ast import Line

class Interpreter:
    def __init__(self, line: Line):
        """
        Init function for runtime interpreter.

        line: The line AST.
        """

        self.line = line