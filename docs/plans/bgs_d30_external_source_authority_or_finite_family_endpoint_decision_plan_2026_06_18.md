# BGS D30 External Source Authority Or Finite-Family Endpoint Decision Plan

Date: 2026-06-18

Master-program row: `0.859DR`

## Objective

Decide whether to run a bounded public/external source-authority freshness
probe after D29, or stop branch-promotion attempts and package the finite-family
non-identifiability endpoint.

## Scientific / Engineering Question

After local source-authority triage failed to demote L64-B, L64-C, L68-B, and
EQ8-B, is there a justified public/external source probe that could still
change the branch-promotion decision?

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d30_external_source_authority_or_finite_family_endpoint_decision_2026_06_18/
```

Required artifacts:

```text
input_manifest.md
decision_record.md
bounded_external_probe_contract.md
d30_local_check_record.md
d30_close_record.md
senior_pi_readout.md
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Should the next step be bounded external source search or finite-family endpoint packaging? |
| exact baseline/comparator | D29 source-authority triage and the 2026-06-10 L64 external retrieval package. |
| primary criterion | A decision record choosing exactly one next frontier, with target-specific evidence contract and stop conditions if search is chosen. |
| veto diagnostics | broad ungated web search, source/YAML/model edits, runtime, branch truth, final model claim, candidate pruning, or another generic governance artifact. |
| explanatory diagnostics | D29 fail-to-demote verdicts, existing L64 external retrieval, local L68/EQ8 witness packages. |
| not concluded | no branch truth, no final BGS model, no policy/QE/CBL validation, no pydsge validation, no empirical replication, no BGS correctness. |
| preserving artifact | this plan plus D30 package files. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| do not repeat broad L64 search | 2026-06-10 external retrieval package | L64 public official YAML, paper, working paper, repository listing/history, and no-erratum scan were already recorded | miss newly changed public artifact | allow one freshness probe only if target-specific | reviewed default |
| consider bounded freshness probe | D29 external-source-blocked result | finality depends on source-generation/erratum/repository evidence, which is public-search appropriate | drift into endless search | exact targets and stop after one probe | hypothesis |
| finite-family endpoint remains likely | D29 fail-to-demote results | local and prior external evidence preserve branches | premature stopping if a source note exists | run freshness probe before endpoint if justified | reviewed default |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | CONTROLLED: baseline is D29 plus existing L64 external retrieval, not raw speculation. |
| proxy metric risk | CONTROLLED: search hits do not certify branch truth unless they are direct source-authority evidence. |
| missing stop condition | CONTROLLED: bounded probe stops after exact targets and records no-resolution if no direct authority appears. |
| unfair comparison risk | CONTROLLED: all retained branches remain visible until direct demotion evidence appears. |
| hidden assumption risk | RECORDED: absence of public evidence is bounded absence only. |
| stale context risk | CONTROLLED: D30 may authorize a current freshness probe. |
| artifact-answer mismatch | PASS: decision directly chooses search or endpoint. |

Execution may proceed after this audit.

## Forbidden Actions

```text
NO_RUNTIME_IN_D30
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_CBL_POLICY_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH_WITHOUT_SOURCE_AUTHORITY
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
