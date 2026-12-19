from dataclasses import dataclass

@dataclass
class ColumnLocation:
    """
    Locates the AST's  column location for errors.

    Arguments:
        column: The column of the AST
    """

    column: int
