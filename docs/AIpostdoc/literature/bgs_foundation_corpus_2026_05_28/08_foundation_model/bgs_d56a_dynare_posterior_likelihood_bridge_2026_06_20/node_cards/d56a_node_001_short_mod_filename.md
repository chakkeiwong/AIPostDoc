# D56-A Node Card 001: Dynare Short Mod Filename

Date: 2026-06-20

Work order ID: `BGS-D56A-DYNARE-POSTERIOR-LIKELIHOOD-BRIDGE`

Node proposal ID: `D56A-NODE-001`

Worker: Codex local bounded worker

## Discovery Source

| field | value |
| --- | --- |
| artifact/source inspected | `run/logs/d56a_dynare_smoke_stderr.log` |
| exact line/equation/code anchor | Dynare stderr: `the name of your .mod file is too long, please shorten it` |
| command or reading step that found it | bounded `timeout 120 octave ... dynare cand_l64a_l68a_eq8a_d56a_estimation_bridge.mod ...` |

## Proposed Node

| field | value |
| --- | --- |
| node title | package-local short Dynare filename repair |
| affected model/equation/code area | package-local generated filename only |
| why it matters for the current endpoint | Dynare refuses to start before likelihood/estimation smoke; the bridge objective cannot proceed until filename is shortened. |
| branch options or hypotheses | A: regenerate bridge as `d56a_est.mod`; B: stop with packaging blocker |
| current evidence for each branch | A is safe because filename only changes package-local artifact path; B would leave a fixable non-scientific blocker unresolved. |
| smallest diagnostic or derivation needed | regenerate bridge, rerun parser, rerun bounded smoke |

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

Worker rationale: this is a package-local filename repair, not a source/model
or scientific branch change.

## Supervisor Disposition

```text
APPROVE_EXPAND_NOW
```

Supervisor rationale: the repair directly advances D56-A and stays within the
work order.

## Non-Claims

This node card does not establish branch truth, final-model status, posterior
validity, model correctness, or permission to edit source/model files.
