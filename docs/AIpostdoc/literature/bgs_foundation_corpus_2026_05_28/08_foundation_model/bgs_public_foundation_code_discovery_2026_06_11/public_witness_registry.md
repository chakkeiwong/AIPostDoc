# Public Witness Registry

Date: 2026-06-11

| witness_id | source family | local path | public URL / stable access | witness role | baseline consequence | non-claim |
| --- | --- | --- | --- | --- | --- | --- |
| `PUB-WIT-SW-PFEIFER-README` | SW2007 executable macro backbone | `downloaded_witnesses/pfeifer_dsge_mod_README.md` | `https://raw.githubusercontent.com/JohannesPfeifer/DSGE_mod/master/README.md` | repository-level public Dynare model collection witness; README lists SW2007 files and Dynare compatibility notes | supports using Pfeifer `DSGE_mod` as public executable-code source family | repository existence is not BGS correctness |
| `PUB-WIT-SW-PFEIFER-API` | SW2007 executable macro backbone | `downloaded_witnesses/github_api_pfeifer_sw2007_contents.json` | `https://api.github.com/repos/JohannesPfeifer/DSGE_mod/contents/Smets_Wouters_2007?ref=master` | confirms public SW2007 folder contains `Smets_Wouters_2007_45.mod`, data, and mode files | strengthens the SW executable macro-backbone witness | not a runtime validation |
| `PUB-WIT-SW-PFEIFER-MOD` | SW2007 executable macro backbone | `downloaded_witnesses/pfeifer_sw2007_45.mod` | `https://raw.githubusercontent.com/JohannesPfeifer/DSGE_mod/master/Smets_Wouters_2007/Smets_Wouters_2007_45.mod` | concrete public Dynare `.mod` witness for SW2007 | supports `SW2007 Dynare .mod backbone + GK bank/QE graft` as closest executable-source path | no Dynare run; no BGS model |
| `PUB-WIT-BGS-README` | BGS target audit witness | `downloaded_witnesses/projectlib_qe_bgs_readme.md` | `https://raw.githubusercontent.com/gboehl/projectlib/master/qe_bgs/readme.md` | official BGS replication/package readme | confirms BGS official code is pydsge/YAML project target witness and runtime blocker source | BGS YAML is not conceptual baseline |
| `PUB-WIT-BGS-API` | BGS target audit witness | `downloaded_witnesses/github_api_projectlib_qe_bgs_code_contents.json` | `https://api.github.com/repos/gboehl/projectlib/contents/qe_bgs/code?ref=master` | confirms official code folder and YAML/raw download URL | strengthens target-code provenance | listing is not mathematical derivation |
| `PUB-WIT-BGS-YAML` | BGS target audit witness | `downloaded_witnesses/projectlib_qe_bgs_bgs_rnk_exo.yaml` | `https://raw.githubusercontent.com/gboehl/projectlib/master/qe_bgs/code/bgs_rnk_exo.yaml` | public official BGS model-spec witness | target implementation witness for later alignment and branch tests | not a corrected model, not a `.mod`, not executable readiness |
| `PUB-WIT-GK2013-NO-DIRECT-CODE` | GK2013 bank/QE economic foundation | access row only | bounded search queries in `public_search_log.md` | direct public GK2013 executable-code witness not found in bounded search | source-led GK2013 derivation remains necessary; no direct-code shortcut | not proof no GK2013 code exists |
| `PUB-WIT-GK2011-NO-DIRECT-CODE` | GK2011 bank moral-hazard lineage | access row only | bounded search queries in `public_search_log.md` | direct public GK2011 executable-code witness not found in bounded search | source-led GK2011 derivation remains necessary if used as lineage support | not proof no GK2011 code exists |

## Registry Verdict

```text
SW2007_PUBLIC_EXECUTABLE_MACRO_BACKBONE_CONFIRMED
BGS_PUBLIC_TARGET_CODE_WITNESS_CONFIRMED
GK2011_GK2013_DIRECT_EXECUTABLE_CODE_NOT_FOUND_BOUNDED_SEARCH_ONLY
```

