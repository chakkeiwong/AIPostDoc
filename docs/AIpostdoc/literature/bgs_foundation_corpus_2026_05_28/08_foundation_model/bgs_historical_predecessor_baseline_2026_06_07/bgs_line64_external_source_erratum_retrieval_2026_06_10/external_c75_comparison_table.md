# External C.75 Comparison Table

Date: 2026-06-10

Artifact class:

```text
line64_external_c75_comparison_table
```

## Comparison

| evidence class | external witness | sign on lagged deposit-rate term | consequence |
| --- | --- | --- | --- |
| author/public paper | `gregorboehl_qe_bgs.pdf` / text extract around C.75 | positive in visible C.75 extraction, matching the local PDF witness | retains `L64-B` |
| working-paper comparator | `gregorboehl_IMFS_WP_142.pdf` / text extract | same C.75 region appears in the working-paper equation sequence; no erratum marker found | retains paper/source comparator, not adjudication |
| official replication readme | `projectlib_qe_bgs_readme.md` | no C.75 sign discussion; identifies YAML as model specification | strengthens status of YAML as official code witness |
| official YAML model specification | `projectlib_qe_bgs_bgs_rnk_exo.yaml:64` | negative: `-rd(-1)*OM` | strengthens `L64-A` |
| local versus external YAML | `cmp_exit=0` | external YAML exactly matches local corpus YAML | local YAML witness is externally refreshed |
| repository commit history | `github_api_qe_bgs_commits_bgs_rnk_exo.json` | no line-level sign note; generic final-replication commit | no adjudication |
| erratum/correction search | bounded search and downloaded-set scan | no public erratum/correction marker found | preserves `L64-C` as unresolved source/timing hazard; bounded absence is not proof of no source |

## External Resolution Test

| branch | external support | external conflict | post-retrieval status |
| --- | --- | --- | --- |
| `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | official `qe_bgs/code/bgs_rnk_exo.yaml` line 64; readme calls YAML the model specification; byte identity with local YAML | visible paper C.75 positive sign remains | `leading_official_code_branch_only` |
| `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | author/public PDF and working-paper comparator preserve printed-paper witness | official code/YAML line 64 is negative | `retained_printed_source_stress_branch` |
| `L64-C_C75_IDENTITY_TIMING_HAZARD` | no public erratum/source note found; source-generation path remains unexplained | official code makes one implementation choice | `retained_unresolved_hazard` |

## Comparison Verdict

```text
EXTERNAL_EVIDENCE_UPGRADES_L64_A_TO_OFFICIAL_PUBLIC_CODE_BRANCH
EXTERNAL_EVIDENCE_DOES_NOT_PROVE_C75_PRINT_TYPO
EXTERNAL_EVIDENCE_DOES_NOT_LICENSE_SINGLETON_LINE64_MODEL
```
