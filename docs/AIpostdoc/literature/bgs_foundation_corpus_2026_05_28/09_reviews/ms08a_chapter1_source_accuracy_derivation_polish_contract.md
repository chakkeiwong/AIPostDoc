# MS08A Chapter 1 Source Accuracy And Derivation Polish Contract

Date: 2026-06-03

Micro-step:

```text
MS08A_CHAPTER1_SOURCE_ACCURACY_AND_DERIVATION_POLISH
```

Target artifact:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.tex
```

Review target:

```text
chapter1_source_accuracy_and_derivation_polish_review
```

## Objective

Polish the accepted MS08 Chapter 1 against the local GK2013 source extracts and
accepted study-copy layer. This is a source-accuracy and derivational-clarity
pass, not a new thesis snapshot, not a broader BGS extension rewrite, and not
executable validation.

## Source Inputs

| input | role |
| --- | --- |
| `04_text_extracts/gertler_karadi_2013_qe_1_2_3_pdftotext.txt` | live source text for GK2013 equations and surrounding explanations |
| `08_foundation_model/canonical_study_copy/canonical_equation_sequence.md` | canonical order and source locations |
| `08_foundation_model/canonical_study_copy/annotated_source_equations.md` | hard-point reading notes |
| `08_foundation_model/canonical_study_copy/typo_and_inconsistency_log.md` | known source/extraction ambiguity controls |
| `08_foundation_model/model_reconstruction.md` | accepted mechanism reconstruction |
| `08_foundation_model/ms04_ms06_explanatory_delta_derivation_notes.md` | accepted explanatory delta units |

## Bounded Patch Targets

The pass should patch only source-backed issues found in Chapter 1, including:

- GK2013 transfer notation around `X` versus time-varying `X_t`;
- the source-specific meaning of "excess return";
- the bank SDF and marginal net-worth explanation when a small source-backed
  derivation helps the reader;
- source-order/placement of the relative spread relation if needed;
- government budget, LSAP cost, resource, asset-supply, and labor-market closure
  omissions that make the DSGE closure too thin;
- notation ambiguity around distinct private-security and bond LSAP shares.

## Reject Conditions

Claude must reject if the patch:

- invents equations not tied to GK2013 source locations or accepted substrate;
- makes the chapter less readable by dumping audit metadata into prose;
- expands BGS extension material instead of polishing Chapter 1;
- claims executable validation, posterior/likelihood work, thesis finality, or
  product capability;
- treats source extraction artifacts as economics without a notation note;
- leaves known source-backed closure gaps unaddressed.

## Non-Claims

This step may certify only local Chapter 1 source-accuracy and derivation polish.
It does not certify:

```text
thesis_progress
Snapshot_08_final
executable_validation
BGS_empirical_replication
posterior_likelihood_MCMC_HMC_authorization_or_completion
AI_PostDoc_product_capability
```
