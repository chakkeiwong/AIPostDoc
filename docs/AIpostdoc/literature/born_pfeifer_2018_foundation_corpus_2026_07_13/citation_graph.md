# Citation Graph

Date: 2026-07-13

Status: `BOUNDED_DEPTH1_TECHNICAL_CLOSURE_COMPLETE_WITH_IDENTITY_CAVEATS`

## Depth 0

- `BP-WP51`: Born and Pfeifer (2016), Dynare Working Paper 51. Primary
  source-led study copy for the mapping derivation and Table 2.
- `BP-ARTICLE`: Born and Pfeifer, DOI
  `10.1017/S1365100518000615`, online 2018 / print 2020. Published target.
- `BP-SUPP`: Cambridge supplementary material. Expanded algebra and welfare
  derivations.
- `BP-CORR`: Born and Pfeifer (2025), DOI
  `10.1017/S1365100525000161`. Coding correction and corrected Tables 4-6.

## Depth 1 Disposition

- Calvo (1983) and Rotemberg (1982): primitive provenance retained through
  stable metadata and the complete Born-Pfeifer derivation. Neither paper is
  treated as the source of an imported Table 2 formula.
- Erceg, Henderson, and Levin (2000): official IFDP 640 study copy inspected
  for differentiated households/labor, complete contingent-claims insurance,
  staggered wage contracts, and household-specific marginal rates of
  substitution.
- Schmitt-Grohe and Uribe (2006a): NBER Working Paper 12740 inspected for the
  direct EHL/SGU comparison and first-order slope-calibration distinction.
- Schmitt-Grohe and Uribe (2006b): ECB Working Paper 612 inspected for the
  representative-family/labor-union structure and complete nominal
  state-contingent assets.
- Sbordone (2006): official IJCB study copy inspected for the EHL-style
  differentiated-labor wage-reset recursion used by Born-Pfeifer.
- Gali (2015), Chapter 6: existing local textbook study copy inspected at
  printed pp. 173-174 and 187. Equations (18), (20), and (36) establish the
  signed price/wage Phillips curves and cross-weight cancellation comparator.

## Depth 2 Policy

Inspect only sources needed to validate an imported equation, welfare
approximation, code block, or claimed limiting case. Background empirical wage
duration papers do not enter the first reconstruction unless a calibration
claim depends on them.

## Identity Caveats

- OpenAlex associated EHL with `ifdp635.pdf`, but that file is Henderson and
  Kim, not EHL. The accepted official copy is IFDP 640.
- DOI `10.1086/ma.20.3585424` resolves to a comment, not the SGU medium-scale
  model. The correct published DOI is `10.1086/ma.20.3585431`; the inspected
  public study copy is ECB Working Paper 612.
- A guessed `FEDS.2006.11` route resolves to an unrelated credit-market paper,
  not Sbordone. The accepted copy is the official IJCB PDF.

No depth-2 source is presently required. Reopen closure only if runtime exposes
a mechanism, calibration, or result-mapping ambiguity that changes the
comparator or verdict. This closure does not certify a comprehensive literature
foundation or the welfare runtime.

The bounded technical dispositions and exact imported blocks are recorded in
`05_pi_reading_notes/citation_closure_technical_note.md`. The validated source
and rejected-identity rows are in `corpus_manifest.jsonl`.
