# Leeper--Walker--Yang Fiscal-Foresight Materials

Date captured: 2026-07-17

Status: `OFFICIAL_FINAL_SUPPLEMENT_AND_CODE_STATICALLY_INSPECTED_ANALYTICAL_PRECURSOR_TECHNICALLY_READ_NO_EXECUTION`

## Source And Version Contract

The final article is Eric M. Leeper, Todd B. Walker, and Shu-Chun Susan Yang,
"Fiscal Foresight and Information Flows," *Econometrica* 81(3), 1115--1145,
2013, DOI `10.3982/ECTA8337`. The final main text is closed on the checked
Wiley route. The public Econometric Society article page supplies final identity,
pagination, abstract, and two official supplements.

Technical evidence is deliberately version-separated:

- the final article page controls final identity and the published headline
  claims;
- the 2008 NBER paper, *Fiscal Foresight: Analytics and Econometrics*, controls
  the analytically inspected equations, noninvertibility derivation, and formal
  narrative-identification discussion;
- the official 2013 supplement controls the final article's RBC and medium-scale
  New Keynesian model descriptions, calibration/estimation details, data,
  present-value and Granger-causality examples, municipal-bond analysis, and
  narrative simulations;
- the official replication archive controls statements about implemented model
  structure and static code paths only.

The 2008 equations and results are not silently attributed to the inaccessible
2013 main text. No final-main-text equation number, table magnitude, wording,
or source-version equivalence is claimed unless the public final supplement or
article page establishes it.

## Durable Files

| File | Role | SHA-256 |
| --- | --- | --- |
| `econometric_society_article_page_2026_07_17.html` | public final identity, abstract, and official supplement links | `08c7c180542fe1fcda5b64dcd361d4ef5bae8acc1c8fabd18f4541a8159e4b74` |
| `leeper_walker_yang_2013_econometrica_official_supplement.pdf` | 32-page final-model and empirical supplement | `ff8305a128e4f2b81e83476599c459a30b6c6dc6892b5dde234b083f71df71f2` |
| `leeper_walker_yang_2013_econometrica_official_replication.zip` | official 59-entry MATLAB/data archive | `6419b4e32d1b0e612a843ae2025ac44283f6445f79f05c65fb642a116e3b184f` |
| `official_replication_archive_inventory.txt` | static archive inventory | generated from the official ZIP without executing code |
| `leeper_walker_yang_2008_fiscal_foresight_analytics_econometrics_nber_w14028.pdf` | 48-page analytical precursor | `9acf56bac4226171a88c099e23b298b2986c2872e92c403ff55827ba5941e2cb` |
| `leeper_walker_yang_2008_fiscal_foresight_analytics_econometrics_iu_working_paper.pdf` | independent 47-page working-paper lineage copy | `669c2fb77af7d3fc8e2a65e6bf455bd814a8363e08ef80eb0ea90535eafa0368` |

The NBER PDF has a malformed cross-reference table: the Unix `file` utility
reports only its first object span, while `pdfinfo` reconstructs 48 pages and
`pdftotext` extracts the full paper and appendices. The independent Indiana
copy provides a second complete lineage witness. This parser warning is not
treated as loss of substantive pages.

Searchable extracts are stored at:

- `04_text_extracts/leeper_walker_yang_2008_fiscal_foresight_analytics_econometrics_layout.txt`, SHA-256 `295d3a8faffd2e45433d851ca068553130ed1b5ac5a3cec1c78cfdd37d7d6665`;
- `04_text_extracts/leeper_walker_yang_2013_official_supplement_layout.txt`, SHA-256 `01d2338483e67835aba9d937ecf9b6e10bd626bb8ac5168e9c8714d80b799aa8`.

## Official Routes

- article page: `https://www.econometricsociety.org/publications/econometrica/2013/05/01/fiscal-foresight-and-information-flows`
- DOI: `https://doi.org/10.3982/ECTA8337`
- official code/data archive: article-page relative path
  `/supp/8337_data_and_programs_0.zip`
- official supplement: article-page relative path
  `/supp/8337_extensions_0.pdf`
- analytical precursor: `https://doi.org/10.3386/w14028`

## Static Code Audit

The official archive passed `unzip -t`. It contains 59 entries and 2,198,471
uncompressed bytes. Nothing was executed or installed. The package contains:

- an RBC model and a New Keynesian identified-VAR arm comparing true and
  econometrician-recovered tax multipliers;
- a New Keynesian posterior-mode estimation arm using ten observables over
  1984Q1--2007Q4;
- `gensys`, state-space/Kalman routines, posterior-mode optimization, data, and
  an invertibility diagnostic;
- four coded information-flow processes plus a no-foresight branch: a smooth
  six-quarter legislative lag, a six-quarter lag weighted toward quarters 4--6,
  an eight-quarter perfect-foresight implementation lag, and a two-quarter
  perfect-foresight implementation lag;
- `invertest_abcd.m`, which implements the Fernandez-Villaverde--Rubio-Ramirez--
  Sargent--Watson state-space eigenvalue condition;
- seeded posterior-mode estimation (`rand` and `randn` state 26) from ten
  starting points.

There is no Dynare `.mod`, procurement record, industry model, or industry
network in the archive. The README misspells the paper title and one author's
name, but the official article attachment, folder structure, and model files
unambiguously identify the intended article. Those typos are recorded rather
than silently used as source metadata.

## Scientific Boundary

The package shows that foresight can make a finite-observable statistical
innovation differ from the structural news observed by agents. It does not show
that every anticipated-policy design is invalid, that a particular procurement
clock is the true information date, or that a financial/forecast variable is
automatically a valid instrument. Those conclusions depend on an explicit
information-flow process and an empirical spanning/exclusion argument.

No code, estimation, impulse response, multiplier, present-value test,
Granger-causality test, or municipal-bond result was reproduced.

