# Hansen Phase 02 Derivation Obligation Ledger

Date: 2026-07-13

| derivation_obligation_id | Obligation | Source basis | Artifact | Status | Remaining veto |
| --- | --- | --- | --- | --- | --- |
| H85-DER-001 | derive factor prices | eq. (1), p. 314 text | `hansen_1985_derivations.md` | complete | runtime equation parse |
| H85-DER-002 | combine resource and capital laws | eqs. (2)-(3) | same | complete | none static |
| H85-DER-003 | center paper technology law and compare local log law | eq. (4), Section 4 | same | complete with source inconsistency | distribution identity forbidden |
| H85-DER-004 | expose divisible marginal utilities | eq. (5) | same | complete | none static |
| H85-DER-005 | derive divisible Euler and labor FOCs | eqs. (7)-(8) | same | complete | numerical solution pending |
| H85-DER-006 | derive linear aggregate leisure | eqs. (9), (10), (14) | same | complete | individual/aggregate claim boundary |
| H85-DER-007 | derive indivisible planner FOC | eqs. (13)-(14) | same | complete | numerical solution pending |
| H85-DER-008 | unpack full-insurance equivalence | Appendix (A.1)-(A.7) | same | complete | hidden-effort robustness forbidden |
| H85-DER-009 | derive common steady capital-hours ratio | footnote 15 | same | complete | local arithmetic check |
| H85-DER-010 | derive divisible steady hours | footnote 15 | same | complete | local arithmetic check |
| H85-DER-011 | derive indivisible steady hours | footnote 15 | same | complete | local arithmetic check |
| H85-DER-012 | solve exact equal-hours (h_0) condition | Section 4 equality statement | same | complete local numeric | printed rounding interpretation |
| H85-DER-013 | state exact HP objective | footnote 18; HP study copy | same | complete | endpoint implementation |
| H85-DER-014 | state Monte Carlo estimator | Table 1 note; Section 5 | same | complete | seeds/initialization unknown |
| H85-DER-015 | derive paper/code capital timing transform | eqs. (1), (3); Dynare manual | same | complete static | dual-timing numerical test |

Certification scope: Phase 02 source-led derivation prerequisite only.

Blocked downstream targets: exact numerical replication, proof of paper typo,
scientific truth, universal controller capability, product readiness, or
publication authority.

Required next frontier: accepted source-code alignment and a bounded executable
contract that tests the remaining numerical vetoes.

