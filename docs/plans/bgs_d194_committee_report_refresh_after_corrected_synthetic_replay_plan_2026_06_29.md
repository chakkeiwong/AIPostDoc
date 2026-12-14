# BGS D194 Committee Report Refresh After Corrected Synthetic Replay Plan

Date: 2026-06-29

## Objective

D194 integrates D191-D193 into the committee-facing BGS monograph and blocker
ledger. The aim is not to create another artifact list. The aim is to make the
reader-facing report accurately explain the corrected synthetic-data evidence:
D183-D190 used a misdeclared synthetic DGP because shock names were not mapped
to their `sig_*` parameters; D192 regenerated corrected synthetic samples; D193
confirmed in Dynare that the corrected samples still have a smaller but real
local recovery gap.

## Skeptical Plan Audit

Wrong-baseline risk: retaining the old text would tell the committee that the
problem was not an amplitude-labeling or truth-bookkeeping issue, even though
D191 found a real shock-sigma mapping bug. The refresh must distinguish the
failed D187 `0.15 * sig_*` hypothesis from the D191 unit-sigma fallback bug.

Proxy-metric risk: D193 parity is not publication-grade synthetic validation.
It only shows that the corrected-DGP recovery gap is cross-implementation under
the fixed measurement-covariance contract. The committee blocker remains open.

Artifact-answer risk: a new PDF without body changes would be fake progress.
The TeX body must change in the synthetic evidence narrative and in the final
committee blocker list, then the PDF must be rebuilt and text-extracted.

Audit verdict: pass for bounded report refresh and compile. This plan does not
authorize posterior/MCMC, source YAML/data/model edits, or final committee-ready
claims.

## Evidence Contract

Question: Can the committee-facing report accurately describe the live
synthetic-data blocker after D191-D193?

Baseline or comparator: the current D176 monograph text, which reflects D183-D190
but not the corrected-DGP D191-D193 evidence.

Primary pass criterion: the rebuilt PDF explains, in human-readable language,
the D191 mapping bug, D192 corrected regeneration, D193 Dynare replay, and the
remaining nonclaim that known-truth recovery is still open.

Veto diagnostics:

- TeX body not materially changed in the synthetic narrative;
- old stale claim remains that the synthetic issue is not a truth-bookkeeping
  issue without the D191 qualification;
- PDF compile fails;
- text extraction shows D191-D193 content missing;
- report claims committee readiness or publication-grade recovery.

Explanatory diagnostics:

- page count and compile warnings;
- exact artifact paths.

Nonclaims:

- no committee submission readiness;
- no publication-grade synthetic recovery;
- no posterior validity;
- no final BGS truth;
- no paper-error claim.

## Execution Steps

1. Patch the master plan with the executed D193 verdict and D194 report-refresh
   frontier.
2. Patch the monograph preface, synthetic evidence section, and final blocker
   list.
3. Compile the PDF and regenerate the text dump.
4. Run focused text checks for the D191-D193 terms and forbidden overclaims.
5. Stage the new plan/package/report evidence.

## Stop Conditions

Stop on TeX compile failure that cannot be locally repaired, missing D191-D193
evidence artifacts, or a scientific claim boundary requiring senior-PI judgment.
