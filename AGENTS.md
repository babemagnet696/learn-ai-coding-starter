# Agent Notes

## Commands

Run from the project root with `uv` (Python 3.13; dev deps: pytest, ruff, ty).

```bash
uv run pytest
uv run pytest tests/test_evaluator.py -q   # focused test file
uv run ruff format --check
uv run ruff check
uv run ty check
```

Run/check SlopLang programs through the CLI:

```bash
uv run sloperator.py path/to/program.slop
uv run sloperator.py --check path/to/program.slop
```

## Workflow

- After any code/config change, all four checks above must pass before committing.
- Boot.dev lessons are run with `bootdev run`; submit only after a passing run with `printf 'Y\n' | bootdev run -s`. Commit only changed files and push to `origin main`.
- The `run_slop` tool (`.opencode/plugins/run-slop.ts`) executes `.slop` files and returns JSON `{stdout, stderr, exitCode}`.

## Architecture

- Pipeline: `sloperator.py` → `sloperator/runner.py` → `sloperator/lexer/` → `sloperator/parser/` → `sloperator/evaluator/` (tree-walking interpreter).
- `docs/spec.md` is the language source of truth. Examples live in `examples/`, playground server in `playground/server.py`.
- `sloperator/runner.py` exposes `run_source(source)` returning `RunResult(stdout, stderr, exit_code)`; most tests assert against this.
- Error diagnostics are exact and tested in `tests/test_errors.py` (`SlopLang <kind> error at line N: <message>\n`) — update tests when changing messages.
- `tests/test_examples.py` requires every `examples/*.slop` to exit 0 with empty stderr and non-empty stdout.

## SlopLang / Repo Gotchas

- SlopLang source uses smart quotes `“”`, em dash comments `—`, and the `✨` statement terminator; never straight ASCII quotes or semicolons.
- `hallucinate` is variadic: arguments are printed space-separated with a trailing newline; no arguments prints a blank line.
- `opencode.jsonc` denies read-tool access to `*.env` and `opencode.jsonc`; use shell when config inspection is necessary.
- `uv.lock` is listed in `.ignore` (for search tools) but intentionally remains tracked by Git; `/logs/` is gitignored.
