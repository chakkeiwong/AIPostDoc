# External Line-64 Witness Registry

Date: 2026-06-10

Artifact class:

```text
line64_external_witness_registry
```

## Witness Rows

| witness_id | source path | witness class | C.75 / line-64 content | branch implication | authority limit |
| --- | --- | --- | --- | --- | --- |
| `EXT-L64W-AUTHOR-PAGE-QE-BGS` | `downloads/gregorboehl_home.html` | author website access witness | author page lists BGS paper and links replication to `projectlib/tree/master/qe_bgs` | corrects retrieval path; no direct sign evidence | not an erratum or equation source |
| `EXT-L64W-README-QE-BGS` | `downloads/projectlib_qe_bgs_readme.md` | official replication readme | lists `bgs_rnk_exo.yaml` as model specification and says exact replication packages are tagged `bgs_version` | strengthens official-code witness class | readme does not discuss C.75 sign or source typo |
| `EXT-L64W-GITHUB-API-YAML` | `downloads/github_api_qe_bgs_code_contents.json` | GitHub API code listing | confirms `qe_bgs/code/bgs_rnk_exo.yaml` with raw download URL | strengthens official-code provenance | listing is not mathematical derivation |
| `EXT-L64W-YAML-L64` | `downloads/projectlib_qe_bgs_bgs_rnk_exo.yaml:64` | official public code/model specification | `~ omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)` | strengthens `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | official code is not a proof that printed C.75 is a typo |
| `EXT-L64W-YAML-BYTE-IDENTITY` | local/external `cmp_exit=0` | byte-identity check | external official YAML is byte-identical to existing local corpus YAML | local `L64W-YAML-L64` is externally refreshed | does not add independent mathematical derivation |
| `EXT-L64W-PDF-QE-BGS` | `downloads/gregorboehl_qe_bgs.pdf`; `downloads/gregorboehl_qe_bgs_pdftotext.txt` | published/ungated paper witness | text extract around C.75 prints the known positive-sign paper witness | retains `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | visible paper cannot distinguish intended equation from print/source-generation error |
| `EXT-L64W-WP142` | `downloads/gregorboehl_IMFS_WP_142.pdf`; `downloads/gregorboehl_IMFS_WP_142_pdftotext.txt` | working-paper comparator | working-paper text contains the same C.75 region and broad bank-equation sequence | retains paper/source comparator branch | not an erratum; text extraction is imperfect |
| `EXT-L64W-COMMIT-HISTORY` | `downloads/github_api_qe_bgs_commits_bgs_rnk_exo.json` | repository history witness | commit message is generic: `add final replication files for bgs` | no sign adjudication | no line-level correction/source-generation explanation |
| `EXT-L64W-NO-ERRATUM-HIT` | focused search/downloaded-set scan | bounded absence witness | no public erratum/correction/typo marker found in downloaded set or bounded searches | preserves `L64-C_C75_IDENTITY_TIMING_HAZARD` | not proof that no erratum or private source exists |

## Registry Verdict

```text
EXTERNAL_OFFICIAL_CODE_CONFIRMS_YAML_NEGATIVE_LINE64
EXTERNAL_PUBLIC_RETRIEVAL_DOES_NOT_SUPPLY_C75_ERRATUM
NO_EXTERNAL_WITNESS_COLLAPSES_L64_A_L64_B_L64_C
```

