# Baxter-King P5 Independent Scientific Review Bundle

## Role

Act as an independent, read-only scientific reviewer. Do not edit files, run
the runtime harness, authorize execution, or infer product/universal claims.
Codex is producer/supervisor. Your review is fresh-context same-provider
evidence, not provider-external review; local identity fields alone do not
prove independence.

Return exactly one terminal line: `VERDICT: AGREE` or `VERDICT: REVISE`.
Before it, give concise findings with exact file/source anchors. `AGREE` means
no material error remains in the narrow operator-reconstruction contract, not
that the empirical paper has been replicated.

## Objective

Review whether the proposed source-specific recipe correctly reconstructs the
constrained finite Baxter-King band-pass operator for `low=6`, `high=32`,
`K=12`, fairly compares it with the frozen Statsmodels 0.14.6 implementation,
uses defensible predeclared vetoes/tolerance, and preserves the empirical and
claim boundaries.

## Exact Artifacts

Corpus root:
`docs/AIpostdoc/literature/baxter_king_1999_audit_p5_foundation_corpus_2026_07_17`

Inspect:

- `00_seed_papers/baxter_king_nber_w5022.pdf`: printed pages 3-9 (PDF ordinal
  pages 4-10), especially equations (1), (6), (8), (9), Sections 2.4-2.6;
- `03_code_and_replication_sources/statsmodels_bk_filter_v0_14_6.py`: weight
  construction, mean subtraction, valid convolution;
- `05_pi_reading_notes/technical_reading.md`;
- `07_derivation_notes/filter_derivation.md`;
- `06_equation_inventory/equations.json`;
- `06_equation_inventory/notation.json`;
- `06_equation_inventory/assumptions.json`;
- `08_foundation_model/implementation_alignment.json`;
- `08_foundation_model/targets.json`;
- `08_foundation_model/run_baxter_king_operator.py` by static inspection only;
- `audit_recipe.json`;
- plan section `P5 Frozen Pilot Addendum` in
  `docs/plans/audit_replicate_milestone19_reviewed_recipe_l3_closure_2026_07_17.md`.

Bound source hashes:

- paper PDF: `030e96c328c6d9ecff36a966db4bfec044a0b4f4fa05d8edfdbf447254d4cfba`;
- Statsmodels comparator: `39c9476316b43d499f4a240ab35f27b68bd1f221729ed060d9579a8f63a38c9b`;
- recipe semantic SHA-256 after R2 documentation repair: `0f7eaeaa74942aa7096f860ca22420cb4b01cff5c602456cfee454874aaf36f0`.

## Evidence Contract

Question: can the reviewed controller reconstruct and execute the
source-described constrained filter operator on deterministic input?

Baseline: the unconstrained finite truncation without the paper's frequency-
zero adjustment.

Primary checks: impulse-identified full-weight and signal-output agreement with
frozen maintained code; zero total weight; constant annihilation; additivity;
homogeneity; valid output length. Hard environment
vetoes bind Statsmodels version/source and parameters. Tolerance is `1e-12`.
No same-object empirical target is declared; the expected controller outcome
is `partial_replication`, not `exact_replication`.

## Review Questions

1. Does the derivation faithfully follow the source equations and constraint?
2. Is the harness an independent formula implementation rather than merely a
   second call to copied comparator code?
3. Do the frozen checks distinguish mathematical/operator failure from
   environment drift and explanatory diagnostics?
4. Is `1e-12` defensible for the deterministic double-precision operations?
5. Are `low=6`, `high=32`, `K=12` represented as source application defaults,
   not universal optima?
6. Do target, report, and nonclaim boundaries forbid empirical-table,
   superiority, exact-replication, and universal claims?
7. Is any material source, formula, dependency, fairness, or execution defect
   missing from the contract?

## R1 Repair Scope

R1 found four material defects. The repair (1) puts both candidate scores on
the same maximum full-weight error metric, (2) identifies all 25 weights using
an impulse through the public comparator API, (3) adds and derives the source's
explicit constrained band-pass equation (9) with printed/PDF page distinction,
and (4) tests additivity as well as homogeneity. Review these repaired spans and
confirm whether each R1 finding is resolved without changing the question or
`1e-12` tolerance.

## Forbidden Conclusions

Do not certify empirical-table replication, exact replication, a universally
optimal `K`, filter superiority, scientific truth, universal controller
ability, product readiness, or runtime authority.
