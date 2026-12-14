# BGS Foundation v2 Literature And Code Evidence

Date: 2026-05-25

Authority status: evidence summary only. Exact row IDs are in the substrate registries.

## Evidence Table

| evidence_class | source/code IDs | concrete evidence | admitted_use | not_admitted |
| --- | --- | --- | --- | --- |
| Primary canonical paper | SRC-001 | GI Section 2 OBC regime logic; Section 5 NK/ZLB model and lower-bound rule. | Baseline exposition for NK/ZLB/OBC. | BGS QE/banking correctness. |
| Primary code/docs | SRC-002, CODE-001, CODE-002 | `Equations.tex`, `dnk.mod`, `dnk_zlb.mod`, `runsim_dnk.m`. | Source-to-code correspondence with no-run caveat. | Local executable run claim. |
| QE extension paper | SRC-003 | Sims-Wu Eqs. (3.1)-(3.6), (5.1). | QE and endogenous QE extension map. | Primary foundation status. |
| Medium-scale extension paper | SRC-004 | SW Eqs. (1)-(3), (10), (12)-(14). | Habit, investment, price/wage, and policy extension map. | OBC executable baseline. |
| Project paper and code witness | SRC-005, CODE-003, CODE-004 | BGS paper/YAML/diagnostic branch witnesses. | Project-specific variation and gap mapping. | Canonical baseline or corrected model. |

## No-Run Statement

No pydsge, Dynare, MCMC/HMC, posterior, or likelihood jobs were run. External code is
`cited_not_run`.
