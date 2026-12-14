# External Retrieval Log

Date: 2026-06-10

Artifact class:

```text
line64_external_retrieval_log
```

## Retrieval Summary

| retrieval_id | URL or query | output path | status | line-64 relevance |
| --- | --- | --- | --- | --- |
| `EXT-L64-LOG-001` | `https://raw.githubusercontent.com/gboehl/projectlib/master/bczlb_BS/readme.md` | none | `HTTP_404` | path was a stale/wrong initial seed for BGS readme |
| `EXT-L64-LOG-002` | `https://raw.githubusercontent.com/gboehl/projectlib/master/bczlb_BS/code/bgs_rnk_exo.yaml` | none | `HTTP_404` | path was a stale/wrong initial seed for BGS YAML |
| `EXT-L64-LOG-003` | `https://raw.githubusercontent.com/gboehl/projectlib/master/bczlb_BS/estimation_scipt.py` | `downloads/projectlib_bczlb_BS_estimation_scipt.py` | `downloaded` | related recommended current workflow script, not direct BGS model spec |
| `EXT-L64-LOG-004` | `https://gregorboehl.com/` | `downloads/gregorboehl_home.html` | `downloaded` | author page identifies the BGS paper and replication link |
| `EXT-L64-LOG-005` | `https://gregorboehl.com/papers/qe_bgs.pdf` | `downloads/gregorboehl_qe_bgs.pdf` and text extract | `downloaded` | published/ungated BGS paper prints the C.75 positive-sign witness already known locally |
| `EXT-L64-LOG-006` | `https://github.com/gboehl/projectlib/tree/master/qe_bgs` | `downloads/projectlib_qe_bgs_listing.html` | `downloaded` | correct public BGS replication folder |
| `EXT-L64-LOG-007` | `https://raw.githubusercontent.com/gboehl/projectlib/master/qe_bgs/readme.md` | `downloads/projectlib_qe_bgs_readme.md` | `downloaded` | identifies `bgs_rnk_exo.yaml` as the model specification |
| `EXT-L64-LOG-008` | `https://raw.githubusercontent.com/gboehl/projectlib/master/qe_bgs/code/bgs_rnk_exo.yaml` | `downloads/projectlib_qe_bgs_bgs_rnk_exo.yaml` | `downloaded` | direct official-code witness for line 64 |
| `EXT-L64-LOG-009` | `https://gregorboehl.com/papers/IMFS_WP_142.pdf` | `downloads/gregorboehl_IMFS_WP_142.pdf` and text extract | `downloaded` | working-paper comparator for the BGS equation sequence |
| `EXT-L64-LOG-010` | `https://raw.githubusercontent.com/gboehl/projectlib/master/qe_bgs/code/estimation.py` | `downloads/projectlib_qe_bgs_estimation.py` | `downloaded` | replication script witness; not a line-64 equation source |
| `EXT-L64-LOG-011` | `https://api.github.com/repos/gboehl/projectlib/contents/qe_bgs?ref=master` | `downloads/github_api_qe_bgs_contents.json` | `downloaded` | confirms public folder layout |
| `EXT-L64-LOG-012` | `https://api.github.com/repos/gboehl/projectlib/contents/qe_bgs/code?ref=master` | `downloads/github_api_qe_bgs_code_contents.json` | `downloaded` | confirms `qe_bgs/code/bgs_rnk_exo.yaml` download URL |
| `EXT-L64-LOG-013` | `https://api.github.com/repos/gboehl/projectlib/commits?path=qe_bgs/code/bgs_rnk_exo.yaml&per_page=20` | `downloads/github_api_qe_bgs_commits_bgs_rnk_exo.json` | `downloaded` | commit message is generic: `add final replication files for bgs` |
| `EXT-L64-LOG-014` | bounded web/search queries for BGS erratum/correction/projectlib/YAML | not saved as search-engine HTML | `no_direct_erratum_hit_recorded` | did not produce a direct public erratum or correction witness |

## Hash Manifest

| file | sha256 |
| --- | --- |
| `github_api_qe_bgs_code_contents.json` | `f251343489195f64455ca26b5ab5249985ae143f3f114949cf6b490ca90c0e20` |
| `github_api_qe_bgs_commits_bgs_rnk_exo.json` | `dae7a94d9aa2a58da7e5fd532f56414af2d8c0176afdff263b0852e713d8591c` |
| `github_api_qe_bgs_contents.json` | `969a626fcaa5e8129ad8dbd0514827a0356e55e764a6b399ad488c9bcae947ba` |
| `gregorboehl_IMFS_WP_142.pdf` | `29731c61d5119451e28f953965dee44b7871e1e9fa386694941dde296ccaa523` |
| `gregorboehl_IMFS_WP_142_pdftotext.txt` | `a76bb5ffc257a6e3e608ed04caac543a233a36270f54cfb633fce5c90671c530` |
| `gregorboehl_home.html` | `209e76982a2a2019947785304512a5b865ad258ba657bc4d86c77e600d4d9386` |
| `gregorboehl_qe_bgs.pdf` | `5fbe787478c29b88d816b35143cefa1f0b8b9127a887188ff5ca817cdd7689e5` |
| `gregorboehl_qe_bgs_pdftotext.txt` | `fe9c1389d39d84e2c738d3a23dfa76c98478dc901d9544c9b311177dfd45aeda` |
| `projectlib_bczlb_BS_estimation_scipt.py` | `332209022706c0e27a1881b5afe941ae3f1366e16f6a09068e1e3f3734d70761` |
| `projectlib_qe_bgs_bgs_rnk_exo.yaml` | `23219ecb3171a812bd38d0430184cc10ed44dec357153e9dce13bbc2cfa8f9d7` |
| `projectlib_qe_bgs_estimation.py` | `75dab6d899fbd209547162a9d6d36b55a666e18e22c527c4df26c13b1806485b` |
| `projectlib_qe_bgs_listing.html` | `b34814dc5c44c0d8a68f98657c94ccf7845bd9c6f72b625ceac7f751cdaab085` |
| `projectlib_qe_bgs_readme.md` | `d70430fa8e35559869c27eedc5d3a41d2ced761caf277345f27d5e6eac98c8e3` |

## Static Checks

| check | result | evidence |
| --- | --- | --- |
| author page BGS replication path | `PASS` | `gregorboehl_home.html` links BGS replication to `https://github.com/gboehl/projectlib/tree/master/qe_bgs` |
| official-code YAML path | `PASS` | GitHub API code listing contains `qe_bgs/code/bgs_rnk_exo.yaml` and its raw download URL |
| local/external YAML byte identity | `PASS` | `cmp_exit=0` for local corpus YAML versus downloaded `projectlib_qe_bgs_bgs_rnk_exo.yaml` |
| official YAML line 64 | `PASS` | downloaded YAML line 64 reads `~ omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)` |
| public erratum/correction marker in downloaded set | `NO_HIT` | focused `rg -i "errat|corrig|correction|typo"` returned no matches |
| commit-history source-generation clue | `NO_DIRECT_CLUE` | commit API records one generic commit message, `add final replication files for bgs` |

## Retrieval Verdict

```text
OFFICIAL_PUBLIC_CODE_STRENGTHENS_L64_A
NO_BOUNDED_PUBLIC_ERRATUM_OR_SOURCE_NOTE_FOUND_FOR_C75
L64_A_L64_B_L64_C_REMAIN_LIVE_FOR_OPTION_3
```

This verdict does not prove that no private TeX source, private author note, or unpublished erratum
exists.

