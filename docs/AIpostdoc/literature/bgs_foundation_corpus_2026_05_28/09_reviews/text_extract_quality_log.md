# Text Extract Quality Log

Date: 2026-05-28
Scope: MS00A text-extract generation

Text extracts are convenience witnesses only. They do not establish equation truth and do not count
as PI-style reading.

| source_id | text extract | bytes | status |
| --- | --- | ---: | --- |
| `BGS_PRIMARY_PAPER` | `04_text_extracts/bgs_qe_primary_pdftotext.txt` | 198670 | existing local extract copied |
| `SW2007_ECBWP722` | `04_text_extracts/smets_wouters_2007_ecbwp722_pdftotext.txt` | 109034 | usable text witness |
| `GK2011_NBER_W15275` | `04_text_extracts/gertler_karadi_2011_unconventional_monetary_policy_nber_w15275_pdftotext.txt` | 121390 | wrong-paper misfetch; unusable for GK2011 reading; see `GK2011_JME_UNCONVENTIONAL_POLICY` corrected source |
| `GK2011_JME_UNCONVENTIONAL_POLICY` | `04_text_extracts/gertler_karadi_2011_jme_unconventional_monetary_policy_pdftotext.txt` | 76094 | corrected usable text witness registered in MS00B; source identity checked |
| `GK2013_IJCB_QE123` | `04_text_extracts/gertler_karadi_2013_qe_1_2_3_pdftotext.txt` | 102308 | usable text witness |
| `GI2015_OCCBIN` | `04_text_extracts/guerrieri_iacoviello_2015_occbin_pdftotext.txt` | 73157 | usable text witness |
| `BOEHL_STROBEL_2020_ZLB` | `04_text_extracts/boehl_strobel_2020_us_business_cycle_zlb_pdftotext.txt` | 184192 | usable text witness |
| `BOEHL_2021_OBC` | `04_text_extracts/boehl_2021_efficient_solution_obc_pdftotext.txt` | 40519 | usable text witness |
| `CEE2005_NOMINAL_RIGIDITIES` | `04_text_extracts/christiano_eichenbaum_evans_2005_nominal_rigidities_pdftotext.txt` | 98180 | usable text witness |
| `BGG1999_FINANCIAL_ACCELERATOR` | `04_text_extracts/bernanke_gertler_gilchrist_1999_financial_accelerator_pdftotext.txt` | 75 | unusable/scanned-like; inspect PDF images or obtain better text before reading gate |
| `CW2010_CREDIT_SPREADS` | `04_text_extracts/curdia_woodford_2010_credit_spreads_monetary_policy_pdftotext.txt` | 126888 | usable text witness; pdftotext emitted xref warning but output exists |
| `CCF2012_LSAP` | `04_text_extracts/chen_curdia_ferrero_2012_large_scale_asset_purchases_pdftotext.txt` | 97200 | usable text witness |
| `CFP2017_TARGET_LONG_RATES` | `04_text_extracts/carlstrom_fuerst_paustian_2017_targeting_long_rates_pdftotext.txt` | 61191 | usable text witness |
| `DNEFK_GREAT_ESCAPE` | `04_text_extracts/del_negro_eggertsson_ferrero_kiyotaki_great_escape_pdftotext.txt` | 88528 | usable text witness |
| `SIMS_WU_2019_TOOLKIT` | `04_text_extracts/sims_wu_2019_central_banks_toolkit_pdftotext.txt` | 8938 | short but nonempty text witness |
| `WOODFORD1998_PUBLIC_DEBT_PRICE_LEVEL` | `04_text_extracts/woodford_1998_public_debt_price_level_pdftotext.txt` | 149215 | usable text witness |

## Reading Gate Consequence

MS00C must not count any paper as read from these extracts alone. For every primary paper, a later
PI reading note must inspect model primitives, assumptions, equations, appendices, solution or
inference method, code evidence, and mapping to the BGS benchmark lane.
## MS00B Source-Identity Repair: GK2011

During MS00B citation closure, the artifact registered as
`GK2011_NBER_W15275` was inspected and found to be a wrong-paper misfetch:
the title page and text extract identify Demirguc-Kunt and Levine,
`Finance and Inequality: Theory and Evidence`, NBER Working Paper 15275.
It must not be counted as Gertler-Karadi reading evidence.

A corrected public PDF was downloaded on 2026-05-29 and registered as
`GK2011_JME_UNCONVENTIONAL_POLICY`.

```text
PDF sha256: 8889afc047572096299b53eb33dc21ce3b96b41e1c3db7506c3c803bc248e41e
pdftotext sha256: 36fa3fd45ad957ec3150d1ccd0682981b5081ab3e947ae44514a2ddd02ed2af6
layout pdftotext sha256: 5386cf0949ff7a6d8db80666f31c580cea97858af5ac5bcbbe1155560c4b68b5
identity checks: title metadata says "A model of unconventional monetary policy"; extract contains Gertler/Karadi, DSGE intermediaries, balance-sheet constraints, central bank credit policy, and JME 58 (2011) 17-34.
```
