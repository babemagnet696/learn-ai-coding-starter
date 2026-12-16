# Agent Notes

## Project Layout

- `sloperator.py` — CLI entrypoint.
- `sloperator/` — interpreter pipeline: `runner.py`, `lexer/`, `parser/`, `evaluator/`.
  - `runner.py` exposes `run_source(source)` returning `RunResult(stdout, stderr, exit_code)`.
- `docs/spec.md` — language specification and authority for language behavior.
- `examples/` — sample `.slop` programs; `tests/` — pytest suite; `playground/server.py` — local web playground.
- `tests/test_examples.py` requires every `examples/*.slop` to exit 0 with empty stderr and non-empty stdout.

## Validation

Run from the project root with `uv` (Python 3.13).

```bash
uv run pytest
uv run pytest tests/test_evaluator.py -q   # focused test file
uv run pytest tests/test_comparisons.py -q # comparison regression tests
uv run ruff format --check
uv run ruff check
uv run ty check
uv run sloperator.py path/to/program.slop
uv run sloperator.py --check path/to/program.slop
```

- All four checks must pass after code or config changes.
- After any code changes, run `uv run ruff format`.

## Testing

- Never modify existing tests unless explicitly instructed to do so.
- If an existing test fails after a refactor or feature change, treat it as a regression in implementation code, not a defect in the test.
- Only add new test cases or new test files to cover new functionality.

## Language Behavior

See [docs/spec.md](docs/spec.md) to confirm syntax, built-ins, and error behavior.

## Boot.dev Protocol

After making changes, ask the user whether it is okay to run the Boot.dev protocol before running it — do not run it automatically.

1. Run local validation (`uv run pytest`, `uv run ruff format --check`, `uv run ruff check`, `uv run ty check`). If any fail, stop and report the failures to the user first — do not fix them automatically.
2. Run the lesson with `bootdev run`. If any step fails, stop and report the failing step, its command, and output; do not submit, commit, or push.
3. Submit a passing lesson with `printf 'Y\n' | bootdev run -s` and confirm it ends with `All tests passed!`.
4. Stage only the files changed for the task and commit them with a clear message.
5. Push with `git push origin main`, then verify with `git status -sb` and `git log --oneline -1`.
