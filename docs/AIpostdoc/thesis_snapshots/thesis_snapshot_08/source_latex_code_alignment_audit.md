# Snapshot 08 Source-LaTeX-Code Alignment Audit

Date: 2026-06-02
Artifact: `thesis_snapshot_08.tex`

## Displayed Equation Linkage

| label | source anchor | source equation/location | derivation/linkage | code/no-run status | verdict |
| --- | --- | --- | --- | --- | --- |
| `eq:s08-gk-sdf` | GK2013 | eq. 4; `FEQ-MS08-001` | `DER-DU-006` | `ALIGN-007` static/no-run | PASS |
| `eq:s08-gk-bank-balance` | GK2013 | eqs. 7--8; `FEQ-MS08-002` | `DER-DU-009`, `DER-DU-010` | `ALIGN-002`, `ALIGN-010` static/no-run | PASS |
| `eq:s08-gk-banker-value` | GK2013 | eq. 9; `FEQ-MS08-003` | `DER-DU-011` | `ALIGN-003` static/no-run | PASS |
| `eq:s08-gk-incentive` | GK2013 | eq. 10; `FEQ-MS08-004` | `DER-DU-012` | `ALIGN-003` static/no-run | PASS |
| `eq:s08-gk-bank-sdf` | GK2013 | eqs. 11 and 16; `FEQ-MS08-005` | `DER-DU-013`, `DER-DU-019` | `ALIGN-009` static/no-run | PASS |
| `eq:s08-gk-spreads` | GK2013 | eqs. 12--13; `FEQ-MS08-006` | `DER-DU-014`, `DER-DU-015` | `ALIGN-004`, `ALIGN-005` static/no-run | PASS |
| `eq:s08-gk-relative-spreads` | GK2013 | eq. 22; `FEQ-MS08-007` | `DER-DU-016`, `DER-DU-026` | `ALIGN-005` static/no-run | PASS |
| `eq:s08-gk-leverage` | GK2013 | eqs. 14--17; `FEQ-MS08-008`, `FEQ-MS08-009` | `DER-DU-017`, `DER-DU-018`, `DER-DU-020` | `ALIGN-003`, `ALIGN-012` static/no-run | PASS |
| `eq:s08-gk-net-worth` | GK2013 | eq. 18; `FEQ-MS08-010` | `DER-DU-021` | `ALIGN-010` static/no-run | PASS |
| `eq:s08-gk-cb-balance-sheet` | GK2013 | eqs. 19--20; `FEQ-MS08-011` | `DER-DU-022`, `DER-DU-023`, `DER-DU-024` | `ALIGN-012` static/no-run | PASS |
| `eq:s08-gk-qe-inequality` | GK2013 | eq. 21; `FEQ-MS08-012` | `DER-DU-025` | `ALIGN-012`, `ALIGN-004`, `ALIGN-005` static/no-run | PASS |
| `eq:s08-gk-household-arbitrage` | GK2013 | eqs. 23--25; `FEQ-MS08-013`, `FEQ-MS08-014` | `DER-DU-028`, `DER-DU-029`, `DER-DU-030` | `ALIGN-011`, `ALIGN-013`, `ALIGN-012` static/no-run | PASS |
| `eq:s08-gk-capital` | GK2013 | eq. 32; `FEQ-MS08-015` | `DER-DU-034` | `ALIGN-015` static/no-run | PASS |
| `eq:s08-bgs-notional-rate` | BGS extension | Appendix C/YAML policy rule; `EXTMAP-BGS-004` | `DER-DU-058`, `DER-DU-061` | `ALIGN-019`, `ALIGN-024` static/no-run | PASS_WITH_EXTENSION_BOUNDARY |
| `eq:s08-bgs-qe-quantities` | BGS extension | QE process witnesses; `EXTMAP-BGS-004`, `EXTMAP-BGS-006` | `DER-DU-058`, `DER-DU-062` | `ALIGN-012`, `ALIGN-022`, `ALIGN-024` static/no-run | PASS_WITH_EXTENSION_BOUNDARY |
| `eq:s08-bgs-endogenous-qe` | BGS extension | lower-bound-responsive QE witness; `EXTMAP-BGS-004` | `DER-DU-061` | `ALIGN-024` static/no-run | PASS_WITH_EXTENSION_BOUNDARY |

## Verdict

```text
16/16 displayed equations have source, derivation/linkage, and static code or no-run alignment.
```

This audit certifies traceability for the MS10 review package only. It does not certify executable
validation, BGS correctness, likelihood/posterior readiness, thesis progress, benchmark completion,
or AI-PostDoc product capability.
