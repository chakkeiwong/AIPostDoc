# Born-Pfeifer Wage Phillips Curve Pilot Corpus

Created: 2026-07-13

Status: `TABLE2_RECONSTRUCTION_ACCEPTED_COMPOSITE_DEFINITION_CONFLICT_EXPOSED_NO_RUNTIME`

Primary target: Benjamin Born and Johannes Pfeifer, "The New Keynesian Wage
Phillips Curve: Calvo vs. Rotemberg," online 2018 and printed in
*Macroeconomic Dynamics* 24(5), 2020, pp. 1017-1041.

Primary study copy: Dynare Working Paper 51 (2016). It contains the model,
first-order equivalence derivation, and Table 2 mapping exercise. The 2018
Cambridge supplement supplies expanded derivations and welfare material. The
2025 corrigendum supplies its two composite-target definitions and revised
Tables 4-6. Gali (2015), Chapter 6, is the mathematical comparator for the
composite-inflation cancellation claim.

## Scientific Questions

1. Can equations (2.22), (2.23), and (3.7) be independently reconstructed and
   matched to all Table 2 cells and the dedicated author code?
2. Which source-defined composite target has the wage-gap cancellation
   property in Gali equations (18), (20), and (36)?
3. Subject to a later runtime plan and explicit permission, which Table 4
   cells are produced by the `Gali cross-weight` and
   `corrigendum/current same-slope` definitions under otherwise identical
   code and environment?

## Source Roles

- `00_seed_papers/`: immutable working paper, supplement, corrigendum, and
  metadata/access records. The file named `born_pfeifer_2018_published_article.pdf`
  is HTML and is access evidence only.
- `02_citation_closure/`: technically inspected depth-1 sources plus retained
  rejected identities.
- `03_code_and_replication_sources/wage_pc/`: author code for the Table 2
  mapping, pinned to commit `a2307960...`.
- `03_code_and_replication_sources/DSGE_mod_current/`: current upstream welfare
  code with the corrigendum same-slope target, pinned to `26c21f79...`.
- `03_code_and_replication_sources/DSGE_mod_pre_correction/`: historical
  welfare model with the Gali cross-weight target, pinned to `05a8f0aa...`.
- `04_text_extracts/`: searchable layout extracts; source PDFs remain the
  citation authority.
- `05_pi_reading_notes/` through `08_foundation_model/`: source reading,
  equation/default/derivation ledgers, independent implementation, and runs.

## Accepted Table 2 Result

The independent standard-library Python implementation:

- reproduces all 28 Table 2 cells at printed two-decimal precision;
- matches Calvo and Rotemberg slopes with maximum residual
  `1.734723475976807e-18`;
- identifies `alpha=1/3` as the branch used by the printed table and code;
- retains literal `alpha=0.3` as a nonmatching branch; and
- does not invoke MATLAB, Octave, Dynare, or retrieved author code.

The original result remains byte-identical under
`08_foundation_model/runs/table2_independent_mapping_2026_07_13/full/`.
The v2 definition audit is separate under
`08_foundation_model/runs/table2_mapping_v2_definition_audit_2026_07_13/full/`.

## Composite-Definition Finding

The 2025 corrigendum and current code put weights
`lambda_p/(lambda_p+lambda_w)` and `lambda_w/(lambda_p+lambda_w)` on price
and wage inflation. The historical/pre-fix code instead uses Gali's
cross-weights.

Direct derivation from Gali equations (18) and (20) shows:

```text
Gali cross-weight wage-gap residual = 0
corrigendum/current same-slope residual = lambda_p - lambda_w.
```

Under the pinned calibration, the numerical residuals are
`-4.336808689942018e-19` and `0.017805851063829793`. Thus the current code
matches the corrigendum, while the historical code matches Gali equation
(36). Source alignment and mathematical cancellation are separate claims.

This is not a verdict that the corrigendum is wrong. The published article PDF
was not durably captured, the nonlinear welfare justification is incomplete,
and no retrieved code has run.

## Manifest Contract

`corpus_manifest.jsonl` contains 16 validated rows:

- 11 `accepted_input` rows;
- two `access_record_only` rows; and
- three `rejected_identity` rows.

Only `accepted_input` rows carry scientific evidence. Access pages, wrong
papers, and wrong DOI records cannot silently re-enter the evidence tree.

## Next Frontier

Complete one material review of the static result and then stop at a separate
Tier C decision for the two-definition Table 4 runtime. The fair runtime graph
contains 16 composite cases plus predeclared price/wage invariant controls.

## Nonclaims

The corpus does not establish exact replication, Table 4 reproduction,
Dynare compatibility, welfare validity, a final corrigendum-error verdict,
universality, product readiness, or permission to execute retrieved code. The
paper, corrigendum, textbook, and author code are evidence witnesses, not
oracles.

