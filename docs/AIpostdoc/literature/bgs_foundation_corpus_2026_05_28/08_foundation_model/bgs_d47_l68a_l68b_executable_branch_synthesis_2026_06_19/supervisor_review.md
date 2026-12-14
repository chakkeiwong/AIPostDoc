# D47 Supervisor Review

Date: 2026-06-19

## Verdict

```text
PASS_WITH_LIMITS_D47_MATCHED_L68_PYDSGE_COMPARATOR
```

## Scope Check

| item | verdict | evidence |
| --- | --- | --- |
| dedicated D47 plan existed before runtime | PASS | `docs/plans/bgs_d47_l68a_l68b_executable_branch_synthesis_plan_2026_06_19.md` |
| package-local copies only | PASS | local YAML/data copies under `local_inputs/` |
| one-row L68-A variant | PASS | `l68a_variant_diff.md` shows only `k,b` to `kb,bb` in the line-68 row |
| source YAML/data unchanged | PASS | result JSON reports source hashes unchanged |
| common finite starts | PASS | 108 common finite starts collected after 133 attempts |
| bounded runtime | PASS | 5 pydsge steps per branch |
| backend checks | PASS | both branches have `5 x 108 x 54` chain, `5 x 108` log-prob, all finite log-probs, nonzero accepted moves |
| no external disclosure | PASS | no Claude/web/external call in D47 |
| no final truth overclaim | PASS | synthesis retains non-identifiability and L68-B comparator |

## Evidence Contract Result

The D47 primary criterion passed. Both L68 branches load under the same
observable/dimension contract, share a common finite-start set, and pass the
same 5-step mechanics gate.

The most important scientific interpretation is narrow:

```text
L68-A pydsge executable-mechanics support is now matched against L68-B.
```

The D47 result does not resolve the D29/D32 source-authority failure to demote
L68-B. It only removes the previous executable-evidence asymmetry against
L68-A.

## Decision

The planning-leading candidate can now be described as:

```text
cand_l64a_l68a_eq8a, with matched pydsge executable-mechanics support
```

It must not be described as:

```text
final BGS model
branch truth
singleton corrected model
replication-ready posterior model
```

## Next Frontier

Proceed to a D48 validation-contract gate only with a fresh plan/evidence
contract. The next gate should be policy/QE/CBL validation, not another
unmotivated L68 mechanics run.
