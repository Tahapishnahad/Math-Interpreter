from core.lexer import Lexer


def test_lexer_stores_values_truly():
    lexer = Lexer("2 + 3")

    assert lexer.source == "2 + 3"                      
    assert lexer.position == 0

def test_peek_returns_value():
    lexer = Lexer("2 + 3")

    assert lexer.source == "2 + 3" 
    assert lexer.position == 0
    assert lexer.peek() == "2"