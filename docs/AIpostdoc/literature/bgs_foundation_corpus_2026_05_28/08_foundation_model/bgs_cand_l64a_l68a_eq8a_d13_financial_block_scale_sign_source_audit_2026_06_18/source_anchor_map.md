# D13 Source Anchor Map

Date: 2026-06-18

## Source Rows

| anchor | location | role |
| --- | --- | --- |
| BGS C.69 | `04_text_extracts/bgs_qe_primary_pdftotext.txt:3153-3163` | linearized capital-asset FOC: multiplier/shadow-value relation |
| BGS C.70 | same region | bond shadow value relative to capital shadow value |
| BGS C.71 | `04_text_extracts/bgs_qe_primary_pdftotext.txt:3165-3173` | incentive/capital-demand row with zero-steady-state liquidity warning |
| BGS C.72 | `04_text_extracts/bgs_qe_primary_pdftotext.txt:3181-3187` | capital shadow-value row |
| BGS C.73 | `04_text_extracts/bgs_qe_primary_pdftotext.txt:3189-3193` | bond shadow-value row |
| BGS C.74 | `04_text_extracts/bgs_qe_primary_pdftotext.txt:3195-3197` | net-worth shadow-value row |
| BGS C.75 | `04_text_extracts/bgs_qe_primary_pdftotext.txt:3199-3206` | banker SDF row; live sign/timing ambiguity |
| BGS C.76 | `04_text_extracts/bgs_qe_primary_pdftotext.txt:3208-3218` | aggregate/surviving plus entrant bank net-worth law |
| BGS C.77 | `04_text_extracts/bgs_qe_primary_pdftotext.txt:3220-3227` | new-bankers entrant net-worth asset base |

## YAML Witness Rows

| YAML line | row | witness |
| --- | --- | --- |
| L52 | NRP-011 | `mu = LAMB_K/(LAMB_K-NU_K)*(nu_k-lamb_k)` |
| L54 | NRP-011 | `nu_b = nu_k - lamb_k` |
| L56 | NRP-011 | bank incentive/liquidity row |
| L58 | NRP-012 | capital shadow-value row |
| L60 | NRP-013 | bond shadow-value row |
| L62 | NRP-014 | net-worth shadow-value row |
| L64 | NRP-015A | banker SDF, negative lagged deposit-rate branch |
| L66 | NRP-016 | aggregate bank net-worth law |
| L68 | NRP-017 comparator | YAML text uses total `k(-1), b(-1)` in the new-bankers row |

## Candidate Branch Caveat

The planning-leading candidate used in D12 is `L64-A/L68-A/EQ8-A`.
For L68 this means the executable candidate uses the source-favored bank-held
asset base `kb(-1), bb(-1)`, while the YAML line-68 witness remains a
retained total-stock comparator. D13 therefore does not treat the candidate
L68 row as simply identical to YAML line 68.

## Prior Derivation Anchors

| artifact | D13 use |
| --- | --- |
| `bgs_l64a_sdf_dependency_propagation_2026_06_12/l64a_dependency_derivation.md` | confirms L64-A remains coherent but not source-certified |
| `bgs_l64a_sdf_dependency_propagation_2026_06_12/sdf_dependency_source_sequence.md` | maps NRP-012--NRP-016 to C.35-C.37/C.75-C.76 and YAML L58-L66 |
| `thesis_snapshot_09.../bgs_appendix_c_source_annotated_row_table.md` | records C.69-C.77 coverage and live C.75/C.77 branches |
| `thesis_snapshot_09.../per_node_derivation_package_round_07_2026_06_16/NODE-C75-SDF-TIMING-SIGN` | preserves C.75 sign/timing node |
| `thesis_snapshot_09.../per_node_derivation_package_round_07_2026_06_16/NODE-C77-L68-ASSET-BASE` | preserves C.77/L68 bank-held versus total-stock node |

