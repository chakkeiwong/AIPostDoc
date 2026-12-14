# Test Evidence

Date:

```text
2026-06-07
```

## Focused Workbench Slice Tests

Command:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py
```

Result:

```text
6 passed in 0.04s
```

## Adjacent Controller Subset

Command:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_decision_kernel.py tests/test_execution_persistence.py
```

Result:

```text
26 passed in 0.05s
```

Interpretation:

```text
Focused tests now cover the original one-fixture path and the bigger three-fixture control suite.
Adjacent Decision Kernel and execution-persistence tests still pass. This is compatibility and
bounded control evidence only.
```

