# D35 Local Check Record

Date: 2026-06-18

## Structural Checks

| check | result |
| --- | --- |
| D35 plan exists | PASS |
| D35 package exists | PASS |
| Generated `.mod` is package-local | PASS |
| Stored BGS YAML edited | NO |
| Source candidate family edited | NO |
| Benchmark default changed | NO |
| Activated `.mod` uses short Dynare-safe filename after first filename-length failure | PASS |
| `phi_qeb = phi_qek = 0.5` appears only in D35 activated copy | PASS |
| D23-style ZLB bind/relax adapter present | PASS |
| Shock block declares `var e_r` | PASS |
| Shock block does not declare `var e_qe_b` or `var e_qe_k` | PASS |

## Runtime Checks

| check | result |
| --- | --- |
| parser exit | `0` |
| Dynare exit | `0` |
| result file exists | PASS |
| extraction status | `EXTRACT_OK` |
| ZLB binding count | `3` |
| first binding period | `1` |
| max clamp error | `2.88657986402541e-15` |
| policy gap at first binding positive | PASS |
| `eps_qe_b_GDP_p1` positive | PASS |
| `eps_qe_k_GDP_p1` positive | PASS |
| direct QE shock contamination absent | PASS |

## Local Verdict

```text
D35_LOCAL_CHECKS_PASS_WITH_LIMITS
```

