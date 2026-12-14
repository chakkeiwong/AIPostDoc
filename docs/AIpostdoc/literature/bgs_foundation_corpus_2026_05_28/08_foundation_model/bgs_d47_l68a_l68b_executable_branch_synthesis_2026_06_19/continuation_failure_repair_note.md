# D47 Continuation Failure Repair Note

Date: 2026-06-19

## Failure

D47 closed correctly as a subgate, but the supervisor returned to the PI even
though the user had authorized a 7-hour supervised debugging run and the D47
close record named a safe next frontier:

```text
BGS_D48_POLICY_QE_CBL_VALIDATION_CONTRACT_AFTER_D47_MATCHED_L68_COMPARATOR
```

This was an execution-controller failure:

```text
supervisor_returned_to_PI_after_subgate_close_inside_remaining_timebox
subgate_closed_early_while_safe_frontier_remained
```

## Correct Behavior

When a subgate closes early inside a timed worker block, the supervisor should
record the close, classify the named next frontier, and continue if the frontier
stays inside the authorized scope and evidence contract. The PI readout belongs
at the end of the timebox or at a true boundary, not after every clean subgate.

## Repair Action

D47 remains a valid close. The live run continues into D48-A under the same
authorized envelope, with no source edits, no external disclosure, no branch
deletion, no long posterior/MCMC, and no final BGS truth claim.
