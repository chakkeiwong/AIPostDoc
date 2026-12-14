# P4 Result: HP Unseen-Paper Preflight

Date: 2026-07-16  
Status: `PASS_WITH_INDEPENDENT_REVIEW_PENDING`

## Decision

The HP pilot is ready for a fresh controller-owned vertical slice. The source
operator, endpoint treatment, candidates, runtime, numerical vetoes, ranking,
and nonclaims are frozen in `audit_recipe.json` before controller execution.

## Skeptical Audit

- Baseline: the paper's lambda-infinity OLS linear-trend limit, not a weak
  unrelated comparator.
- Primary criterion: finite-lambda source objective plus analytical and
  independent-implementation vetoes; no proxy diagnostic is promoted.
- Endpoint assumption: derived explicitly by eliminating the two free
  presample trend values from the paper's Equation (2).
- Environment: deterministic Python CPU execution with GPU hidden and no
  network, package install, data retrieval, or random draws.
- Stop condition: any declared veto blocks ranking and report closure.
- Claim boundary: `partial_replication`; the historical dataset, Table 1,
  Figure 1, version identity, universal lambda choice, and universal controller
  capability remain unclaimed.

No material flaw remains in the execution plan. A first diagnostic exposed a
numerical implementation issue, not a mathematical or scientific failure: the
pivoted Gauss-Jordan solution agreed with independent implementations to about
`1.2e-12` but had a `4.53e-9` first-order residual in a system with condition
number about `2.55e4`. The repaired implementation uses conjugate gradient as
the primary numerical solution and retains pivoted elimination as the
independent comparator. The frozen `1e-9` residual veto was not relaxed.

## Evidence

- Primary PDF SHA-256:
  `a076a4614f309792287b9cde535541518e31bc22727f77350521e6fd14860e28`
- Runtime script SHA-256:
  `a732fde5422f699827d2848a449cebe0c0d65d1ee7d0ff8b0f97174e5de9b811`
- Focused-test SHA-256:
  `95af5a96a837b9876a5c79e6ffc346645e4e0b44e86a624a6bb138b72b255ce2`
- Canonical recipe SHA-256:
  `3971d56b6b2a06de36cb0815527934fbd8a7da618f2c18fec7f12d025f642c89`
- Focused tests: `4 passed`.
- Direct repaired runtime: accepted with all seven internal vetoes true.
- First-order residual: `9.401457390367796e-11`.
- Independent-solver maximum difference: `1.2025935802739696e-12`.
- Source HP objective: `0.14027133963728605`.
- Linear-trend objective: `0.14226340272437132`.
- Recipe parser: accepted `partial_replication` with 17 frozen checks.
- Mission-control validator: accepted with no errors or warnings.

## Default And Assumption Audit

| Choice | Provenance | Status | Failure mode | Early diagnostic |
| --- | --- | --- | --- | --- |
| `lambda=1600` | PDF p. 8 / printed p. 6 | paper-bound target | universal-default overclaim | explicit recipe nonclaim and 400/6400 sensitivity |
| natural endpoint matrix | source Equation (2) presample elimination | derived default | software convention silently substituted | endpoint derivation and analytical test |
| CG primary solver | repaired local numerical choice | implementation choice | nonconvergence or false residual | first-order residual and dense comparator |
| pivoted dense comparator | independent local implementation | diagnostic comparator | conditioned residual could falsely veto primary result | cross-solver solution difference; not primary residual |
| deterministic 40-point fixture | locally authored analytical fixture | diagnostic baseline | mistaken for historical empirical evidence | explicit outcome and historical-data nonclaims |
| `1e-9` numerical veto | pre-runtime P4 contract | reviewed threshold hypothesis | too loose to expose formula error or too tight for conditioning | analytical invariants and independent-solver scale |

## Scientific Verdict

The preflight supports execution of a bounded filter-operator reconstruction.
It does not yet prove the controller path, because the actual one-command run,
restart evidence, package validation, and report inspection belong to P5.

## Next Action

Obtain bounded independent mathematical review, then execute P5 from a fresh
absent output directory without changing the recipe, targets, or claim scope.
