# BGS D44 pydsge Executable-Semantics Audit Plan

Date: 2026-06-19

Master-program row: `0.859EF`

## Objective

After D43 proved that the BGS pydsge author-code lane can run a 10-step stored
MCMC mechanics pilot, audit what model that lane is actually running. D44 maps
the executable YAML/script/data path to the source-led baseline/delta atlas, the
known L64/L68/EQ8 branch ledger, QE/CBL/OBC guards, and the Dynare diagnostic
family before any longer sampler ladder.

## Evidence Contract

| field | contract |
| --- | --- |
| question | What BGS model semantics did the runnable pydsge lane encode in D37-D43, and which unresolved source/delta blockers remain before posterior or final-model claims? |
| exact baseline/comparator | D43 runnable pydsge YAML/data/setup/sampler lane; D37-D38 author-script setup evidence; BGS delta ambiguity atlas; D29 branch source-authority ledger; D34-D36 policy/QE/CBL executable-semantics triage; Dynare diagnostic family as comparator only. |
| primary criterion | Produce a source-static audit table mapping YAML line anchors to baseline/delta IDs, branch-world implications, runtime status, and claim boundary for macro, bank, L64, L68, EQ8, OBC/ZLB, QE/CBL, observables, priors, data, and author-script divergences. |
| veto diagnostics | Any new MCMC/posterior/counterfactual runtime; source YAML/data/model edits; branch truth claim; final BGS model claim; treating YAML as oracle; treating D43 mechanics as posterior validity; omitting L64/L68/EQ8/OBC/QE/CBL from the audit. |
| explanatory diagnostics | YAML anchor table, branch implication table, author-script compatibility divergence table, D43-to-claim ladder, exact next debugging frontier. |
| not concluded | no posterior validity, convergence, parameter estimates, branch truth, final BGS model, Dynare equivalence, counterfactual replication, shock extraction, or headline QE claim. |
| preserving artifact | D44 audit package, close/readout/check records, and master-program update. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| no new runtime | D43 already answered mechanics | D44 asks semantic alignment, not run continuation | another sampler could distract from model identity | grep/check package for no new runtime claims | reviewed default |
| YAML as target witness, not oracle | source-led baseline and branch witness map | Official code is strong evidence but paper/source conflicts remain | code run could collapse branches incorrectly | branch table retains alternatives | reviewed default |
| source-led baseline/delta atlas as comparator | prior foundation work | Keeps debugging connected to SW+GK+OBC+BGS deltas | generic pydsge summary might miss economic mismatch | row-level atlas IDs and YAML anchors | reviewed default |
| D43 as mechanics evidence only | D42-D43 contracts | Prevents proxy metric promotion | short chain misread as posterior | explicit claim ladder | reviewed default |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | PASS: D44 uses D43 as the executable object and the source-led baseline/delta artifacts as semantic comparators. |
| proxy metric risk | PASS: sampler mechanics are not used as scientific promotion criteria. |
| missing stop condition | PASS: D44 stops after source-static audit package; no runtime is allowed. |
| unfair comparison risk | PASS: Dynare remains a diagnostic comparator, not the final implementation oracle. |
| hidden assumptions | PASS_WITH_LIMITS: YAML is strong author-code witness but branch conflicts remain explicit. |
| artifact-answer mismatch | PASS: tables answer what D43 sampled and what remains blocked. |

Execution may proceed.

## Forbidden Claims And Actions

- No MCMC, posterior, counterfactual, shock extraction, IRF, or longer sampler
  run.
- No source YAML, source data, source model, or candidate-family edits.
- No branch deletion or final singleton model claim.
- No pydsge-vs-Dynare equivalence claim.
- No headline QE claim.

## Planned Artifacts

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d44_pydsge_executable_semantics_audit_2026_06_19/
  pydsge_executable_semantics_audit.md
  yaml_anchor_semantics_table.tsv
  branch_world_implication_table.tsv
  author_script_divergence_table.tsv
  d44_local_check_record.md
  d44_close_record.md
  senior_pi_readout.md
```
