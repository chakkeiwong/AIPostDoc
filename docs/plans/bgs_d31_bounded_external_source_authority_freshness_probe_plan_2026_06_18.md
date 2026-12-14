# BGS D31 Bounded External Source Authority Freshness Probe Plan

Date: 2026-06-18

Master-program row: `0.859DS`

## Objective

Run exactly one bounded current public/source-authority freshness probe against
the targets authorized by D30, preserve local access records, compare current
public witnesses against stored local artifacts, and decide whether any direct
source-authority evidence demotes retained branches.

## Scientific / Engineering Question

Do current public source-authority artifacts contain direct evidence that
demotes L64-B, L64-C, L68-B, or EQ8-B?

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d31_bounded_external_source_authority_freshness_probe_2026_06_18/
```

Required artifacts:

```text
input_manifest.md
freshness_retrieval_log.md
freshness_hash_manifest.tsv
current_source_comparison_table.md
branch_authority_decision.md
d31_local_check_record.md
d31_close_record.md
senior_pi_readout.md
downloads/
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Do current public source-authority artifacts directly adjudicate any retained branch? |
| exact baseline/comparator | D30 probe contract and 2026-06-10 external retrieval package. |
| primary criterion | Current public artifacts are fetched or access failures are recorded; exact branch-relevant lines/metadata are compared; direct source-authority evidence is classified. |
| veto diagnostics | broad web wandering, runtime, source/YAML/model edits, branch truth without direct source authority, candidate pruning, final model claim, or treating unchanged YAML as proof that printed source is wrong. |
| explanatory diagnostics | HTTP/access status, hash comparison, current YAML branch lines, commit metadata, public page/paper/README presence. |
| not concluded | no branch truth, no final BGS model, no policy/QE/CBL validation, no pydsge validation, no empirical replication, no BGS correctness. |
| preserving artifact | D31 package files and downloads. |

## Exact Public Targets

```text
https://raw.githubusercontent.com/gboehl/projectlib/master/qe_bgs/readme.md
https://raw.githubusercontent.com/gboehl/projectlib/master/qe_bgs/code/bgs_rnk_exo.yaml
https://api.github.com/repos/gboehl/projectlib/contents/qe_bgs?ref=master
https://api.github.com/repos/gboehl/projectlib/contents/qe_bgs/code?ref=master
https://api.github.com/repos/gboehl/projectlib/commits?path=qe_bgs/code/bgs_rnk_exo.yaml&per_page=20
https://gregorboehl.com/
https://gregorboehl.com/papers/qe_bgs.pdf
https://gregorboehl.com/papers/IMFS_WP_142.pdf
```

## Promotion Evidence Bar

Only direct source-authority evidence may change D29:

```text
source TeX/source-generation evidence;
author erratum or official note;
repository history with line-level sign/asset-base/factor rationale;
official revised equation source;
public author-code explanation that explicitly adjudicates the branch.
```

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | CONTROLLED: compare against the 2026-06-10 retrieval and D29. |
| proxy metric risk | CONTROLLED: hash changes or unchanged YAML do not alone prove branch truth. |
| missing stop condition | CONTROLLED: stop after exact URLs and record bounded absence. |
| unfair comparison risk | CONTROLLED: all retained branches stay live unless direct authority demotes them. |
| hidden assumption risk | RECORDED: public absence is not private-source absence. |
| environment mismatch | CONTROLLED: public retrieval only; no runtime/model work. |
| artifact-answer mismatch | PASS: branch-source freshness is exactly what D31 tests. |

Execution may proceed after this audit.

## Forbidden Actions

```text
NO_RUNTIME_IN_D31
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_CBL_POLICY_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH_WITHOUT_DIRECT_SOURCE_AUTHORITY
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
