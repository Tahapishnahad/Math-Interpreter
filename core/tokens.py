from dataclasses import dataclass
from enum import Enum

class TokenType(Enum):
    """
    TokenType is an Enum class how stores interpreter's tokens.
    """

    NUMBER = "NUMBER"
    PLUS = "PLUS"
    MINUS = "MINUS"
    STAR = "STAR"
    SLASH = "SLASH"
    PERCENT = "PERCENT"