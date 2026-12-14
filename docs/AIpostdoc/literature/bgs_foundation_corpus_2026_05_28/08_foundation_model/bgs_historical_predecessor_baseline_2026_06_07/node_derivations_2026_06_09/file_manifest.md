# File Manifest

Date: 2026-06-09

This manifest exists because Claude mini-review round 01 could verify the package boundary but did
not verify the existence of the node files from the README alone. The manifest is a review aid, not
a scientific acceptance surface.

## Required Node Files

| node_id | derivation file | source anchor card | local existence status |
| --- | --- | --- | --- |
| `BGS-NODE-L64-C75-SIGN` | `BGS-NODE-L64-C75-SIGN/derivation.tex` | `BGS-NODE-L64-C75-SIGN/source_anchor_card.md` | present in local package |
| `BGS-NODE-L68-C77-ASSET-BASE` | `BGS-NODE-L68-C77-ASSET-BASE/derivation.tex` | `BGS-NODE-L68-C77-ASSET-BASE/source_anchor_card.md` | present in local package |
| `BGS-NODE-EQ8-CAPITAL-LAW` | `BGS-NODE-EQ8-CAPITAL-LAW/derivation.tex` | `BGS-NODE-EQ8-CAPITAL-LAW/source_anchor_card.md` | present in local package |

## Supporting Files

| file | role |
| --- | --- |
| `README.md` | package purpose, boundary, and contents |
| `master_node_derivations.tex` | LaTeX master for the derivation package |
| `master_node_derivations.pdf` | compiled 6-page PDF from the LaTeX master |
| `demoted_blocks/HH_DIRECT_HOLDINGS_BASELINE_derivation.tex` | demoted baseline substrate note |
| `demoted_blocks/CBL_EXECUTABLE_CONVENTION_FLAG_derivation.tex` | demoted executable/measurement convention flag note |
| `close_record.md` | verification, review, decision table, and non-claims |

## Local File-Existence Check

Command run from repo root:

```text
find docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/node_derivations_2026_06_09 -maxdepth 3 -type f | sort
```

The command listed the three node derivation files and the three source-anchor cards before this
manifest was created.
