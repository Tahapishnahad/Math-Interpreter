from core.lexer import Lexer
from core.tokens import TokenType, Token


def test_lexer_stores_values_truly():
    lexer = Lexer("2 + 3")

    assert lexer.source == "2 + 3"                      
    assert lexer.column == 1
    assert lexer.position == 0


def test_peek_returns_value():
    lexer = Lexer("2 + 3")

    assert lexer.source == "2 + 3" 
    assert lexer.column == 1
    assert lexer.position == 0
    assert lexer.peek() == "2"


def test_is_at_end_returns_false():
    lexer = Lexer("2 + 3")

    assert lexer.source == "2 + 3" 
    assert lexer.column == 1
    assert lexer.position == 0
    assert not lexer.is_at_end()


def test_is_at_end_returns_false():
    lexer = Lexer("2 + 3")
    lexer.position = len("2 + 3")

    assert lexer.source == "2 + 3" 
    assert lexer.is_at_end()

def test_advance():
    lexer = Lexer("2 + 3")

    assert lexer.column == 1
    assert lexer.position == 0
    assert lexer.advance() == "2"
    assert lexer.column == 2
    assert lexer.position == 1

def test_skip_whitespace():
    lexer = Lexer("  1")
    lexer.skip_whitespace()

    assert lexer.column == 3
    assert lexer.position == 2
    assert not lexer.is_at_end()

def test_is_digit():
    lexer = Lexer("3")

    assert lexer.is_digit()

def test_read_int():
    lexer = Lexer("234")

    assert lexer.read_int() == "234"
    assert lexer.position == 3
    assert lexer.column == 4
