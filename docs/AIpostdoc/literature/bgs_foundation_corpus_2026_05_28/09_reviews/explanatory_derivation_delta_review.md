# Explanatory Derivation Delta Review

Review target:

```text
explanatory_derivation_delta_review
```

## Identity

| field | value |
| --- | --- |
| Case or paper | BGS foundation corpus rerun |
| Corpus directory | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/` |
| Reader-understanding contract | `09_reviews/reader_understanding_contract.md` |
| Explanatory derivation delta plan | `09_reviews/explanatory_derivation_delta_plan.md` |
| Delta artifacts inspected | `08_foundation_model/ms04_ms06_explanatory_delta_derivation_notes.md`; `ms04_source_equation_inventory_delta_2026_05_31.md`; `ms05_source_grounded_notation_contract_delta_2026_05_31.md`; `ms06_derivation_obligation_ledger_delta_2026_05_31.md`; `09_reviews/ms04_ms06_explanatory_delta_status.md` |
| Prior substrate block gate | `foundation_substrate_block_gate.md` |
| Review date | 2026-05-31 |
| Reviewer | Claude Code round 01, recorded by Codex |
| Certification scope | `delta_substrate_only` |

## Required Checks

| check | evidence | verdict |
| --- | --- | --- |
| reader-understanding contract exists | `09_reviews/reader_understanding_contract.md` exists, predates delta rows, and is explicitly non-authoritative. | PASS |
| explanatory delta plan exists before row creation | `09_reviews/explanatory_derivation_delta_plan.md` records the 68-unit/28-derivation-ready starting state, human explanation gap, source families, not-padding rules, extension boundary, expected MS04/MS05/MS06 delta, and stop condition. | PASS |
| new units map to future explanation | `DU-069` through `DU-106` map to banker value, `Omega`, spread FOCs, aggregate bank constraint, net worth, LSAP purchase-effect inequality, household arbitrage limits, and minimal closure. | PASS |
| plain-language mechanism is clearer | Claude could retell why GK2013 is the benchmark, what SW supplies later, what BGS extends, and what remains missing. | PASS |
| source-grounded non-padding | 38/38 new units have GK2013 source locations, necessity, derivation role, notation linkage, alignment/no-code status, and not-padding verdicts. | PASS |
| primary mechanism not replaced | New count-building rows are GK2013 primary mechanism or minimal closure rows; no SW/BGS/method/OBC/EnKF/pydsge/posterior/MCMC/HMC/likelihood rows are added for count. | PASS |
| extension boundary preserved | GK2013 remains primary foundation; SW remains macro-backbone extension; BGS remains target extension; method/no-run rows remain boundaries. | PASS |
| no progress laundering | Acceptance is `EXPLANATORY_DERIVATION_DELTA_ACCEPTED_AS_SUBSTRATE_ONLY` and denies prose, Snapshot, executable, benchmark, thesis, and product-capability claims. | PASS |

## Plain-Language Mechanism Retell

Without audit IDs or private governance vocabulary:

```text
GK2013 is the benchmark because it gives the economic mechanism BGS needs: QE matters when banks
are balance-sheet constrained. Banks hold private securities and long-term government bonds using
net worth and deposits, but depositors will fund them only while banker continuation value is
large enough relative to divertible assets. When that incentive constraint binds, banks cannot
arbitrage away excess returns; net worth is scarce, spreads open, and asset prices affect
investment. Central-bank purchases matter because the central bank can absorb assets without the
same private balance-sheet constraint. Private-security purchases are stronger than government
bond purchases because the bond channel relaxes the bank constraint only through the weaker
Delta-scaled arbitrage friction.

SW supplies the later medium-scale macro chassis: habit, investment dynamics, utilization,
nominal rigidities, wage/price blocks, shocks, and observables. BGS extends the combined structure
with ZLB/OBC treatment, liquidity injections, Fed balance-sheet observables, and empirical
estimation/counterfactual machinery. What remains missing after this delta is the aggregate
substrate-gate rerun and later reader-facing foundation/model reconstruction; this delta is not
foundation prose or executable validation.
```

Retell verdict:

```text
PASS
```

## Failure Labels

```text
none
```

## Required Top-Level Verdict

```text
ACCEPT
EXPLANATORY_DERIVATION_DELTA_ACCEPTED_AS_SUBSTRATE_ONLY
Next frontier: rerun foundation_substrate_block_gate
```

## Non-Claims

```text
not thesis progress
not foundation readiness
not Snapshot authorization
not executable validation
not benchmark completion
not product-capability acceptance
not prose authorization
not posterior_likelihood_MCMC_HMC_authorization
```
