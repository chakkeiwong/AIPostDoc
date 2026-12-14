# BGS D176 Committee Report Integration After Synthetic And OBC Plan

Date: 2026-06-29

## Objective

Update the human-readable BGS derivation monograph after the D171-D175 evidence so that a senior PI or committee reader can understand the current scientific state without reading the artifact ledger first.

This is a report-integration phase, not a committee-submission certification phase.

## Entry Evidence

- Current reader-facing source: `docs/AIpostdoc/thesis_snapshots/bgs_d168_human_monograph_after_q_vector_timing_audit_2026_06_29/bgs_human_derivation_monograph_d168.tex`.
- D171 found the large synthetic likelihood residual came from a measurement-covariance object mismatch, not from the synthetic data window or D132-vs-D139A setup mismatch.
- D172 fixed pydsge synthetic evaluation to use the D139A/Dynare measurement covariance and reduced the zero-shock synthetic likelihood residual from about `291.9455` log units to about `4.96e-05`.
- D173 found nonzero-shock pydsge-Dynare fixed-measurement-covariance likelihood residuals of about `3.06e-05` and `5.82e-06` on two finite scale-0.1 synthetic paths, while leaving publication-grade synthetic recovery/posterior validation open.
- D174 found that all official-mask full-path flagged OBC events remain without exact candidates: `164/164` full-path flag events and `145/145` official-mask flag events have zero exact candidates.
- D175 names six committee blockers: full-path exact OBC comparator, official effect-size validation, final candidate model decision, publication-grade posterior evidence, independent regeneration pipeline, and independent synthetic/known-truth validation.

## Evidence Contract

Question: Can the current human-readable monograph be updated so that it accurately reflects the D171-D175 scientific state and the independent synthetic-data blocker, without making a false committee-ready claim?

Baseline/comparator: D168 monograph PDF and TeX.

Pass criteria:

- A new D176 TeX source and compiled PDF exist.
- The preface and numerical-evidence chapter no longer state that known-truth synthetic evidence is simply missing; they explain the D171-D173 narrowed state.
- The official-mask OBC section reflects the D174 full-path exactness boundary.
- The committee-readiness section names the current six blockers in human-readable prose.
- The report avoids treating artifact IDs, package-local labels, or governance records as reader-facing argument.
- The result says explicitly that the report is not yet committee-ready.

Veto diagnostics:

- PDF does not compile.
- PDF text still contains stale claims that no synthetic known-truth test exists at all.
- PDF text claims committee readiness, final BGS truth, publication-grade posterior validity, exact structural official-mask effect-size validation, or paper-error accusation.
- The main body is artifact-led rather than science-led.

Explanatory diagnostics:

- Page count and source line delta.
- Focused text searches for stale and overclaim language.
- A local common-sense read of the repaired sections.

Nonclaims:

- D176 does not close publication-grade synthetic recovery.
- D176 does not provide final posterior convergence.
- D176 does not validate official QE/CBL effect sizes as exact structural OBC effects.
- D176 does not settle the final BGS candidate model.
- D176 does not certify independent regeneration from model, data, posterior objects, shocks, and policy masks.
- D176 does not accuse the published paper of being wrong.

Artifact locations:

- `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.tex`
- `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.pdf`
- `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/d176_phase_result.md`
- `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/senior_pi_readout_d176.md`

## Skeptical Plan Audit

Wrong-baseline risk: The source must be the D168 human monograph, not a short evidence dossier. Mitigation: copy and patch D168.

Proxy-metric risk: A compiled PDF and larger page count are not evidence of committee readiness. Mitigation: pass criteria require specific body changes and explicit nonclaims.

Hidden-assumption risk: D172/D173 likelihood parity could be misread as known-truth recovery. Mitigation: the report must separate likelihood-object parity from recovery/posterior validation.

OBC overclaim risk: D174 internal timing consistency could be misread as effect-size validation. Mitigation: the report must state that exact official-mask structural effect-size validation remains blocked.

Artifact-language risk: The prior reports often drift into package IDs and run labels. Mitigation: reader-facing prose must lead with scientific facts; artifact IDs may appear only as evidence anchors.

Stale-context risk: D168 contains pre-D171 synthetic language and pre-D174 OBC language. Mitigation: focused searches after build must check those sections.

Audit verdict: pass to execute after plan creation. The planned artifacts answer the immediate question: update the human-readable report to reflect the current blocked-but-narrowed committee state.
