# D78 Local Check Record

Date: 2026-06-23

## Checks Run

| check | result |
| --- | --- |
| core D75-D/D76/D77 artifact existence | PASS |
| overclaim scan | PASS_WITH_CONTEXT: risky phrases only appear in blocker/nonclaim contexts |
| PDF compile | PASS |
| PDF metadata sanity | PASS: 8 pages, not encrypted, letter page size |
| PDF text extraction sanity | PASS |

## Core Artifact Existence

All referenced current-best artifacts existed at check time:

```text
PASS docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint.mod
PASS docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint/Output/d75d_joint_mode.mat
PASS docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml
PASS docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/d76_d75d_matchedH_replay.mod
PASS docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d77_leading_d75d_candidate_consolidation_and_posterior_preflight_2026_06_23/local_inputs/d77_d75d_mh200.mod
PASS docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d77_leading_d75d_candidate_consolidation_and_posterior_preflight_2026_06_23/local_inputs/d77_d75d_mh200/metropolis/d77_d75d_mh200_mh1_blck1.mat
```

## PDF Build

Command:

```text
pandoc final_restricted_d75d_report_d78.md -o rendered/final_restricted_d75d_report_d78.pdf --pdf-engine=xelatex --toc --metadata title="BGS Restricted Candidate Report: D75-D Endpoint"
```

Result:

```text
exit code: 0
PDF pages: 8
PDF size: 46400 bytes
encrypted: no
```

## Text Extraction Sanity

`pdftotext` confirmed these reader-facing anchors:

```text
D75-D is the current leading restricted matched BGS candidate.
It is not the final fully active BGS model.
Decision Packet
No active lamb_cbl estimation is repaired.
No full 54-parameter BGS surface is established.
D78 is a restricted-candidate report and decision packet, not overall project completion.
```

## Overclaim Scan

Searched for risky claim phrases around:

```text
solved
unique final BGS truth
posterior convergence
full 54-parameter BGS surface
QE/CBL headline replication
overall project completion
```

Verdict:

```text
PASS_WITH_CONTEXT
```

The occurrences in D78 are nonclaims, blocker descriptions, or explicit limits.
D78 therefore passes the report-boundary check.
