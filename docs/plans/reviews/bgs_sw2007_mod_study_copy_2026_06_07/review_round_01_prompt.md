# Claude Review Prompt: BGS SW2007 `.mod` Study Copy

Date: 2026-06-07

You are a read-only reviewer. Do not edit files. Review the new SW2007 study-copy package for a
BGS historical-predecessor reconstruction workflow.

## Context

The active research order is:

```text
historical/predecessor forensic work
-> closest executable/source baseline
-> predecessor derivations
-> controlled BGS deltas
-> candidate worlds only where predecessor+BGS mapping breaks
-> runtime/debugging only after candidate model exists
```

The user explicitly objected to pydsge/runtime debugging before a candidate BGS model exists. The
current task is therefore not a runtime validation and not a thesis/PDF task.

## Files To Review

Package root:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/
```

New study-copy directory:

```text
sw2007_mod_study_copy/
  README.md
  sw2007_mod_equation_sequence.md
  sw2007_mod_variable_notation_map.md
  sw2007_mod_to_bgs_macro_alignment.md
  sw2007_mod_header_discrepancy_log.md
  sw2007_mod_study_copy_verdict.md
```

Parent files patched:

```text
README.md
bgs_borrowed_model_lineage_matrix.md
bgs_delta_contract_from_baseline.md
predecessor_derivation_workplan.md
```

Source/code witnesses to spot-check:

```text
03_code_and_replication_sources/sw2007_pfeifer_dsge_mod/Smets_Wouters_2007_45.mod
03_code_and_replication_sources/bgs_rnk_exo.yaml
05_pi_reading_notes/sw2007_ecbwp722_pi_reading_note.md
04_text_extracts/smets_wouters_2007_ecbwp722_pdftotext.txt
```

## Review Questions

1. Does the package correctly keep SW2007 as the macro-backbone executable witness while preserving
   GK2013/GK2011 as the bank/QE graft requirement?
2. Does it avoid promoting BGS YAML to conceptual baseline or model truth?
3. Are the SW `.mod` equation-line anchors and BGS YAML target-line anchors plausible enough for a
   local study-copy pass?
4. Are the SW header discrepancy warnings, especially risk-premium scaling and equation (8), carried
   forward with the right non-claims?
5. Are there stale blockers, false claims, invalid IDs, or plan contradictions that should block
   acceptance?

## Required Verdict Format

Start with exactly one top-level verdict line:

```text
VERDICT: ACCEPT
```

or

```text
VERDICT: REJECT
```

Then include:

```text
blocking_issues:
- ...

non_blocking_issues:
- ...

non_claim_audit:
- ...

next_step_assessment:
- ...
```

Acceptance scope is narrow:

```text
SW2007_MOD_STUDY_COPY_ACCEPTED_AS_LOCAL_MACRO_BACKBONE_SUBSTRATE_ONLY
```

Acceptance must not certify:

```text
NO_SINGLETON_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_DYNARE_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS_OR_NEW_PDF
```
