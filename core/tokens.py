from dataclasses import dataclass
from enum import Enum

class TokenType(Enum):
    """
    TokenType is an Enum class how stores interpreter's tokens.
    """

    INT = "INT"
    FLOAT = "FLOAT"
    PLUS = "PLUS"
    MINUS = "MINUS"
    STAR = "STAR"
    SLASH = "SLASH"
    PERCENT = "PERCENT"
    EOL = "EOL"


@dataclass
class Token:
    """
    Token is a dataclass how stores a token's data.

    Attributes:
        value: Value of the token. like: '+', '12'.
        type: Type of the token. Its a TokenType like: 'TokenType.INT'.
        column: Location of the token in line.
    """

    value: str
    type: TokenType
    column: int