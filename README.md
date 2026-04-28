# RepoPilot Agent Workflow

RepoPilot is a small, auditable AI-agent workflow for repository maintenance tasks. It focuses on the routine work around a code fix: reading the issue, reproducing the failure, locating the smallest relevant code area, applying a minimal patch, running tests, and producing review notes.

This repository is intentionally compact so the full workflow can be inspected quickly.

## What This Demonstrates

- A failing test is reproduced for an empty-filter bug.
- The root cause is narrowed to a single unused first-item read.
- A minimal patch is applied.
- The same test suite passes after the fix.
- The agent workflow is documented in `docs/agent-workflow.md`.

## Project Structure

```text
src/repopilot/filter_logic.py        Fixed utility module
tests/test_filter_logic.py           Regression tests
docs/agent-workflow.md               Planner / Reader / Patch / Test / Review trace
evidence/before_failure.log          Failure output before the fix
evidence/after_success.log           Passing output after the fix
evidence/patch.diff                  Minimal patch diff
```

## Run Tests

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Expected result:

```text
Ran 3 tests
OK
```

## Agent Workflow

RepoPilot uses five steps:

1. Planner Agent: turns the issue or failing log into a checklist.
2. Code Reader Agent: identifies the relevant files and the smallest change area.
3. Patch Agent: applies a minimal, reviewable patch.
4. Test Runner Agent: runs focused tests and records output.
5. Reviewer Agent: summarizes risk, verification, and follow-up tests.

See [docs/agent-workflow.md](docs/agent-workflow.md) for the full trace.
