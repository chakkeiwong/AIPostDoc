# ON-DATA-01 Raw-Source Data Parity And Measurement Contract Frontier

Date: 2026-05-18
Target class: `evidence_docket`
Objective class: `research_salvage`
Status: `admitted_final_csv_contract_raw_parity_blocked`

## Controller Header

```text
node_id: ON-DATA-01
parent_id: phase10_stop_certificate_2026_05_17
research_question: Can final-data, static-script, YAML-observable, and likelihood-readiness
  questions be separated into an honest measurement contract?
selection_score: 13
round_budget: 3
rounds_used: 3
disposition: admitted_final_csv_contract_raw_parity_blocked
```

## Round 1: Evidence And Hypotheses

Evidence read:

- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_measurement_data_likelihood/chapter_package_candidate.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_measurement_data_likelihood/proof_obligation_ledger.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_measurement_data_likelihood/source_witness_packet.md`
- `docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv`
- `docs/FullRealLifeCaseStudy/00_sources/projectlib_qe_bgs_load_data.m`
- `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml`

Commands run in this node:

```text
sha256sum docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv
wc -l docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv
head -n 2 docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv
tail -n 1 docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv
sed -n '139,157p' docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml
sed -n '139,245p' docs/FullRealLifeCaseStudy/00_sources/projectlib_qe_bgs_load_data.m
```

Witness summary:

- Final CSV hash:
  `bd2a9936859b6106d4aca0b678cd7b34b856be293163022b94513a5344b55346`.
- Final CSV has 188 lines including header and 17 semicolon-delimited columns.
- First row: `1-apr-73`.
- Last row: `01-Oct-2019`.
- YAML observables include 11 named observables: `GDP`, `Cons`, `Inv`, `Lab`, `Infl`, `Wage`,
  `FFR`, `CB_Bonds_10Y`, `CBL`, `CB_Loans`, and `GZSpread`.
- Final CSV contains additional columns not in the YAML observable block: `Hours`, `CB_Bonds`,
  `BAASpread`, `ACMTP10`, and `R10obs`.
- The MATLAB script shows growth-rate differencing, frequency conversion, `fillmissing`,
  `rmmissing`, and final table construction.

Hypothesis worlds:

| World | Statement | Current status |
| --- | --- | --- |
| `DATA-W1-FINAL-CSV-WITNESS` | final CSV facts are admissible as a fixed data artifact | `admitted` |
| `DATA-W2-STATIC-SCRIPT-SEMANTICS` | script text is a witness for intended transformations | `admitted_static_only` |
| `DATA-W3-YAML-OBS-SUBSET` | YAML observables are a subset of final CSV columns | `admitted` |
| `DATA-W4-FULL-PANEL-VARIANT` | extra CSV columns could support auxiliary or variant observables | `expanded_child` |
| `DATA-W5-RAW-SOURCE-PARITY` | current artifacts prove raw-source reproduction | `rejected_currently` |
| `DATA-W6-LIKELIHOOD-READY` | current artifacts are enough for production likelihood/filter work | `rejected_currently` |

## Round 2: Contract And Non-Implication Tests

### Final CSV Contract

The admitted final-data contract is:

```text
file: docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv
sha256: bd2a9936859b6106d4aca0b678cd7b34b856be293163022b94513a5344b55346
delimiter: semicolon
rows_including_header: 188
first_data_date: 1-apr-73
last_data_date: 01-Oct-2019
columns:
  date, GDP, Cons, Inv, Lab, Hours, Infl, Wage, FFR, CB_Bonds, CB_Loans, CBL,
  CB_Bonds_10Y, BAASpread, GZSpread, ACMTP10, R10obs
```

This is a final-data witness. It is not raw-source parity.

### YAML Observable Subset

YAML maps:

```text
GDP, Cons, Inv, Lab, Infl, Wage, FFR, CB_Bonds_10Y, CBL, CB_Loans, GZSpread
```

Therefore the candidate measurement contract must explicitly classify:

```text
included_observables:
  GDP, Cons, Inv, Lab, Infl, Wage, FFR, CB_Bonds_10Y, CBL, CB_Loans, GZSpread
extra_final_csv_columns:
  Hours, CB_Bonds, BAASpread, ACMTP10, R10obs
```

The extra columns are not errors by themselves. They require a variant-use, auxiliary-diagnostic, or
excluded-column decision before likelihood work.

### Raw-Source Parity Non-Implication

Let `T(raw, policy)` denote the MATLAB transformation pipeline and `Y` denote the final CSV.
Current evidence observes `Y` and script text, but does not execute `T` on declared raw source
vintages. Therefore current evidence does not prove:

```text
T(raw, policy) = Y.
```

The script also includes `fillmissing` and `rmmissing`, so zero literal blanks in the final CSV
cannot prove that missing-data policy is irrelevant.

### Likelihood Readiness Non-Implication

A likelihood/filter contract still needs:

- solved transition/state vector for each candidate model world;
- observable ordering tied to that state vector;
- measurement equation matrix or function;
- measurement covariance or explicit zero-measurement-error policy;
- missing-data policy;
- parameter/calibration vector;
- reference likelihood/filter target.

None of these are admitted by the final CSV alone.

## Round 3: Dossier Packet And Disposition

Admitted local subclaims:

1. The final CSV is a stable final-data witness with fixed hash, columns, line count, and endpoints.
2. Static script inspection provides transformation-intent evidence, including frequency conversion,
   growth differencing, fill/drop operations, and final table construction.
3. YAML observables are a strict subset of the final CSV columns.
4. Final CSV observation and zero final blanks do not prove raw-source parity or missingness
   irrelevance.

Rejected worlds:

- `DATA-W5-RAW-SOURCE-PARITY`, rejected as a current claim because raw sources/vintages and pipeline
  execution are not validated.
- `DATA-W6-LIKELIHOOD-READY`, rejected as a current claim because solved state-space and measurement
  covariance gates are absent.

Expanded child nodes:

| Child node | Reason |
| --- | --- |
| `ON-DATA-01a-RAW-SOURCE-PARITY` | collect or identify raw sources, vintages, and replay the transformation graph when allowed |
| `ON-DATA-01b-EXTRA-COLUMN-POLICY` | decide whether extra CSV columns are excluded, auxiliary, or variant observables |
| `ON-DATA-01c-MEASUREMENT-COVARIANCE` | specify covariance/zero-error policy by candidate model world |
| `ON-DATA-01d-STATE-OBSERVABLE-ORDER` | bind observable order to a solved state vector before likelihood work |

`.mod` candidate/no-mod decision:

- No `.mod` candidate is created for this node. Data contracts constrain future model-world
  candidates but do not themselves define a dynamic model.

Disposition:

```text
admitted_final_csv_contract_raw_parity_blocked
```

Forbidden claims:

- raw-source data reproduction;
- production likelihood/filter readiness;
- TFP data readiness;
- silently dropping or using extra CSV columns;
- zero final blanks implies no missing-data policy.

Tool-design lesson:

The workflow needs a DataMCP or data-contract skill that can distinguish final artifact facts,
static script semantics, raw-source parity, observable subset decisions, covariance policy, and
likelihood readiness. Without that separation, agents either overclaim empirical readiness or freeze
despite useful final-data witnesses.
