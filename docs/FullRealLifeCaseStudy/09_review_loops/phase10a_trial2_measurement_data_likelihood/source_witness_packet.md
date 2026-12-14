# Trial-2 Measurement/Data/Likelihood Source Witness Packet

Date: 2026-05-17
Target class: `chapter_package_candidate`
Objective class: `research_salvage`
Iteration: Phase 10a Trial-2 substantive iteration 5 of 10

## Purpose

This packet records the data and measurement witnesses. The goal is to distinguish final-data
observation, static transform-script evidence, measurement-equation mapping, and production
likelihood readiness.

## Witnesses

| ID | Grade | Path/source | Object | Evidence use |
| --- | --- | --- | --- | --- |
| `W-DATA-CSV` | A | `docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv` | final author estimation CSV | row-level final-data witness |
| `W-DATA-SCRIPT` | A | `docs/FullRealLifeCaseStudy/00_sources/projectlib_qe_bgs_load_data.m` | MATLAB data construction script | static transform and source-semantics witness |
| `W-SOURCE-MANIFEST` | A | `docs/FullRealLifeCaseStudy/00_sources/source_manifest.md` | hashes and caveats | fixture provenance |
| `W-YAML-OBS` | A | `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml`, lines 146-157 | YAML observable equations | measurement-equation witness |
| `W-OBS-CONTRACT` | B | `docs/AIpostdoc/run_records/phase10a_postdoc_round_05/observable_contract_corrected.md` | corrected observable contract | prior bug fix and mapping table |
| `W-DATA-PROP` | B | `docs/FullRealLifeCaseStudy/04_proposition_packets/measurement_data_likelihood_proposition_packet.md` | proposition packet | final-data and non-readiness propositions |
| `W-ITER09-DATA` | B | `docs/FullRealLifeCaseStudy/08_reports/tree_search_iteration_9_safe_action_queue_report.md` | safe-action queue report | data/script semantics summary |

## Direct CSV Check In This Iteration

Command:

```text
python3 - <<'PY'
import csv, hashlib
from pathlib import Path
p=Path('docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv')
raw=p.read_bytes()
print('sha256', hashlib.sha256(raw).hexdigest())
text=raw.decode('utf-8-sig')
reader=csv.reader(text.splitlines(), delimiter=';')
rows=list(reader)
print('rows_including_header', len(rows))
print('columns', len(rows[0]))
print('header', rows[0])
print('first_data', rows[1])
print('last_data', rows[-1])
blank=[0]*len(rows[0])
for r in rows[1:]:
    for i,v in enumerate(r):
        if v.strip()=='' or v.strip().lower()=='nan':
            blank[i]+=1
print('blank_by_col', dict(zip(rows[0],blank)))
PY
```

Observed:

```text
sha256 bd2a9936859b6106d4aca0b678cd7b34b856be293163022b94513a5344b55346
rows_including_header 188
columns 17
first_data 1-apr-73
last_data 01-Oct-2019
blank_by_col all zero
```

## Final CSV Columns

```text
date, GDP, Cons, Inv, Lab, Hours, Infl, Wage, FFR, CB_Bonds, CB_Loans, CBL,
CB_Bonds_10Y, BAASpread, GZSpread, ACMTP10, R10obs
```

## YAML Observable Columns

```text
GDP, Cons, Inv, Lab, Infl, Wage, FFR, CB_Bonds_10Y, CBL, CB_Loans, GZSpread
```

## Static Script Semantics

The script witness records:

- sample start `01-Jan-1973` and end `01-Oct-2019`;
- one observation is lost due to growth-rate differences;
- quarterly, monthly, weekly, and daily sources are retimed to quarterly frequency;
- weekly and SOMA missing values are filled with constant zero before quarterly aggregation;
- monthly/daily/GZ/ACM series use `rmmissing` after retiming;
- GDP, consumption, investment, inflation, wage, and several financial variables are transformed
  into percent growth, quarterly rates, or ratios to GDP;
- `CB_Bonds` before 2003Q1 is set to 5.5 then demeaned by 5.5;
- the final table is written as `BGS_est_data.csv`.

## Witness Conflicts And Gaps

- The final CSV includes extra columns not listed in the YAML observables: `Hours`, `CB_Bonds`,
  `BAASpread`, `ACMTP10`, and `R10obs`.
- The final CSV column order differs from the script's written table order around `CB_Loans`,
  `CBL`, and `CB_Bonds_10Y`; the corrected observable contract records the observed final CSV
  order.
- Static script inspection is not raw-source transform parity.
- Final CSV blank-cell count does not prove production missing-data policy.
- No measurement covariance or solved-model state ordering is available.

## Forbidden Witness Use

- Do not claim raw-source data reproduction from final CSV inspection.
- Do not claim production likelihood/filter readiness from measurement formulas.
- Do not silently drop extra final-CSV columns.
- Do not accept missing-data transformations without explicit policy and raw-source parity.
