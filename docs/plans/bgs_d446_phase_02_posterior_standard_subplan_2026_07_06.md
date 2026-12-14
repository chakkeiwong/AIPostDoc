# D446 Phase 02 Subplan: Posterior Standard

## Phase Objective

Close or true-block the posterior standard gap for the surface selected or
scoped by Phase 01.

## Entry Conditions

- Phase 01 has named the posterior target surface or documented that only the
  restricted surface can be used.
- Posterior diagnostics must not be transferred across surfaces.

## Required Artifacts

- `d446_phase02_posterior_target_manifest.md`
- `d446_phase02_existing_sampler_audit.tsv`
- `d446_phase02_posterior_protocol_or_ridge_standard.md`
- `d446_phase02_posterior_result_or_blocker.md`
- Runtime logs and structured diagnostics if chains or posterior pilots run.

## Required Checks/Tests/Reviews

- Audit current sampler evidence against the selected surface.
- Choose one target before runtime: full convergence, bounded posterior
  diagnostic, or ridge-aware posterior-functional standard.
- Run only bounded pilots before any longer chain.
- Compute or record R-hat, ESS/IAT where meaningful, acceptance, split-chain
  stability, posterior intervals, and ridge diagnostics.
- Review the posterior verdict with Claude or Codex fallback.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | What posterior claim is justified for the selected surface? |
| Baseline/comparator | Captured author sampler, D258/D289 posterior diagnostics, selected Phase 01 surface, and D445 nonclaims. |
| Primary pass criterion | A reviewed posterior claim level is supported by diagnostics, or a true blocker certificate explains why publication-grade convergence is unavailable and what standard would be needed. |
| Veto diagnostics | Surface mismatch, adverse convergence treated as pass, ridge ignored, short chains promoted to publication grade, author-output table reproduction treated as independent posterior convergence. |
| Explanatory diagnostics | Acceptance, R-hat, ESS/IAT, split-chain statistics, posterior-functional stability, ridge profile. |
| Not concluded | Full BGS replication, surface authority not selected in Phase 01, exact OBC validation, Appendix I--L exact replication. |
| Artifact | Posterior protocol/result/blocker. |

## Forbidden Claims/Actions

- No unbounded posterior/MCMC.
- No changing convergence criteria after seeing results.
- No posterior claim for a surface not named by Phase 01.

## Exact Next-Phase Handoff Conditions

Phase 03 may start once the posterior target surface and posterior claim level
are recorded, even if Phase 02 true-blocks publication-grade convergence.

## Stop Conditions

Stop only if posterior work requires runtime beyond the approved budget,
package/environment installation, private data, or a change in scientific claim
standard requiring senior-PI approval.
