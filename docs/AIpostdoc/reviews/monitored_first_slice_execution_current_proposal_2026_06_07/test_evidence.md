# Test Evidence

Date:

```text
2026-06-07
```

## Focused Fixture Test

Command:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py
```

Result:

```text
4 passed in 0.02s
```

What it checks:

```text
weak proposal -> BLOCK
failed field -> first_proof_described_but_not_demonstrated
saved repair step -> repair_the_proposal_opening_with_six_slot_proof_exhibit
repaired proposal -> PASS_FOR_BOUNDED_PROPOSAL_SLICE
blocked_restart.json -> same-artifact repair frontier
restart.json -> review_or_execute_bounded_first_slice_fixture
record.md -> contains weak proposal, repair, restart evidence, and bounded non-claim text
```

## Adjacent Controller Subset

Command:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_decision_kernel.py tests/test_execution_persistence.py
```

Result:

```text
24 passed in 0.03s
```

Interpretation:

```text
The current patch did not break the Decision Kernel validator or adjacent execution-persistence
tests. This is compatibility evidence only, not product-readiness evidence.
```

