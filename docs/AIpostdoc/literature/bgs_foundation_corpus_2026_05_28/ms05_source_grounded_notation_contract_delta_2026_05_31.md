# MS05 Source-Grounded Notation Contract Delta

Date: 2026-05-31
Micro-step: `MS05 explanatory delta`
Corpus: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`

## Authority Boundary

```text
Certification scope: MS05 delta local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, executable validation, benchmark-completion claims,
product-capability claims.
Required next frontier: MS06 explanatory delta and explanatory_derivation_delta_review.
```

This delta records only notation needed by the 38 new GK2013 explanatory units. Most symbols reuse
accepted MS05 rows; the new rows below cover compact source expressions that were previously only
summary obligations or generic primitives.

## Delta Metadata

| field | value |
| --- | --- |
| prior notation rows | 103 |
| new notation rows | 8 |
| candidate total notation rows | 111 |
| source basis | `ms04_source_equation_inventory_delta_2026_05_31.md` |
| extension boundary | all new notation belongs to primary GK2013 mechanism/closure |

## Delta Notation Rows

| notation_id | symbol | project_definition | source_id | source_equation_ids_or_locations | role | source_symbol_if_different | transformation_or_renaming | units_or_timing | code_alignment_id_or_certificate | first_allowed_use |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `NOT-BGS-D104` | `i` in banker-value summation | Forward horizon index in the banker value recursion; distinct from nominal rate `i_t`. | `SRC-BGS-001` | `SEQ-GK2013-D069`; `SEQ-GK2013-D070` | `primary_gk2013_parameter_or_operator` | summation index `i` | disambiguates from policy-rate notation. | horizon index from `t+1` onward | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | MS06 delta derivations only |
| `NOT-BGS-D105` | `partial V/partial n` | Marginal value of banker net worth. | `SRC-BGS-001` | `SEQ-GK2013-D074`; `SEQ-GK2013-D075`; `SEQ-GK2013-D076` | `primary_gk2013_economic_state_or_control` | `\partial V_t/\partial n_t` | derivative token for audit rows. | value derivative at bank date | `ALIGN-009` | MS06 delta derivations only |
| `NOT-BGS-D106` | `lambda=0` | Slack incentive-constraint case. | `SRC-BGS-001` | `SEQ-GK2013-D080` | `semantic_flag` | `\lambda_t=0` | regime flag, not standalone displayed equation. | period `t` regime | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | MS06 delta claim obligations only |
| `NOT-BGS-D107` | `lambda>0` | Binding incentive-constraint case. | `SRC-BGS-001` | `SEQ-GK2013-D081`; `SEQ-GK2013-D082` | `semantic_flag` | `\lambda_t>0` | regime flag, not standalone displayed equation. | period `t` regime | `ALIGN-003` | MS06 delta claim obligations only |
| `NOT-BGS-D108` | `f(I/I_-)` | Investment adjustment-cost function in capital-producer objective and resource constraint. | `SRC-BGS-001` | `SEQ-GK2013-D100`; `SEQ-GK2013-D101`; `SEQ-GK2013-D105` | `primary_gk2013_parameter_or_operator` | `f(I_t/I_{t-1})` | compact adjustment-cost token. | period `t` and lagged investment | `ALIGN-016`; `ALIGN-020` | MS06 delta derivations only |
| `NOT-BGS-D109` | `gamma` | Calvo probability of not adjusting price. | `SRC-BGS-001` | `SEQ-GK2013-D103` | `primary_gk2013_parameter_or_operator` | `\gamma` | none | structural pricing parameter | `ALIGN-017` | MS06 delta derivations only |
| `NOT-BGS-D110` | `mu` | Desired markup in retail reset-price FOC. | `SRC-BGS-001` | `SEQ-GK2013-D103` | `primary_gk2013_parameter_or_operator` | `\mu = 1/(1-1/\epsilon)` | compact markup token. | structural markup | `ALIGN-017` | MS06 delta derivations only |
| `NOT-BGS-D111` | `Phi` with LSAP costs | Resource cost of central-bank intermediation. | `SRC-BGS-001` | `SEQ-GK2013-D105`; prior `SEQ-GK2013-040` | `primary_gk2013_policy_or_market_object` | `\Phi_t` | refines prior `NOT-BGS-069` for LSAP cost role. | period `t` resource cost | `ALIGN-020`; `ALIGN-012` | MS06 delta derivations only |

## Ambiguity Controls

| ambiguous token | required disambiguation before displayed use |
| --- | --- |
| `i` | `NOT-BGS-D104` is a summation index in banker value; `NOT-BGS-064` is the nominal policy rate. |
| `lambda` | `NOT-BGS-D106` and `NOT-BGS-D107` are regime flags; `NOT-BGS-034` is the incentive-constraint multiplier. |
| `Phi` | `NOT-BGS-D111` emphasizes LSAP/intermediation resource costs; prior `NOT-BGS-069` remains the general resource-cost wedge. |

## Delta Verdict

```text
MS05_EXPLANATORY_DELTA_READY_FOR_REVIEW
```
