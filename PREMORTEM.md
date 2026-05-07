# Project 1 Pre-Mortem — Unit Test Generation Agent

## Failure Modes

| # | Failure Mode | Severity | Trigger | Detection Method | Mitigation |
|---|---|---|---|---|---|
| 1 | Incorrect expected values | 🔴 HIGH | Complex arithmetic or multi-step logic in the function | pytest reports test failures | Trace through function logic step by step before writing any assertion |
| 2 | Hallucinated behavior | 🔴 HIGH | Ambiguous function names or functions that call other functions | Tests pass in isolation but fail against real implementation | Only test behavior explicitly visible in the function body |
| 3 | Missing edge cases | 🔴 HIGH | Model defaults to happy path only | No tests for None, empty, zero, negatives | Always include edge case checklist in prompt |
| 4 | Syntax errors in generated code | 🔴 HIGH | Model produces markdown fences or truncated output | pytest fails immediately with SyntaxError | Strip markdown fences, retry loop max 3 attempts |
| 5 | Wrong import path | 🟡 MEDIUM | Function lives in a nested module | ModuleNotFoundError when pytest runs | Always pass exact import path in the prompt |
| 6 | Tests for the wrong function | 🟡 MEDIUM | File contains multiple functions | Test names don't match target function | Extract only the target function using AST before prompting |
| 7 | Weak assertions | 🟡 MEDIUM | Model hedges when uncertain about return values | All tests pass but assert nothing meaningful | Prompt must require exact expected values in every assertion |
| 8 | Missing pytest.raises tests | 🟡 MEDIUM | Model focuses on happy path, ignores raises | No pytest.raises blocks in generated file | Explicitly list all exceptions in the prompt |
| 9 | Test execution timeout | 🟢 LOW | Recursive functions or huge input values | pytest hangs | Set pytest-timeout to 10 seconds per test |
| 10 | Flaky tests from randomness or datetime | 🟢 LOW | Function uses datetime.now() or random | Tests pass sometimes, fail other times | Use unittest.mock.patch for datetime and random |
| 11 | Token limit truncates output | 🟢 LOW | Large function, many edge cases | Generated file has incomplete syntax near the end | Set max_tokens to 2000, keep prompts concise |
