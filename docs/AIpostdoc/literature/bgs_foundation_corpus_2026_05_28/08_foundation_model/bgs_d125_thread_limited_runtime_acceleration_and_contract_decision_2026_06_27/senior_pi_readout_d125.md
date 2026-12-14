# Senior PI Readout: D125

Date: 2026-06-27

## Bottom Line

D125 succeeded for the restricted posterior lane. We now have two independent
fresh `64 x 8192` restricted fixed-low-`lamb_cbl` posterior replicates that
complete, move, remain finite, clear the predeclared reportable tau floor, and
agree across replicates.

This is not the final BGS truth. It is strong enough to write a current-best
restricted-candidate report with honest nonclaims.

## The Evidence

| check | result |
| --- | --- |
| seed `12511` | `8192/8192`, finite, acceptance `0.1910`, min `nsteps/(50*tau)=0.8125` |
| seed `12512` | `8192/8192`, finite, acceptance `0.1894`, min `nsteps/(50*tau)=0.5010` |
| best log-prob spread | `1.2456`, below the `10.0` veto threshold |
| worst median-spread/pooled-sd | `0.1277` for `phiss`, below the `2.5` veto threshold |
| tau strength | reportable, not strong |

The key practical repair was not a model change. It was the clean
thread-limited runtime environment:

```text
OMP_NUM_THREADS=1
OPENBLAS_NUM_THREADS=1
MKL_NUM_THREADS=1
NUMEXPR_NUM_THREADS=1
```

## What This Lets Us Say

We can now report the current restricted fixed-low-`lamb_cbl` candidate family
with two long posterior diagnostics under the project evidence contract. The
posterior lane is no longer blocked merely by runtime or short-chain tau budget.

## What This Still Does Not Solve

| unresolved item | status |
| --- | --- |
| active `lamb_cbl` | still a model-design/identification boundary blocker |
| fully active 54-row BGS surface | not repaired by D125 |
| unique final BGS truth | not claimed |
| shock extraction/counterfactuals | not ready |
| QE/CBL headline replication | not established |
| strong tau budget | not cleared |

## Next Step

Run D126: consolidate the current best code artifacts, D125 restricted posterior
evidence, and all remaining blocked dimensions into a senior-PI-readable current
report. The report should say exactly which code family is runnable, what
posterior evidence exists, and what remains blocked.
