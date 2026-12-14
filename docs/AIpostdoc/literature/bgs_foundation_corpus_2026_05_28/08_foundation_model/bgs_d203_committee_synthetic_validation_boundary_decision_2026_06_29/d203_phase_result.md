# D203 Phase Result: Committee Synthetic Validation Boundary Decision

Verdict: `D203_SYNTHETIC_LOW_AMPLITUDE_CODE_BRIDGE_PASS_BUT_COMMITTEE_VALIDATION_OPEN`

D203 accepts a narrowed synthetic-validation boundary. pydsge and Dynare agree on the tested same-object synthetic likelihoods, and D198 repairs the low-amplitude declared-truth scale so the previous D196-D197 recovery pressure no longer defeats the scale-consistent truth. However, the accepted synthetic paths are scale-0.15 stability paths; scale 0.2 and larger attempts fail in the current simulator ladder. Therefore the independent synthetic-data blocker remains open for committee submission until a reviewed full-amplitude or accepted-amplitude validation protocol is adopted.

Decision memo: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d203_committee_synthetic_validation_boundary_decision_2026_06_29/committee_synthetic_validation_boundary_decision.md`.
Decision matrix: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d203_committee_synthetic_validation_boundary_decision_2026_06_29/run/d203_synthetic_validation_boundary_decision_matrix.tsv`.

Nonclaims:
- no publication-grade synthetic recovery
- no posterior/MCMC validity
- no committee readiness
- no final BGS truth
- no source YAML/data/model edits

Next nodes:
- integrate D203 as the committee-facing synthetic validation boundary
- define a reviewed full-amplitude or accepted-amplitude known-truth protocol before claiming synthetic validation closure
- do not treat pydsge-Dynare synthetic likelihood parity as posterior validity
