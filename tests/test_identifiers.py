from sloperator.lexer import Token, TokenType, tokenize
from sloperator.runner import run_source


def test_identifier_may_contain_digits_after_first_character():
    tokens = tokenize("score2")
    assert tokens[0] == Token(TokenType.IDENTIFIER, "score2", None, 1)


def test_identifier_may_contain_multiple_digits():
    tokens = tokenize("x1y2z3")
    assert tokens[0] == Token(TokenType.IDENTIFIER, "x1y2z3", None, 1)


def test_identifier_cannot_start_with_digit():
    tokens = tokenize("2score")
    assert tokens[0] == Token(TokenType.NUMBER, "2", 2, 1)
    assert tokens[1] == Token(TokenType.IDENTIFIER, "score", None, 1)


def test_variable_name_cannot_start_with_digit():
    result = run_source("slop 2score = 40✨\n")
    assert result.exit_code == 1
    assert "SlopLang syntax error" in result.stderr


def test_variable_names_with_digits_run():
    source = "slop score2 = 40✨\nscore2 = score2 + 2✨\nhallucinate(score2)✨\n"
    result = run_source(source)
    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == "42\n"


def test_function_and_parameter_names_with_digits_run():
    source = "clanker add2(a1, b2) {\n    ship a1 + b2✨\n}\nhallucinate(add2(40, 2))✨\n"
    result = run_source(source)
    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == "42\n"
