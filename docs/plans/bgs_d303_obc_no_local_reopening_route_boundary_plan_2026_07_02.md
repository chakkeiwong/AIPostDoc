# BGS D303 OBC No-Local-Reopening-Route Boundary Plan

Date: 2026-07-02

## Objective

D293 still blocks exact OBC or accepted approximation. D290 and D294 already
tested the obvious local reopening routes: active-lambda fresh extraction,
simple timing shift, stronger horizon/search, and diagnostic approximation
ratios. D303 records whether any further package-local OBC diagnostic is
legitimate before shifting effort to a different blocker.

Endpoint:

```text
D303_OBC_NO_LOCAL_REOPENING_ROUTE_CERTIFIED
D303_OBC_REOPENING_ROUTE_FOUND
D303_OBC_BOUNDARY_REVIEW_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is there a source-backed, package-local OBC reopening route left after D261, D286, D290, and D294? |
| baseline/comparator | D290 reopening conditions R1-R4 and D294 routes R1-R6. |
| primary criterion | Certify no local reopening route if exact replay, simple timing shift, stronger horizon/search, approximation ratio, corrected object, and independent comparator routes are all blocked or unavailable under existing evidence. |
| veto diagnostics | Missing D261/D286/D290/D294 artifacts, unresolved contradiction between D290 and D294, or any route with current `pass` or `available` status. |
| explanatory diagnostics | Route matrix, reopening condition matrix, mask failure summary, approximation-ratio summary, and required external evidence list. |
| not concluded | No final BGS truth, no paper-error claim, no accepted OBC approximation, no structural QE/CBL effect-size validation, and no claim that private/corrected official materials do not exist. |
| artifact | D303 result JSON, route matrix, no-local-route certificate, phase result, gap ledger update, senior-PI readout, and node card. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| governance-only work | PASS: D303 is allowed only because it decides whether to stop repeating exhausted OBC diagnostics and move to another blocker. |
| hidden local route missed | PASS: it must enumerate D290 R1-R4 and D294 R1-R6; any available route blocks certification. |
| overclaiming absence | PASS: it certifies no current package-local route, not absence of private official objects or future comparators. |
| proxy metric promoted | PASS: diagnostic ratios remain proxies and cannot become accepted approximation bounds. |
| stale context | PASS: follows D293 after D302; uses current D290/D294 evidence. |

Audit verdict:

```text
D303_PLAN_AUDIT_PASS_OBC_NO_LOCAL_ROUTE_BOUNDARY
```

## Work Order

1. Read D261, D286, D290, and D294 OBC artifacts.
2. Build a route matrix over exact replay, timing shift, stronger search,
   approximation bound, corrected official object, and independent comparator.
3. Certify whether any package-local route remains legitimate.
4. If no route remains, update D293/report language only if it changes the
   blocker action, then switch effort to Appendix I--L or posterior protocol.

## Boundary

Allowed: read-only evidence aggregation, route table, certificate, report/gate
matrix integration if needed.

Forbidden: new OBC model edits, source YAML/data/model edits, unbounded runtime,
final OBC/structural effect-size claims, paper-error claims, or claims about
nonexistence of private/corrected official materials.
