# D56-A Node Card 002: Dynare Date Format Bridge

Date: 2026-06-20

Work order ID: `BGS-D56A-DYNARE-POSTERIOR-LIKELIHOOD-BRIDGE`

Node proposal ID: `D56A-NODE-002`

Worker: Codex local bounded worker

## Discovery Source

| field | value |
| --- | --- |
| artifact/source inspected | `run/logs/d56a_dynare_smoke_r2_stderr.log` |
| exact line/equation/code anchor | Dynare stderr: `The input cannot be interpreted as a date.` |
| command or reading step that found it | bounded `timeout 120 octave ... dynare d56a_est.mod ...` |

## Proposed Node

| field | value |
| --- | --- |
| node title | normalize package-local data date labels for Dynare dseries |
| affected model/equation/code area | package-local `BGS_est_data_d56a.csv` only |
| why it matters for the current endpoint | Dynare reaches estimation initialization but cannot parse original mixed date strings like `1-apr-73`; likelihood smoke cannot proceed. |
| branch options or hypotheses | A: normalize package-local date column to sequential `YYYYQ#` labels; B: remove date column; C: stop with data-format blocker |
| current evidence for each branch | A preserves observation order and keeps a date column compatible with Dynare examples; B may work but is a larger data-shape change; C leaves a fixable bridge blocker unresolved. |
| smallest diagnostic or derivation needed | regenerate local data copy, rerun parser and bounded smoke |

## Relevance Gate

| gate question | answer |
| --- | --- |
| directly blocks current work-order objective? | yes |
| affects L64/L68/EQ8/OBC/QE/CBL or other named live branch/guard? | no |
| can falsify or repair the current active branch? | repair only |
| requires source/model edit, external disclosure, or PI judgment? | no |

## Worker Recommendation

```text
EXPAND_NOW
```

Worker rationale: this is a package-local data-format transform for Dynare
parsing. It does not edit source data and does not change observable values.

## Supervisor Disposition

```text
APPROVE_EXPAND_NOW
```

Supervisor rationale: the repair directly advances D56-A and stays inside the
evidence contract.

## Non-Claims

This node card does not establish branch truth, posterior validity, model
correctness, or permission to edit source data.
