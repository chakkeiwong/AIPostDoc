# BGS Extension Source Registry

Date: 2026-06-06

Authority boundary:

```text
Certification scope: BGS extension package source registry only.
Primary foundation: GK2013 two-asset LSAP constrained-bank model.
Blocked downstream targets: full BGS derivation closure, Snapshot finality, thesis progress,
executable validation, posterior/likelihood/MCMC/HMC claims, empirical validation.
```

## Source Rows

| bgs_ext_source_id | local source / code artifact | inspected anchors | package role | limitation |
| --- | --- | --- | --- | --- |
| `BGS-EXT-SRC-GK2013` | `SRC-BGS-001`; `gertler_karadi_2013_qe_1_2_3_pdftotext.txt`; Snapshot 08 GK2013 bridge layer | GK bank, incentive, spread, LSAP, household holdings, long-yield, and closure equations already reconstructed in Snapshot 08 | primary foundation anchor; every BGS extension row must map back to this where it is a financial-mechanism claim | no direct GK2013 executable code locally |
| `BGS-EXT-SRC-BGS-PAPER` | `SRC-BGS-004`; `bgs_qe_primary_pdftotext.txt` | BGS lines 208-233; Appendix C.3-C.5 lines 2671-3317; Appendix I lines 3820-3862; Appendix L lines 5637-6067 | target model source for banks, SW macro block, liquidity, QE, ZLB/OBC, observables, shocks, borrower extension | target extension, not canonical foundation; empirical results not replicated |
| `BGS-EXT-SRC-BGS-YAML` | `CODE-BGS-001`; `bgs_rnk_exo.yaml` | variables and constrained rate lines 7-10; macro equations lines 14-48; bank equations lines 51-68; QE/CBL lines 131-141; observables lines 146-157; calibration lines 168-204 and 228-230 | static code witness for source-to-code alignment | not run; pydsge/OBC semantics not validated |
| `BGS-EXT-SRC-SW2007` | `SRC-BGS-002`; `smets_wouters_2007_ecbwp722_pdftotext.txt` | model features lines 316-329; resource/investment lines 349-450; price/wage/policy lines 519-681; appendix household primitives lines 5138-5268 | medium-scale macro backbone source for BGS nonfinancial block | extension source only; not bank/QE foundation |
| `BGS-EXT-SRC-GK2011` | `SRC-BGS-003`; `gertler_karadi_2011_jme_unconventional_monetary_policy_pdftotext.txt` | incentive/leverage lines 318-380; central-bank credit lines 431-486; amplification lines 1074-1088 | predecessor source for constrained-intermediary and central-bank intermediation logic | lineage support; not BGS liquidity derivation |
| `BGS-EXT-SRC-CEE2005` | `christiano_eichenbaum_evans_2005_nominal_rigidities_pdftotext.txt` | frictions lines 45-50; Calvo pricing lines 511-530; habit line 619; investment costs lines 805-821 | limited predecessor witness for SW/BGS real and nominal frictions | not an accepted counted MS01 source in the live foundation substrate |
| `BGS-EXT-SRC-CW2010` | `curdia_woodford_2010_credit_spreads_monetary_policy_pdftotext.txt` | spread policy lines 31-43; borrower/saver and intermediation lines 172-249; credit-spread frictions lines 438-531; demand/cost-push effects lines 712-775 | credit-spread/NK policy interpretation source | not a BGS bank/QE primitive derivation |
| `BGS-EXT-SRC-GI2015` | `SRC-BGS-005`; Dynare OccBin local witness | OBC method rows from existing source registry and `dynare_occbin_example.mod` | method comparator for occasionally binding constraints | no Dynare/OccBin run |
| `BGS-EXT-SRC-BS2020-BOEHL2021` | `SRC-BGS-006`; `SRC-BGS-007`; BGS projectlib docs/script | Boehl-Strobel ZLB/EnKF and Boehl OBC method rows in existing substrate | method/no-run lineage for BGS nonlinear Bayesian ZLB treatment | no pydsge, likelihood, posterior, MCMC, HMC, or EnKF run |
| `BGS-EXT-SRC-BGG1999-BLOCKED` | local BGG1999 PDF and unusable text extract | PDF present; text extract has no usable technical text | financial-accelerator source family placeholder | blocked pending OCR or page-image inspection |

Registry verdict:

```text
BGS_EXTENSION_LOCAL_SOURCE_REGISTRY_CREATED
STATIC_CODE_WITNESS_AVAILABLE
BGG1999_BLOCKED_FOR_EQUATION_LEVEL_USE
NO_EXECUTABLE_OR_EMPIRICAL_VALIDATION
```

