---
name: create-test-program
description: Create a SlopLang example program and an exact-output test for a language feature
---

# Create Test Program

Given a language feature:

1. Read `docs/spec.md` to confirm the feature's syntax and semantics.
2. Write an example program demonstrating the feature in `examples/`.
3. Add an exact-output test for it in `tests/test_example_outputs.py`, asserting the expected stdout, stderr, and exit code.
