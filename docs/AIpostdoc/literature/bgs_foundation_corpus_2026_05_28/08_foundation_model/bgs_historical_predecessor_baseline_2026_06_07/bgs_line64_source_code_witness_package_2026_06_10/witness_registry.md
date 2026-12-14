# Line-64 Witness Registry

Date: 2026-06-10

Artifact class:

```text
line64_source_code_witness_registry
```

## Witness Rows

| witness_id | source path | witness class | line-64 content | branch implication | status |
| --- | --- | --- | --- | --- | --- |
| `L64W-PDF-C75` | `../line64_c75_pdf_layout_reinspection_2026_06_08.md` | rendered paper/PDF witness | C.75 visibly prints positive lagged deposit-rate term | supports `L64-B_PRINTED_C75_POSITIVE_RD_LAG`; conflicts with YAML-negative branch | active witness, not certification |
| `L64W-PDF-C24-C34-C37` | `../line64_c75_pdf_layout_reinspection_2026_06_08.md`; `../node_derivations_2026_06_09/BGS-NODE-L64-C75-SIGN/source_anchor_card.md` | adjacent paper timing witness | C.24/C.34/C.37 support lagged/current timing context and SDF identity reasoning | supports timing plausibility for `rd(-1)` but does not settle sign | active contextual witness |
| `L64W-YAML-L64` | `03_code_and_replication_sources/bgs_rnk_exo.yaml:64` as cited in source anchor card | local YAML/code witness | `omeg*OM = -rd(-1)*OM + ...` | supports `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | active code witness, not oracle |
| `L64W-YAML-L66` | `03_code_and_replication_sources/bgs_rnk_exo.yaml:66` as cited in layout reinspection | adjacent YAML timing witness | old-bank net worth uses lagged deposit-rate repayment | supports lagged timing, not sign certification | active contextual witness |
| `L64W-NODE-CARD` | `../node_derivations_2026_06_09/BGS-NODE-L64-C75-SIGN/source_anchor_card.md` | node synthesis witness | records `L64-A`, `L64-B`, and `L64-C` with unresolved no-runtime certificate | preserves three-way branch set | active synthesis witness |
| `L64W-AMB-LEDGER` | `../bgs_typo_ambiguity_branch_ledger_2026_06_09.md` | ambiguity ledger witness | records active unresolved two-branch quarantine for C.75/YAML line 64 | preserves `L64-A/B/C` branch family | active governance witness |
| `L64W-TEX-ABSENCE` | `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/nodes/BANK_SG300_077_c75_local_tex_absence_certificate.md` | local source absence certificate | no local TeX/source archive/author equation source found in durable case-study bundle | blocks final paper-source adjudication within local safe scope | active absence witness |
| `L64W-DIAG-MOD-CENSUS` | `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/nodes/BANK_SG300_078_c75_candidate_mod_sign_census.md` | historical diagnostic branch census | most diagnostic branches use YAML-minus; one branch preserves paper-extracted plus | strengthens YAML-minus as diagnostic world while preserving plus branch | historical no-run witness only |
| `L64W-PATHB` | `../path_b_no_run_model_file_plan_review_pi_checkpoint_2026_06_09.md` | no-run checkpoint witness | author-code/source-erratum inspection was named before candidate-authoring; later demoted to child node | supports witness package as no-run child-node action | planning witness |
| `L64W-TEMPLATE` | `../bgs_no_run_authoring_template_2026_06_10/close_record.md` | current branch-preservation witness | comments-only template preserves `VAR-BASE-C`, `VAR-L64A`, and `VAR-L64B` | confirms no-run branch metadata survives without sign resolution | current planning witness |

## Witness Classification

| class | authority | limit |
| --- | --- | --- |
| rendered paper/PDF witness | strongest evidence for what the visible paper prints | cannot tell whether print is typo/source-generation error |
| YAML/code witness | strong evidence for local code branch | not a source oracle or correctness certificate |
| adjacent timing witness | helps explain lag structure | does not settle sign alone |
| local source absence certificate | prevents overclaiming source adjudication | does not prove no external source/erratum exists |
| diagnostic branch census | records historical diagnostic implementation choices | not runtime validation or promotion evidence |
| current no-run planning witness | preserves branch metadata | not mathematical or executable certification |

## Registry Verdict

```text
LOCAL_WITNESSES_PRESERVE_LINE64_CONFLICT
NO_LOCAL_WITNESS_COLLAPSES_L64A_L64B_L64C
NO_SINGLETON_LINE64_SIGN_CERTIFIED
```
