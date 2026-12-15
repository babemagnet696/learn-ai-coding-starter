from sloperator.runner import run_source


def test_call_used_directly_as_argument_to_another_call():
    source = """clanker double(n) {
    ship n * 2✨
}
hallucinate(double(double(5)))✨"""
    result = run_source(source)
    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == "20\n"
