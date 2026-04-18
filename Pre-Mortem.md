# Project 1 Pre-Mortem — Unit Test Generation Agent

## Failure Modes

### HIGH SEVERITY

1. Incorrect expected values
   - Trigger: Complex arithmetic or multi-step logic in the function
   - Detection: pytest reports test failures
   - Mitigation: Trace through function logic step by step before writing any assertion

2. Hallucinated behavior
   - Trigger: Ambiguous function names or functions that call other functions
   - Detection: Tests pass in isolation but fail against real implementation
   - Mitigation: Only test behavior explicitly visible in the function body

3. Missing edge cases
   - Trigger: Model defaults to happy path only
   - Detection: No tests for None, empty, zero, negatives
   - Mitigation: Always include edge case checklist in prompt

4. Syntax errors in generated code
   - Trigger: Model produces markdown fences or truncated output
   - Detection: pytest fails immediately with SyntaxError
   - Mitigation: Strip markdown fences, retry loop max 3 attempts

### MEDIUM SEVERITY

5. Wrong import path
   - Trigger: Function lives in a nested module
   - Detection: ModuleNotFoundError when pytest runs
   - Mitigation: Always pass exact import path in the prompt

6. Tests for the wrong function
   - Trigger: File contains multiple functions
   - Detection: Test names don't match target function
   - Mitigation: Extract only the target function using AST befor