# D48-A Node Proposal Card: Declared Diff Order Checker

Date: 2026-06-19

Node proposal ID: `D48A-NODE-001`

## Node

The D48-A runner created the intended package-local variants and the source
hashes stayed unchanged, but `contract_pass` was false because the declared
diff checker compared exact change-line order. Unified diff groups adjacent
parameter deletions before adjacent insertions:

```text
- phi_qeb : 0.
- phi_qek : 0.
+ phi_qeb : 0.5
+ phi_qek : 0.5
```

The checker expected alternating old/new rows:

```text
- phi_qeb : 0.
+ phi_qeb : 0.5
- phi_qek : 0.
+ phi_qek : 0.5
```

## Disposition

```text
EXPAND_NOW
```

This is a fixable checker bug inside the D48-A evidence contract. The variant
diff itself is readable and limited to declared rows.

## Repair

Patch the runner so declared diff validation checks set equality of expected
change lines, while preserving line-count checks and exact text checks. Rerun
the same bounded no-MCMC preflight.

## Non-Claims

This node is not evidence for policy validation, QE transmission, posterior
validity, branch truth, or final BGS correctness.
