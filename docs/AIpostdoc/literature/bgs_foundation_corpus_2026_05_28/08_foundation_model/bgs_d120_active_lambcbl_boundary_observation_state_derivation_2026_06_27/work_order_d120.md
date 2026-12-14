# D120 Supervised Timed Worker Work Order

Date: 2026-06-27

Work order ID: `D120_ACTIVE_LAMBCBL_BOUNDARY_OBSERVATION_STATE_DERIVATION`

Supervisor: Codex

Worker: source/derivation inspection lane

## Objective

Advance the full-BGS blocker side of the project by deriving whether active
`lamb_cbl` can be repaired through a source-backed boundary-aware treatment or
through a revised CBL observation/state contract.

## Allowed Work

- Package-local source/code/derivation notes, hypothesis node cards, evidence
  matrices, and close records.
- Read-only inspection of BGS paper extracts, local YAML/code copies, and prior
  D89/D115/D118 artifacts.
- Bounded deterministic algebra/source-audit scripts if needed.

## Forbidden Work

- Source YAML/data/model edits.
- Branch deletion or destructive cleanup.
- Blind optimizer/sampler branching.
- Unbounded posterior/MCMC.
- Shock extraction or counterfactuals.
- Final active-54, active-`lamb_cbl`, QE/CBL headline, or unique BGS truth
  claims unless separate final gates pass.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is there a source/code/math-backed active-`lamb_cbl` repair hypothesis that can legitimately nominate a later bounded runtime branch? |
| baseline/comparator | D118 lane split, D115 profiles, D89 CBL observation-state audit, BGS paper equation (6)/Appendix C.71/low-estimate and robustness-exclusion passages, and YAML CBL rows. |
| primary criterion | Source-backed hypothesis classification, not runtime success. |
| veto diagnostics | source-free redesign, source edits, treating boundary evidence as economic zero proof, or treating D120 as posterior validity. |
| preserving artifact | this D120 package directory |

## Close Requirements

D120 close must include a source/code anchor table, hypothesis classifications,
exact nonclaims, and a next-frontier decision. It must not call a derivation
package overall project completion.
