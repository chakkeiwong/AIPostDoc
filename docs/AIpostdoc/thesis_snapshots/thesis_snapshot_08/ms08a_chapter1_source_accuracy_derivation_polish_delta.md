# MS08A Chapter 1 Source Accuracy And Derivation Polish Delta

Date: 2026-06-03

Micro-step:

```text
MS08A_CHAPTER1_SOURCE_ACCURACY_AND_DERIVATION_POLISH
```

Target:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.tex
```

## Source Inspection Basis

The patch was checked against:

```text
04_text_extracts/gertler_karadi_2013_qe_1_2_3_pdftotext.txt
/tmp/gk2013_layout_check.txt generated from pdftotext -layout
08_foundation_model/canonical_study_copy/canonical_equation_sequence.md
08_foundation_model/canonical_study_copy/annotated_source_equations.md
08_foundation_model/canonical_study_copy/typo_and_inconsistency_log.md
08_foundation_model/model_reconstruction.md
```

## Material Delta

- Restored the GK2013 benchmark transfer notation in Chapter 1 from `X_t` to
  source-style `X`, with a reader-facing note that a time-varying entry transfer
  would need to be introduced explicitly.
- Added the GK2013 footnote nuance that the paper's "excess return" is a
  constrained-intermediation discounted-return wedge relative to frictionless
  valuation, not merely a standard frictionless risk premium.
- Moved the relative spread relation to the central-bank purchase section,
  matching GK2013's exposition around eq. (22) after the purchase-effect
  inequality.
- Added source-backed fiscal/central-bank budget closure from GK2013 eq. (38).
- Added the LSAP resource-cost term `\Phi_t` and source-style labor-market
  clearing condition from GK2013 eqs. (42) and (45).
- Kept distinct private-security and bond LSAP purchase shares, with a note that
  the source/extract is visually ambiguous and the policy experiment requires
  distinct shares.

## Build And Render Evidence

Build command:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error thesis_snapshot_08.tex
```

Build result:

```text
exit code 0
PDF: 13 pages, 217383 bytes
rendered text: 830 lines
```

Warnings:

```text
Only duplicate frontmatter/mainmatter page-anchor warning observed.
No undefined-reference, fatal, emergency, overfull-box, or underfull-box warning
was found in the final logged build scan.
```

Rendered contamination scan:

```text
No rendered hits for: AI-PostDoc, controller, governance, Snapshot, snapshot,
YAML, source_id, foundation_equation_id, code_alignment, pydsge, MCMC, HMC.
```

Post-review caution repair:

```text
Claude accepted round 2 and noted one non-blocking caution about the phrase
"regardless of which asset the central bank purchases." The phrase was softened
to "holding fixed the source relation between the two bank spread conditions,"
then the PDF was rebuilt and rendered successfully.
```

## Non-Claims

This delta does not certify:

```text
thesis_progress
Snapshot_08_final
final_thesis_readiness
executable_validation
BGS_empirical_replication
posterior_likelihood_MCMC_HMC_authorization_or_completion
AI_PostDoc_product_capability
```
