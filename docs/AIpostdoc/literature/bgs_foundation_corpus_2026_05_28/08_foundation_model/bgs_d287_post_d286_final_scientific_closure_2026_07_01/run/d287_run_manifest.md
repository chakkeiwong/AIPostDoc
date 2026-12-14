# D287 Run Manifest

Date: 2026-07-01

| field | value |
| --- | --- |
| git commit | `8d48e7d375d0f8c2a5a7fd434b14ad9f12407dc7` |
| plan | `docs/plans/bgs_d287_post_d286_final_scientific_closure_plan_2026_07_01.md` |
| package | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d287_post_d286_final_scientific_closure_2026_07_01/` |
| command | `latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_human_derivation_monograph_d176.tex` |
| working directory | `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/` |
| latexmk | `/home/chakwong/bin/latexmk`, version `4.88` |
| output PDF | `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.pdf` |
| output PDF pages | `269` |
| output PDF bytes | `6210572` |
| output PDF SHA256 | `b41deda087eb8a658176d4cdc7563f010574086f56db52d274369b53d27859c3` |
| output TeX SHA256 | `178c6947a8ca142c8a5c56d6cf388dbd6a3bb1a7b23cbdff38b27170bbe9f735` |
| rendered text check | `active-lambda paper-shadow surface`, D285 four-point bridge, D286 `131` zero-exact events, and D286 `130.93` path-delta language found in extracted PDF text |
| blocker table | `run/d287_final_scientific_blocker_table.tsv` |

## Interpretation

The PDF build passed. The run manifest records a reader-facing report update,
not a final scientific replication pass. The D287 verdict remains blocked
because D286 keeps exact OBC/accepted-approximation validation open and D274
keeps Appendix I--L same-object replication route-blocked.
