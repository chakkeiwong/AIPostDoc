# Citation Graph And Closure Obligations

Date: 2026-07-14

Status: `SELECTED_SURFACE_METHOD_CLOSURE_COMPLETE_DEFERRED_CLAIM_DEPENDENCIES_VISIBLE`

## Depth 0

`AG07-PAPER-PRIMARY` is the selected target. Sections III-V and the Appendix
were inspected for model, estimation, measurement, and code-alignment intake.

## Depth 1 Technical Dependencies

| Dependency | Role in the target | Intake status | Why it remains open |
| --- | --- | --- | --- |
| Schmitt-Grohe and Uribe (2003), DOI `10.1016/S0022-1996(02)00056-9` | debt-elastic interest-rate closure in equation (5) | local NBER working-paper copy hash-bound; Section 3 and sensitivity discussion technically read | selected-surface dependency closed; this does not validate the Aguiar-Gopinath calibration or timing |
| Hansen (1982), DOI `10.2307/1912775` | optimal GMM weighting and J-test | public access checked; no open technical copy captured; not counted read | deferred because the selected fixed-parameter Table 5 diagnostic does not estimate GMM or run a J-test |
| Cochrane (1988), DOI `10.1086/261569` | random-walk variance measure, equations (12)-(13) | public access checked; no open technical copy captured; not counted read | deferred because the selected diagnostic does not construct the random-walk share |
| Beveridge and Nelson (1981), DOI `10.1016/0304-3932(81)90040-4` | permanent/transitory decomposition, equations (9)-(11) | public access checked; no open technical copy captured; not counted read | deferred because the selected diagnostic does not perform the decomposition |
| Bergoeing et al. (2002), DOI `10.1006/redy.2001.0150` | annual Solow-residual input series | exact citation identified, data object not captured | needed for direct-estimation and data-same-object claims |
| Neumeyer and Perri (2005), DOI `10.1016/j.jmoneco.2004.04.011` | business-cycle data and omitted interest-rate comparator | exact citation identified, source/data not captured | needed for full measurement and omitted-shock audit |

Method closure is complete only for the selected fixed-parameter Table 5
diagnostic. The deferred sources must be reopened before GMM, J-test,
random-walk-share, or permanent/transitory-decomposition claims. No full-corpus
citation closure or foundation readiness is claimed.

## Code Lineage

`AG07-PAPER-PRIMARY` -> `AG07-CODE-PFEIFER` is a third-party reconstruction
edge. `AG07-CODE-PFEIFER` -> `AG07-CODE-AGTREND-DYNARE53` is a recovered
historical working-paper comparator edge. The separate
`AG07-CODE-PFEIFER` -> `AG07-CODE-AGMODEL-UNRECOVERED` filename edge remains
unresolved. None establishes author provenance or published-paper same-object
identity.

## Depth 2 Rule

The target-specific question is now frozen to published Table 5 panel A,
specification 1. No depth-two source is required for this fixed-parameter
simulation diagnostic. Reopen depth 2 only if a runtime discrepancy requires a
specific filter, solver, or transformation source, or if the lane expands to
GMM, the random-walk share, or decomposition. Citation count is not a
completion criterion.
