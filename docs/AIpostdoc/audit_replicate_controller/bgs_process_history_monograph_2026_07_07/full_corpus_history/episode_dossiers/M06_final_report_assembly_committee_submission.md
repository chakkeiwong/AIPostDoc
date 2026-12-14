# M06 Final Report Assembly And Committee-Submission Lane

Dossier status: `batch1_dossier`

Macro episode: `M06`

## Objective

Explain how the project moved from candidate reports to a restricted
committee-submission posture without claiming final full-BGS replication.

## Starting Belief

Once runnable restricted candidates existed, it was tempting to assemble a
final report. The better belief was that a report could close only the claims
that the code, derivations, posterior diagnostics, synthetic checks, OBC
boundary, and appendix reconstructions actually supported.

## Key Artifacts Inspected

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d63_final_candidate_mechanics_and_report_2026_06_22/senior_pi_readout_d63.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d134_refreshed_final_b16_report_and_package_validation_2026_06_28/d134_phase_close_record.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d429_final_replication_gap_closure_2026_07_05/senior_pi_readout_d429.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d143_committee_submission_empirical_gate_2026_06_29/senior_pi_readout_d143.md`
- `docs/plans/bgs_d445_phase_03_final_review_result_2026_07_06.md`

## What Happened

D63 gave the first coherent package-local Dynare candidate with finite/PD mode
and bounded short-MH mechanics. It activated `phi_y` and `LEV` while fixing
several source-calibrated restrictions, including `lamb_cbl`, `pac`, and
`theta`. It was a candidate family, not a final model.

D143 showed that a restricted B16 posterior table was defensible, but broader
Dynare matching, independent counterfactual generation, synthetic correctness,
active `lamb_cbl`, and the committee report were still blocked. It explicitly
said not to send the report to a committee yet.

D134 validated a refreshed B16 report package with limits. D429 later carried
the runbook through Phase 10 and ended as a restricted active-lambda forensic
committee submission with explicit nonclaims. D445 then added a reader-facing
final closure section that separated positive claims, best-available
reconstructions, accepted approximation evidence, true blockers, and explicit
nonclaims.

## Result

The report lane closed as a restricted committee-submission posture, not as a
final full-BGS replication. The project had a senior-PI-readable package that
explained what was established and what remained blocked.

## Failure Or Success Mechanism

The success mechanism was claim-level assembly. The report became useful when
it stopped trying to make one global verdict do all the work and instead
classified each component at its proper evidence level.

The failure mechanism was premature finality. Several earlier artifacts were
valid local reports but not committee-ready because counterfactuals,
synthetic checks, appendix lanes, or active-liquidity issues were unresolved.

## Lesson Recorded

Final report assembly is a scientific classification task. A report can be
excellent even when it says "not fully replicated," provided it states which
restricted object is supported, which objects are reconstructed, which
approximations are accepted, and which claims remain nonclaims.

## Later Obedience Or Violation

D446/D447 obeyed this lesson by keeping final full-BGS recovery, exact OBC,
publication-grade posterior convergence, and exact Appendix I-L replication
as nonclaims. Earlier draft cycles violated it when they treated report
existence or PDF build as committee readiness.

## Claims Not Made

- This dossier does not claim final full-BGS replication.
- It does not claim committee acceptance.
- It does not claim publication-grade posterior convergence.
- It does not claim exact structural OBC or Appendix I-L replication.
