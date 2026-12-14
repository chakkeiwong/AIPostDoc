# Convergence Decision And Next Phase 10a Queue

Date: 2026-05-16
Status: converged for `blocked_thesis_dossier`; not converged for `thesis_grade_candidate`

## Why The Current Loop Stops

The Phase 10a/10 loop reached a legitimate fixed point for the only status currently supported by
the evidence: `blocked_thesis_dossier`.

Claude Code independently accepted:

- Phase 10a Round 2 as sufficient for blocked-dossier Phase 10 assembly;
- the Phase 10 LaTeX artifact as an honest `blocked_thesis_dossier`.

Claude Code independently vetoed:

- thesis-grade candidacy;
- corrected-model claims;
- production data/likelihood readiness;
- runtime OBC validation;
- TFP readiness.

Continuing to rewrite Phase 10 without new research would be local optimization. The remaining
gaps are not prose gaps. They are research gaps requiring derivations, page/source witnesses,
runtime evidence, data-pipeline evidence, or model/state-space closure.

## Next Phase 10a Research Queue

The next loop should not start from the LaTeX file. It should start from these research work
packages.

| Priority | Work package | Objective | Evidence needed | Exit criterion |
| --- | --- | --- | --- | --- |
| 1 | Equation-by-equation model atlas | Turn branch atlas into implementation-facing atlas | Appendix C.5 rows, YAML rows, branch membership, status, source paths | every implementation-relevant equation has source/status/branch row |
| 2 | Household primitive derivation | Close or refine C.52-C.57 | utility, budget constraint, growth normalization, portfolio adjustment costs, page witnesses | FOC packet admits or blocks each household equation |
| 3 | Real-side primitive derivation | Move beyond diagnostic real-side branches | investment adjustment, capital accumulation, utilization, production, resource, Calvo price/wage templates | proposition packet admits or rejects each real-side branch mapping |
| 4 | Banking C.71 and full C.76 derivation | Resolve highest-value banking blockers | page crops, incentive constraint, old-banker net-worth law, lag timing | C.71 and C.76 get term-by-term derivation or precise blocked proof obligation |
| 5 | C.77 source/runtime explanation | Rank YAML aggregate world | source generation semantics, branch evidence, market-clearing restrictions | classify YAML C.77 as alias, shortcut, source artifact, or bug candidate |
| 6 | OBC runtime fixture | Separate source placeholder from runtime behavior | typed OBC contract, tiny crossing-bound fixture, solver trace | runtime semantics accepted or explicitly blocked by missing permission/tool |
| 7 | Raw-source data parity | Move beyond final CSV witness | raw data sources, vintages, transform script execution or replay, missingness policy | data contract passes or names exact unreproduced transforms |
| 8 | State-space/TFP skeleton | Test TFP readiness after model/data gates | closed branch, state/shock/observable ordering, measurement covariance | typed state-space contract exists or remains blocked with exact missing objects |

## Tool-Design Hypotheses To Test

1. A `ResearchPostdoc` skill can prevent premature blocking by requiring attempted derivations and
   branch evidence before blocked status.
2. A `ModelAtlasMCP` or DynareMCP atlas tool can generate equation-by-equation source/status
   tables from paper/YAML/branch artifacts.
3. MathDevMCP derivation templates can admit or reject standard household, real-side, banking, and
   OBC propositions without asking the principal investigator too early.
4. ResearchAssistant page-crop packets can reduce false OCR/text-extraction anomalies in C.71,
   C.76, C.57, and Appendix A.
5. A data-semantics MCP can make final-data, static-script, raw-source parity, and likelihood
   readiness separate machine-checkable gates.

## Forbidden Shortcut

Do not run another Phase 10 writing pass and call the output better. The next improvement must
come from Phase 10a research artifacts: derivations, witnesses, tests, or precise blocked
decisions.
