# CH-DATA-01 Measurement/Data Chapter Package Deepening

Date: 2026-05-18
Target class: `chapter_package`
Objective class: `research_salvage`

## Controller Header

```text
node_id: CH-DATA-01
parent_id: ON-DATA-01
target_chapter: Measurement, data, and likelihood target
chapter_completion_impact: upgrades final CSV/YAML/script facts into a reader-facing partial
  chapter package and precise blocked work queue
chapter_package_requirements_advanced: model background; final-data contract; YAML observable
  subset proof; missingness non-implication; likelihood gate ladder; blocked tests
chapter_package_requirements_missing: raw-source parity; extra-column policy; measurement
  covariance; state-observable ordering
chapter_readiness_before: partial_blocked_final_csv_contract
chapter_readiness_after: partial_chapter_package_accepted_with_raw_parity_and_likelihood_blocked
depth: 2
max_depth: 4
local_round_budget: 5
parent_chapter_gap: final CSV facts existed but did not yet backpropagate into chapter-readiness
  matrix under the new governance
selection_score: 16
rounds_used: 5
disposition: partial_chapter_package_accepted_with_expanded_data_children
```

## Round 1: Evidence And Hypotheses

Primary witnesses:

- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_measurement_data_likelihood/chapter_package_candidate.md`;
- `docs/FullRealLifeCaseStudy/03_research_dossiers/measurement_data_likelihood/chapter_dossier.tex`;
- `docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv`;
- `docs/FullRealLifeCaseStudy/00_sources/projectlib_qe_bgs_load_data.m`;
- `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml`;
- previous node `ON-DATA-01_data_measurement_contract.md`.

Known final-data facts:

```text
sha256: bd2a9936859b6106d4aca0b678cd7b34b856be293163022b94513a5344b55346
rows_including_header: 188
data_rows: 187
columns_including_date: 17
first_date: 1-apr-73
last_date: 01-Oct-2019
```

Hypothesis worlds:

| World | Statement | Status |
| --- | --- | --- |
| `DATA-CH-W1-FINAL-CSV-CONTRACT` | final CSV facts are admissible final-data witnesses | admitted |
| `DATA-CH-W2-YAML-SUBSET` | YAML observables are a subset of final CSV columns | admitted |
| `DATA-CH-W3-EXTRA-COLUMN-VARIANT` | extra CSV columns support excluded/auxiliary/variant use | expanded |
| `DATA-CH-W4-RAW-PARITY` | raw-source transform parity is proven | rejected current claim |
| `DATA-CH-W5-LIKELIHOOD-READY` | production likelihood/filter readiness is proven | rejected current claim |

## Chapter Model/Data Background

The data chapter sits between the economic model and any empirical claim. BGS model variables
become observables only after a measurement contract chooses transformations, timing, units, date
windows, missingness policy, and observable ordering. That contract is high stakes here because the
final CSV contains more series than the YAML observable block consumes. A researcher must know
whether those extra series are excluded, auxiliary diagnostics, alternate observables, or remnants
of a broader construction.

This chapter separates four layers:

1. final artifact facts: what the checked CSV actually contains;
2. static script semantics: what the data script appears to intend;
3. raw-source parity: whether the raw-source pipeline can reproduce the checked CSV;
4. likelihood readiness: whether a solved model and measurement object are sufficient for a
   filter.

Only the final artifact facts and part of the static script semantics are admitted. Raw parity and
likelihood readiness remain blocked.

## Round 2: Derivations And Non-Implication Tests

Proposition 1: final CSV facts are admissible as final-data witness claims.

Evidence. The Trial-2 measurement candidate records the exact file properties: hash, line count,
column count, first/last date, and absence of literal blank/NaN cells
(`phase10a_trial2_measurement_data_likelihood/chapter_package_candidate.md`, lines 68-90).

Proposition 2: YAML observables are a subset of final CSV columns.

Proof. The YAML observable set is:

```text
GDP, Cons, Inv, Lab, Infl, Wage, FFR, CB_Bonds_10Y, CBL, CB_Loans, GZSpread.
```

The final CSV additionally contains:

```text
Hours, CB_Bonds, BAASpread, ACMTP10, R10obs.
```

The package records this mapping at lines 92-117 of the Trial-2 measurement candidate. Therefore
the YAML observable block does not exhaust the final CSV panel.

Proposition 3: final CSV inspection does not prove raw-source transform parity.

Proof. Let `T(raw, policy)` denote the transformation pipeline and `Y` the final CSV. Observing
`Y` and static script text does not prove `T(raw, policy) = Y`, because raw sources, vintages,
units, frequency conversion, missingness decisions, and row drops are not replayed. This is the
same logical proof recorded in the Trial-2 candidate at lines 119-141.

Proposition 4: production likelihood remains blocked.

Proof. A real-data likelihood/filter needs a solved model transition, state order, observable
order, observation function, measurement covariance, missingness policy, parameter vector, and
reference likelihood target. The current evidence admits final data and partial measurement
mapping only, so production likelihood is blocked.

### Competing-World Interpretation

`DATA-CH-W1-FINAL-CSV-CONTRACT` is useful because it gives future runs a stable artifact with known
hash, columns, dates, and row count.

`DATA-CH-W2-YAML-SUBSET` narrows the likelihood question: a YAML-driven estimation run should not
silently consume every final CSV column. It should consume the YAML observable set unless a variant
contract explicitly says otherwise.

`DATA-CH-W3-EXTRA-COLUMN-VARIANT` remains open. `Hours`, `CB_Bonds`, `BAASpread`, `ACMTP10`, and
`R10obs` may be auxiliary witnesses, alternative observables, or unused construction remnants.

`DATA-CH-W4-RAW-PARITY` is rejected only as a current claim. It becomes a child node because replay
or verification of the raw transformation graph is the route from static script semantics to
production data readiness.

`DATA-CH-W5-LIKELIHOOD-READY` is rejected because a filter needs both a model state-space object
and a measurement object. The final CSV gives neither by itself.

## Round 3: Provisional Disposition And Children

Admitted local subclaims:

1. Final CSV facts are stable and admissible as final-data witness facts.
2. YAML observables are a strict subset of final CSV columns.
3. Zero final blanks do not prove no missing-data policy.
4. Raw-source parity and production likelihood readiness are rejected as current claims.

Expanded child nodes:

| Child node | Reason |
| --- | --- |
| `CH-DATA-01a-RAW-SOURCE-PARITY` | replay or witness raw-source transformation graph when allowed |
| `CH-DATA-01b-EXTRA-COLUMN-POLICY` | classify extra CSV columns as excluded, auxiliary, or variant |
| `CH-DATA-01c-MEASUREMENT-COVARIANCE` | specify covariance or zero-error policy |
| `CH-DATA-01d-STATE-OBSERVABLE-ORDER` | bind observables to a solved branch state vector |

## Round 4: Chapter Integration And `.mod` Implications

Chapter-package status:

```text
partial_chapter_package_accepted_with_precise_blockers
```

This chapter can teach an academic reader the difference between final-data facts, static-script
semantics, raw-source parity, observable-set choice, and likelihood readiness. It cannot support a
production empirical claim.

`.mod` implications:

- no diagnostic `.mod` candidate is created by this node;
- data child nodes constrain future `.mod` promotion via `data_contract` and
  `likelihood_readiness` badges;
- every implementation-relevant branch must cite the included/excluded observable list before
  likelihood work.

### Implementation Implications

State-observable ordering:

- A branch cannot be likelihood-tested until its state vector and observable vector are explicitly
  ordered.
- The YAML observable order is the default candidate order, but extra CSV columns must be excluded
  or assigned to a named variant before use.

Covariance policy:

- The chapter does not admit a measurement covariance.
- A zero-measurement-error policy would be a modeling assumption, not an implication of the data
  file.
- Future likelihood work must state whether each observable has measurement error and how the
  covariance is parameterized.

Excluded-column policy:

- `Hours`, `CB_Bonds`, `BAASpread`, `ACMTP10`, and `R10obs` cannot be silently dropped or silently
  included.
- Each must receive one of: `excluded_from_baseline`, `auxiliary_diagnostic`,
  `variant_observable`, or `source_only_witness`.

## Round 5: Review, Codex Response, And Backpropagation

Claude review target: `chapter_package`.

Expected review question:

> Does this node provide a self-contained partial measurement/data chapter package while preserving
> raw-source parity, covariance, state-order, likelihood, and TFP blockers?

Codex self-audit:

- Thesis-grade substance added: yes, as partial chapter package with precise blockers.
- Earlier phase invalidated: none.
- Downstream phase requiring rerun: Phase 10 should synthesize data claims as partial/blocked, not
  empirical readiness.

Backpropagation:

```text
chapter_readiness_before: partial_blocked_final_csv_contract
chapter_readiness_after: partial_chapter_package_accepted_with_raw_parity_and_likelihood_blocked
remaining_gap: raw parity, extra columns, covariance, state-observable order
next_selected_child: CH-TFP-01
```

Tool-design requirement:

```text
original_failure: data semantics were recorded but not enforced as likelihood gates
attempted_remedy: split final CSV facts, YAML subset, raw parity, and likelihood readiness
result_of_remedy: partial chapter package can be accepted without empirical overclaim
remaining_failure: raw-source replay and covariance policy need tooling
owner_mcp_or_skill: future DataMCP plus DynareMCP measurement-contract bridge
schema_or_api_need: data_contract schema with final_artifact, static_script, raw_parity,
  observable_policy, covariance_policy, and likelihood_gate fields
motivating_case_artifact: docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv
proposed_acceptance_test: likelihood readiness returns blocked unless state order, observable
  order, covariance, missingness, and raw/source status fields are populated
```
