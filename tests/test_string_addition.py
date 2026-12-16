from sloperator.runner import run_source


def test_string_addition_concatenates_strings():
    result = run_source("hallucinate(“hello” + “, ” + “slop”)✨")
    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == "hello, slop\n"


def test_string_addition_with_empty_strings():
    result = run_source("hallucinate(“” + “slop” + “”)✨")
    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == "slop\n"
