# BGS D180 Synthetic Recovery Gap Decomposition Plan

Date: 2026-06-29

## Objective

Convert the D177-D179 synthetic evidence into a committee-readable diagnosis:
does the recovery gap mostly scale with sample length, or does the longer
sample make the local recovery geometry qualitatively worse?

## Entry Evidence

- D177: two 186-observation finite nonzero synthetic samples have local
  best-minus-true posterior gaps about `36.97` and `36.00` log units.
- D178: two 372-observation samples and one 744-observation sample have local
  gaps about `59.72`, `60.38`, and `117.15` log units.
- D179: the D178 longer samples pass fixed-R pydsge-Dynare likelihood parity
  to about `4.1e-05` log units, with Dynare objective-available teardown
  warnings.

## Evidence Contract

Question: How should the D177-D179 synthetic recovery blocker be described to
a committee reader?

Primary diagnostic:

- normalize best-minus-true likelihood and posterior gaps by observation count;
- compare D177 and D178 means;
- identify recurring parameter movement directions from the local-search best
  points;
- classify whether the evidence points to cross-software mismatch,
  sample-length scaling, or unresolved recovery/posterior geometry.

Pass/decision criteria:

- `gap_scales_per_observation_and_parity_passes`: per-observation gaps are
  broadly stable while total gaps rise with sample length, and D179 parity
  passes.
- `gap_worsens_per_observation`: per-observation gaps materially rise in D178.
- `decomposition_blocked`: required D177/D178/D179 rows are missing or
  inconsistent.

Veto diagnostics:

- Do not use D180 as posterior convergence or recovery evidence.
- Do not ignore the fact that D177 and D178 used slightly different coordinate
  search step ladders.
- Do not collapse the recovery blocker merely because parity passes.

Nonclaims:

- no publication-grade synthetic recovery;
- no posterior validity;
- no committee readiness;
- no final BGS truth;
- no paper-error claim.

## Planned Artifacts

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d180_synthetic_recovery_gap_decomposition_2026_06_29/run/d180_synthetic_recovery_gap_decomposition.py`
- `.../run/d180_gap_per_observation.tsv`
- `.../run/d180_parameter_direction_summary.tsv`
- `.../run/d180_synthetic_recovery_gap_decomposition_result.json`
- `.../d180_phase_result.md`
- `.../senior_pi_readout_d180.md`
- `.../d180_gap_ledger_update.md`

## Skeptical Plan Audit

Wrong-baseline risk: D177 and D178 used related but not identical local-search
step ladders. Mitigation: D180 is a descriptive decomposition only; it does
not rank recovery algorithms or promote a candidate.

Proxy-metric risk: per-observation local-search gap is not posterior recovery.
Mitigation: D180 explicitly keeps the synthetic blocker open.

Hidden-default risk: the D178 longer samples are synthetic calendar extensions,
not historical evidence. Mitigation: describe them only as likelihood-geometry
diagnostics.

Artifact-answer risk: a decomposition table alone may still be cryptic.
Mitigation: write a committee-readable classification paragraph and patch the
monograph only if the result changes the narrative.

Audit verdict: pass to execute. D180 uses existing accepted artifacts and
answers the immediate interpretive gap left by D178/D179.
