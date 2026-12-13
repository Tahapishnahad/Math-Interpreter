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