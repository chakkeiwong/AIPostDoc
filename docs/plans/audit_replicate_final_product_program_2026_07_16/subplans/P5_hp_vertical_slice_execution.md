# P5 Subplan: HP Vertical Slice Execution

Status: `PASS_CONTROLLER_GAPS_01_TO_06_AND_09_CLOSED`

## Objective

Run the fresh HP paper/corpus/output workflow, exercise repair and restart, and
produce the first controller-owned reader report and code package.

## Entry Conditions

- P4 evidence contract and recipe frozen;
- output directory absent;
- only locally authored deterministic CPU code is executable.

## Required Artifacts

- fresh run directory and run manifest;
- all nine stage artifacts and provenance graph;
- injected interruption/resume evidence;
- numerical validation and candidate ranking;
- reader report Markdown/PDF and code package manifest;
- consolidated scientific result and `results/P5_result.md`.

## Checks And Review

- run one process at a time with a bounded timeout and GPU intentionally hidden;
- apply analytical/numerical vetoes before ranking;
- verify report rendered text and package closure;
- rerun from a clean archive/install surface;
- independent read-only review of the scientific verdict and package.

## Evidence Contract

Primary pass: the generic command completes without paper-specific controller
branches or manual state mutation, numerical vetoes pass, restart causes no
duplicate effect, and the report correctly labels the bounded result as exact,
partial, best reconstruction, or true blocked.

## Forbidden Claims And Actions

- no universal capability or product-readiness claim;
- no complete HP empirical-paper replication claim without historical data;
- no change to targets/criteria after observing outputs.

## Handoff

P6 starts after the HP proof is reviewed and the controller gap ledger can be
updated from behavioral evidence. Fix implementation/report defects under the
frozen contract; stop if scientific criteria would need post-result revision.
