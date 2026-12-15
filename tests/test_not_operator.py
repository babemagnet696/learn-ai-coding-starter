import pytest

from sloperator.runner import run_source


def test_bang_flips_booleans():
    result = run_source("hallucinate(!✅, !❌, !!✅)✨")
    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == "❌ ✅ ✅\n"


@pytest.mark.parametrize(
    ("source", "message"),
    [
        ("hallucinate(!1)✨", "operand of unary '!' must be a boolean, got number"),
        ("hallucinate(!“slop”)✨", "operand of unary '!' must be a boolean, got string"),
    ],
)
def test_bang_rejects_non_booleans(source: str, message: str):
    result = run_source(source)
    assert result.exit_code == 1
    assert result.stdout == ""
    assert result.stderr == f"SlopLang runtime error at line 1: {message}\n"
