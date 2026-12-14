# Born-Pfeifer Table 2 Result And Table 4 Runtime Review Bundle

Date: 2026-07-13

Review name: `audit-replicate-born-pfeifer-table2-table4-runtime-r1`

Supervisor/executor: Codex

Intended external reviewer: Claude Opus, max effort, read-only

Actual reviewer: independent local Codex agent, read-only

## Role Boundary

Claude must not edit files, run mutating commands, launch agents, invoke
MATLAB/Octave/Dynare models, or approve a runtime, scientific-claim, product,
publication, or human boundary. This is one material scientific/design review
under the relaxed academic governance profile, not a convergence loop.

## Objective

Decide whether the signed composite-definition derivation, the completed Table
2 result, and the proposed two-definition Table 4 runtime contract contain a
material mathematical, numerical, baseline, attribution, or claim-boundary
defect that must be repaired before implementation and runtime authorization.

## Bounded Spans To Inspect

Inspect only these local spans; do not read whole files or the whole repo:

- `docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/07_derivation_notes/composite_target_correction_alignment.md:1-144`
- `docs/AIpostdoc/results/audit_replicate_second_paper_born_pfeifer_technical_reading_and_alignment_2026_07_13.md:11-97`
- `docs/AIpostdoc/results/audit_replicate_second_paper_born_pfeifer_technical_reading_and_alignment_2026_07_13.md:154-228`
- `docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/generated_reference/test_born_pfeifer_table2_mapping.py:98-165`
- `docs/plans/audit_replicate_second_paper_born_pfeifer_two_definition_table4_runtime_2026_07_13.md:11-187`
- `docs/plans/audit_replicate_second_paper_born_pfeifer_two_definition_table4_runtime_2026_07_13.md:189-285`
- `docs/plans/audit_replicate_second_paper_born_pfeifer_two_definition_table4_runtime_2026_07_13.md:320-359`
- source anchors only: corrigendum extract
  `04_text_extracts/born_pfeifer_2025_corrigendum_layout.txt:21-39` and
  `:63-93`; current model
  `03_code_and_replication_sources/DSGE_mod_current/Born_Pfeifer_2018_welfare.mod:317-337`
  and `:596-655`; welfare helpers
  `get_consumption_equivalent_unconditional_welfare.m:24-48` and
  `get_consumption_equivalent_conditional_welfare.m:24-56`.

Do not inspect the inaccessible `.pdf`-named published-article file; it is an
HTML access page and is not equation evidence.

## Pinned Facts To Cross-Check

- Table 2: 28/28 printed cells match; maximum identity residual
  `1.734723475976807e-18`.
- `lambda_p=0.02145833333333334` and
  `lambda_w=0.003652482269503547`.
- Gali cross-weight residual: `-4.336808689942018e-19`.
- same-slope residual: `0.017805851063829793 = lambda_p-lambda_w`.
- current model SHA-256:
  `be99a5d117a63b359aef241f6aa375e4460c3e0a42eb6f1308c3e42ebe94c297`.
- no retrieved or generated `.m`/`.mod` model has been executed in this phase.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Are the derivation/result and the proposed runtime capable of answering their narrow scientific questions without conflating source alignment, mathematical validity, and table reproduction? |
| Baseline/comparator | Same-slope current-code generated copy is the corrected Table 4 baseline; Gali cross-weight copy is a source-grounded comparator differing only at two target expressions. |
| Primary criterion | Table 2 result is internally supported, and the future same-slope runtime requires all 32 corrected composite welfare cells at printed precision after exact `display_value = 100 * raw_lambda` scaling, with solver/root/invariant vetoes clear. |
| Veto diagnostics | wrong algebra or source mapping; wrong Table 4 cell count/value mapping; unfair definition comparison; missing solution/root validity checks; generated-copy mutation leakage; price/wage controls incapable of attribution; or an unsupported scientific claim. |
| Explanatory diagnostics | runtime version, raw sub-rounding residuals, moments, warnings, and cross-weight distance from corrected Table 4. |
| Not concluded | corrigendum error, unqualified target correctness, welfare validity beyond the implementation, exact replication, author-runtime identity, universal capability, product readiness, or runtime authorization. |

## Review Questions

1. Does the Gali cross-weight derivation correctly cancel the real-wage-gap
   terms, and does the same-slope residual correctly reduce to
   `lambda_p-lambda_w`?
2. Is any Table 2 conclusion stronger than the tests and printed-precision
   evidence support?
3. Are the 16 composite invocations and 32 same-slope target cells the correct
   experiment graph for the corrected Table 4 composite columns?
4. Do the paired price/wage controls and generated-copy diff contract isolate
   the definition change adequately?
5. Are exact raw-to-display scaling, solver success, finiteness, both helpers'
   `csolve` penalty behavior, and fresh root residual/info checks sufficient to
   prevent a false runtime pass?
6. Is it scientifically fair that corrected Table 4 is a promotion target
   only for same-slope, while cross-weight is reported as a comparator without
   normative ranking?
7. Identify only concrete material defects. Stylistic or governance-expansion
   suggestions are non-material under the active academic profile.

## Required Output

Return concise findings with exact artifact/span references. If revising,
state the smallest repair that preserves the question and comparator. End with
exactly one final line:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```

## Execution Record

The external Claude launch was denied before process creation because the
bounded spans were still private workspace-derived content. No prompt content
or repository bytes were disclosed. Under the active academic profile, work
continued with one independent local Codex reviewer rather than treating an
unavailable external reviewer as a scientific blocker.

### Design Review

The reviewer identified two material false-pass risks:

1. the plan compared raw welfare fractions directly to Table 4 and omitted the
   source's `display_value = 100 * raw_lambda` scaling; and
2. both welfare helpers, not only the unconditional helper, assign a penalty
   for `lambda > 1` without an immediate `return`.

The same plan and harness contract were repaired visibly. Decimal half-up
display comparison and negative controls for both helper paths were added.
The scientific question, baseline, comparator, and promotion criterion did
not change. The focused review then returned `VERDICT: AGREE`.

### Implementation Review

The first implementation review found one remaining material defect: inactive-
definition and fresh-repeat comparisons covered the two result vectors but not
root residuals or status fields. Individually valid residuals could therefore
drift while a certificate still passed.

The implementation and focused tests were repaired so certification now:

- tolerance-compares both result vectors and all four fresh root residuals;
- exactly compares root and solver status codes, observed and expected flags,
  process return code, and case-flags status;
- permits different case IDs only for same-versus-cross inactive-definition
  controls; and
- requires identical case IDs for fresh-repeat determinism.

After the repair, compilation passed and the focused suite reported `33
passed`. The same reviewer found no remaining material false-pass or contract
defect.

```text
VERDICT: AGREE
```

This verdict accepts the Table 2 result boundary and Stage 0 runtime harness.
It does not authorize Octave/Dynare execution or certify Table 4 reproduction,
welfare validity, either definition as unqualifiedly correct, exact
replication, or product capability.
