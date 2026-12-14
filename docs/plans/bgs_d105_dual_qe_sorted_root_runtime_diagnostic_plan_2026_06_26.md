# BGS D105 Dual-QE Sorted-Root Runtime Diagnostic Plan

Date: 2026-06-26

## Phase Objective

D105 follows:

```text
D104_QE_CAPITAL_ROOT_COMPANION_NODE_NOMINATED
```

The objective is to test the closest source-backed delta from D103: carry the
sorted-root wrapper from the QE bond root block to the parallel QE capital/loan
root block (`rootk1/rootk2 -> rho_qe_k1/rho_qe_k2`) on the unchanged D75-D
pydsge model.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does sorting both QE AR(2) root pairs improve the residual runtime surface relative to D103 sorted bond roots only? |
| baseline/comparator | D103 sorted-root run on bond roots only. |
| primary criterion | finite backend, nonzero movement, and improvement in capital-QE root diagnostics (`rootk2`, `rho_qe_k1`, `rho_qe_k2`) without materially worsening global max R-hat. |
| veto diagnostics | missing finite starts, nonfinite log probs, no movement, invalid root domain, or global diagnostics materially worse than D103. |
| explanatory diagnostics | root-pair R-hats, accepted moves, D94/D103/D105 deltas, residual top blocker table. |
| not concluded | no posterior convergence, no posterior validity, no final BGS truth, no source/model edit. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d105_dual_qe_sorted_root_runtime_diagnostic_2026_06_26/` |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| chasing a smaller node while `sig_i` is largest | PASS WITH LIMIT: this is the closest delta from D103; if it fails, fallback is investment/nominal-policy audit. |
| confusing coordinate repair with posterior success | PASS: D105 is mechanics-only and keeps nonclaims. |
| hidden model edits | PASS: wrapper only; unchanged source YAML/data/model inputs. |
| blind sampler lengthening | PASS: same bounded size as D103, targeted coordinate change only. |

Audit verdict:

```text
D105_PLAN_AUDITED_DUAL_QE_SORTED_ROOT_ONLY
```

## Close Conditions

```text
D105_DUAL_QE_SORTED_ROOT_IMPROVES_SURFACE
D105_DUAL_QE_SORTED_ROOT_NOT_SUPPORTED_MOVE_TO_INVESTMENT_NOMINAL
D105_RUNTIME_BLOCKED_WITH_EXACT_REASON
```

Any close condition is a phase close only, not overall BGS completion.
