# Public Search Log

Date: 2026-06-11

Scope:

```text
bounded public foundation/code source discovery for BGS closest executable/source baseline
```

## Search/Access Rows

| search_id | query or URL | route | result | consequence |
| --- | --- | --- | --- | --- |
| `PUB-SEARCH-001` | `Johannes Pfeifer DSGE_mod Smets Wouters 2007 Dynare mod` | web search plus known repository URL | located/confirmed public Pfeifer `DSGE_mod` repository and SW2007 folder witnesses | strengthens SW2007/Pfeifer as closest executable macro-backbone witness |
| `PUB-SEARCH-002` | `https://raw.githubusercontent.com/JohannesPfeifer/DSGE_mod/master/README.md` | `curl` | downloaded `downloaded_witnesses/pfeifer_dsge_mod_README.md` | repository-level Dynare model collection witness |
| `PUB-SEARCH-003` | `https://api.github.com/repos/JohannesPfeifer/DSGE_mod/contents/Smets_Wouters_2007?ref=master` | `curl` | downloaded `downloaded_witnesses/github_api_pfeifer_sw2007_contents.json` | confirms SW2007 folder includes `Smets_Wouters_2007_45.mod` plus data/mode files |
| `PUB-SEARCH-004` | `https://raw.githubusercontent.com/JohannesPfeifer/DSGE_mod/master/Smets_Wouters_2007/Smets_Wouters_2007_45.mod` | `curl` | downloaded `downloaded_witnesses/pfeifer_sw2007_45.mod` | concrete public Dynare `.mod` witness for SW2007 |
| `PUB-SEARCH-005` | `https://raw.githubusercontent.com/gboehl/projectlib/master/qe_bgs/readme.md` | `curl` | downloaded `downloaded_witnesses/projectlib_qe_bgs_readme.md` | official BGS replication/package witness; records pydsge/grgrlib/econsieve and large-file blockers |
| `PUB-SEARCH-006` | `https://api.github.com/repos/gboehl/projectlib/contents/qe_bgs/code?ref=master` | `curl` | downloaded `downloaded_witnesses/github_api_projectlib_qe_bgs_code_contents.json` | confirms `qe_bgs/code/bgs_rnk_exo.yaml` public location |
| `PUB-SEARCH-007` | `https://raw.githubusercontent.com/gboehl/projectlib/master/qe_bgs/code/bgs_rnk_exo.yaml` | `curl` | downloaded `downloaded_witnesses/projectlib_qe_bgs_bgs_rnk_exo.yaml` | official target YAML witness, not conceptual baseline |
| `PUB-SEARCH-008` | `Gertler Karadi 2013 QE 1 vs 2 vs 3 code Dynare`; `Gertler Karadi 2013 model code`; `QE 1 vs 2 vs 3 Gertler Karadi code` | bounded web search | no direct public GK2013 executable code witness was identified in this bounded search | preserves `NO_DIRECT_GK2013_CODE_PUBLIC_BOUNDED_SEARCH`; does not prove no code exists |
| `PUB-SEARCH-009` | `Gertler Karadi unconventional monetary policy code Dynare`; `Gertler Karadi 2011 Dynare code`; `Unconventional Monetary Policy Gertler Karadi replication` | bounded web search | no direct public GK2011 executable code witness was identified in this bounded search | preserves source-led GK derivation path; does not prove no code exists |
| `PUB-SEARCH-010` | `/home/chakwong/python/ResearchAssistant` README and quickstart | local inspection | tool available; local-first paper ingest/source inspection is useful for paper parsing, but not necessary for this code/readme witness step | no RA ingest run; avoid ceremonial tool use |

## Bounded Search Verdict

```text
PUBLIC_SW2007_PFEIFER_EXECUTABLE_WITNESS_CONFIRMED
PUBLIC_BGS_PROJECTLIB_TARGET_WITNESS_CONFIRMED
DIRECT_GK2011_GK2013_EXECUTABLE_CODE_NOT_FOUND_IN_BOUNDED_PUBLIC_SEARCH
RESEARCHASSISTANT_AVAILABLE_NOT_USED_FOR_CODE_WITNESS_STEP
```

The direct-GK code result is an access/search status only. It is not a proof that no private, paid,
archived, or differently named code exists.

