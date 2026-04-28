# RepoPilot Agent Workflow Trace

Date: 2026-04-28

Scenario: repair a repository utility that crashes when the filter list is empty.

## Input

Issue: `build_query([])` should return `status:any`, but the test run crashes with `IndexError`.

## Planner Agent

1. Reproduce the failing test.
2. Read the utility function and related tests.
3. Find the smallest safe patch.
4. Re-run the focused test suite.
5. Produce review notes and risk summary.

## Code Reader Agent

Relevant files:

- `src/repopilot/filter_logic.py`
- `tests/test_filter_logic.py`

Root cause:

`normalize_filters()` previously read `filters[0]` before checking whether the list was empty. That access was unused and crashed on `[]`.

## Patch Agent

Patch:

- Remove the unused first-item read.
- Add an explicit guard for empty or falsy filter input.
- Keep existing normalization behavior for non-empty lists.

## Test Runner Agent

Verification commands:

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Result:

- Before: failing test reproduced.
- After: all tests pass.

## Reviewer Agent

Risk level: low.

Reasoning:

The patch narrows behavior only for empty or falsy input and preserves existing output for non-empty lists. A useful follow-up is to add explicit tests for `None` and lists containing only blank strings if those inputs are expected from callers.
