# D194 Committee Report Refresh After Corrected Synthetic Replay Phase Result

Date: 2026-06-29

Verdict: `REPORT_REFRESH_COMPILED_SYNTHETIC_BLOCKER_RECLASSIFIED_STILL_OPEN`

D194 refreshed the committee-facing monograph after D191-D193. The report now
explains that the original intermediate-amplitude synthetic recovery crisis was
partly caused by a generator truth-mapping bug: pydsge shock names such as
`e_i`, `e_r`, and `e_z` were looked up directly in a parameter list whose shock
standard deviations are named `sig_i`, `sig_r`, and `sig_z`, causing fallback
unit shock sigmas before the amplitude scale.

The report also explains the corrected experiment. D192 regenerated three
finite no-flag corrected synthetic samples with an explicit shock-to-parameter
map. D193 replayed the corrected truth and local-best points in Dynare and
confirmed the same likelihood-improvement signs seen in pydsge, with worst
same-object likelihood residual below `4.4e-05` log units. Therefore the live
synthetic blocker is no longer a pydsge-only artifact or the old
misdeclared-DGP crisis. It is a corrected-DGP recovery or identification
blocker.

Compiled PDF:

```text
docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.pdf
```

Build result: `latexmk -pdf` succeeded; PDF has 209 pages.

Focused text checks confirm that the PDF text contains the corrected
shock-to-parameter map, fallback unit-sigma explanation, corrected-DGP replay
language, and the statement that known-truth recovery remains unproven.

Nonclaims: this is not committee submission readiness, publication-grade
synthetic recovery, posterior validity, final BGS truth, or a paper-error claim.
