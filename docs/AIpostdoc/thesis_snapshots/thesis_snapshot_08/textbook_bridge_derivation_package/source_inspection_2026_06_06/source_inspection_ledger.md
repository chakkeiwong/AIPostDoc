# Source Inspection Ledger

Date: 2026-06-06

Authority boundary:

```text
Certification scope: local source-inspection sidecar only.
Blocked downstream targets: full first-year self-contained close, BGS extension derivation close,
Snapshot finality, thesis progress, executable validation, empirical validation.
```

This ledger distinguishes source-family recommendations from sources actually inspectable in the
local corpus. It updates the bridge package's source status without pretending that local papers are
first-year textbooks.

## Inspection Rows

| inspection_id | source / local artifact | inspected anchors | bridge roles supported | limitations / blocker |
| --- | --- | --- | --- | --- |
| `SI-GK2013-PRIMARY` | `04_text_extracts/gertler_karadi_2013_qe_1_2_3_pdftotext.txt` | long bonds and arbitrage lines 471-478, spread FOCs and weaker bond divertibility lines 625-641, bank portfolio restriction lines 640-668, LSAP purchase mechanism lines 773-875, household direct holdings lines 924-1049, yield-to-maturity lines 1054-1160 | primary source sequence for all bridge rows; direct anchor for SDF/spread/LSAP/long-yield bridge locations | not a textbook; assumes macro-finance toolkit rather than teaching it |
| `SI-GK2011-PREDECESSOR` | `04_text_extracts/gertler_karadi_2011_jme_unconventional_monetary_policy_pdftotext.txt` | moral-hazard/incentive constraint and leverage lines 318-380; aggregate net worth lines 401-427; central-bank credit intermediation lines 431-486; crisis and balance-sheet amplification lines 1074-1088; credit-policy effects lines 1301-1310 | supports banker value, incentive constraint, net-worth amplification, and central-bank intermediation predecessor logic for `TB-GAP-02` to `TB-GAP-05` | predecessor source, not textbook; equation notation differs from GK2013 two-asset LSAP chapter |
| `SI-SW2007-EXTENSION` | `04_text_extracts/smets_wouters_2007_ecbwp722_pdftotext.txt` | model features lines 316-329; resource and investment equations lines 349-450; price-setting/NKPC lines 519-588; wage block lines 601-653; policy rule lines 654-681; appendix household primitives lines 5138-5268 | supports SW-style habit, investment adjustment, utilization, price/wage Calvo, Taylor rule, and measurement background for `TB-GAP-07` to `TB-GAP-09` and later BGS extension rows | extension macro backbone; does not supply GK bank/QE mechanism |
| `SI-CEE2005-PREDECESSOR` | `04_text_extracts/christiano_eichenbaum_evans_2005_nominal_rigidities_pdftotext.txt` | nominal/real frictions lines 45-50; Calvo price setting lines 511-530; habit line 619; investment adjustment cost lines 805-821; role of adjustment costs and habit lines 1763-1765, 1806-1856 | supports predecessor background for nominal rigidities, wage/price contracts, habit, investment adjustment costs, and capital utilization | not accepted in the original MS01 counted source set; use as limited inspected predecessor witness, not full foundation substrate |
| `SI-CW2010-CREDIT-SPREAD` | `04_text_extracts/curdia_woodford_2010_credit_spreads_monetary_policy_pdftotext.txt` | spread-adjusted policy question lines 31-43; heterogeneous borrowers/savers and intermediation lines 172-249; credit spread definition and private credit lines 438-465; financial frictions lines 498-531; aggregate-demand and cost-push effects lines 712-775 | supports credit-spread/New Keynesian monetary policy interpretation and warns against one-size-fits-all spread policy | not a GK bank moral-hazard derivation; no direct BGS banking derivation close |
| `SI-BGS-PRIMARY-TARGET` | `04_text_extracts/bgs_qe_primary_pdftotext.txt` | model composition lines 208-233; bank balance sheet, liquidity, incentive constraint and value/FONC lines 323-460; policy/ZLB/QE/liquidity lines 479-544; Appendix C.3-C.5 lines 2671-3317; Appendix L borrower extension lines 5637-6067 | target extension evidence for separate BGS package; supports mapping of GK/SW source blocks into BGS | target model, not primary foundation; no executable or posterior claim |
| `SI-BGS-YAML-CODE` | `03_code_and_replication_sources/bgs_rnk_exo.yaml` | bank equations lines 51-68; QE and CBL process/scaling lines 131-136; endogenous QE rules lines 140-141; observables lines 146-157; calibration lines 168-204 and 228-230 | static code witness for BGS bank, CBL, QE, observables, and no-run alignment | static only; no pydsge/OBC/likelihood/posterior execution |
| `SI-BGG1999-BLOCKER` | `02_citation_closure/bernanke_gertler_gilchrist_1999_financial_accelerator.pdf`; `04_text_extracts/bernanke_gertler_gilchrist_1999_financial_accelerator_pdftotext.txt` | PDF metadata: 75 pages, PDF 1.2, image/scanned-like; text extract has 0 line breaks and only form-feed characters | source family remains relevant for financial-accelerator lineage | `source_text_extract_quality_blocker`: no equation-level or section-level technical inspection can be claimed from the current text extract |
| `SI-TEXTBOOK-COPIES` | repo-wide local scan for `gali`, `woodford`, `walsh`, `romer`, `ljungqvist`, `sargent`, `stokey`, `lucas`, `prescott`, `cochrane`, `textbook`, `lecture`, `course`; superseded by `.localsources/textbooks/` pass | historical scan did not find local textbook copies; later same-day corpus pass found and inspected local Galí, Romer, Heer, Wickens, Ljungqvist-Sargent, Villaverde, Herbst, Ireland, and Handbook Expectations sources | records why the old blocker was reopened and narrowed | `superseded_by_textbook_corpus_analysis_2026_06_06`; selected page windows verified, full first-year source closure still blocked |

## Verdict

```text
LOCAL_PREDECESSOR_AND_EXTENSION_SOURCE_INSPECTION_DONE
TEXTBOOK_COPY_INSPECTION_REOPENED_BY_LOCAL_TEXTBOOK_CORPUS
SELECTED_TEXTBOOK_PAGE_WINDOWS_VERIFIED_IN_FOLLOWUP_PACKAGE
BGG1999_PRESENT_BUT_TEXT_EXTRACT_UNUSABLE
DO_NOT_CLAIM_FULL_FIRST_YEAR_SOURCE_CLOSURE
```

Superseding follow-up:

```text
../textbook_corpus_analysis_2026_06_06/page_image_anchor_verification.md
```
