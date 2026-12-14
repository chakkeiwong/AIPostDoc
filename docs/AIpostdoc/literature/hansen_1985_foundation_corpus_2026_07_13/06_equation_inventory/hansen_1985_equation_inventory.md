# Hansen (1985) Equation And Protocol Inventory

Date: 2026-07-13

Status: PHASE02_SOURCE_EQUATION_INVENTORY_PENDING_REVIEW

Primary source: H85-PAPER-PRIMARY

This inventory is bounded to the two economies, steady states, solution-method
boundary, and Table 1. It is not an equation-count exercise.

## Printed Source Sequence

| source_equation_id | Location | Content/role | notation_ids | derivation_id | alignment_id | Status |
| --- | --- | --- | --- | --- | --- | --- |
| H85-EQ-001 | (1), p.313 | y[t]=lambda[t]*k[t]^theta*h[t]^(1-theta) | 002,006,007,009,013 | H85-DER-001 | H85-CA-001 | direct |
| H85-EQ-002 | (2), p.313 | c[t]+i[t]<=y[t] | 004,005,006 | H85-DER-002 | H85-CA-002 | binds |
| H85-EQ-003 | (3), p.313 | k[t+1]=(1-delta)*k[t]+i[t] | 002,003,004,012 | H85-DER-002 | H85-CA-003 | timing transform |
| H85-EQ-004 | (4), p.313 | lambda[t+1]=gamma*lambda[t]+epsilon[t+1] | 009,010,014,022 | H85-DER-003 | H85-CA-004 | law differs |
| H85-EQ-005 | (5), p.314 | log(c[t])+A*log(1-h[t]) | 005,007,008,015 | H85-DER-004 | H85-CA-005 | primitive |
| H85-EQ-006 | (6), p.314 | divisible household problem | 002-005,007,019,020 | H85-DER-005 | H85-CA-002 | decentralized |
| H85-EQ-007 | (7), p.314 | divisible planner problem | 002-015 | H85-DER-005 | H85-CA-001--005 | FOCs in code |
| H85-EQ-008 | (8), p.315 | divisible Bellman equation | 002,005,007-009,011,021 | H85-DER-005 | H85-CA-005 | implicit |
| H85-EQ-009 | (9), p.316 | log(c[t])+A*alpha[t]*log(1-h0) | 005,015-017 | H85-DER-006 | H85-CA-006 | expected utility |
| H85-EQ-010 | (10), p.317 | h[t]=alpha[t]*h0 | 007,016,017 | H85-DER-006 | H85-CA-006 | alpha eliminated |
| H85-EQ-011 | (11), p.317 | lottery household budget | 002-005,007,019,020 | H85-DER-007 | H85-CA-002 | allocation |
| H85-EQ-012 | (12), p.317 | indivisible household problem | 002-005,009,011,017 | H85-DER-007 | H85-CA-006 | FOCs in code |
| H85-EQ-013 | (13), p.318 | indivisible planner problem | 001-018 | H85-DER-007 | H85-CA-001--006 | FOCs in code |
| H85-EQ-014 | (14), p.318 | U=log(c[t])+B*l[t] | 005,008,018 | H85-DER-006 | H85-CA-006 | up to constant |
| H85-EQ-A01 | (A.1), p.325 | contingent household problem | 005,009,016,017,019-021 | H85-DER-008 | N/A | support |
| H85-EQ-A02 | (A.2), p.325 | employed budget | 002-005,016,019,020 | H85-DER-008 | N/A | support |
| H85-EQ-A03 | (A.3), p.325 | unemployed budget | 002-005,019,020 | H85-DER-008 | N/A | support |
| H85-EQ-A04 | (A.4), p.325 | contingent capital law | 002-004,012 | H85-DER-008 | N/A | support |
| H85-EQ-A05 | (A.5), p.326 | state Euler conditions | 003,005,011,021 | H85-DER-008 | N/A | support |
| H85-EQ-A06 | (A.6), p.326 | equal marginal utility | 005 | H85-DER-008 | N/A | insurance |
| H85-EQ-A07 | (A.7), p.326 | reduced insured problem | 003,005,009,011,017 | H85-DER-008 | N/A | equals (12) |

## Source-Grounded Derived Units

| source_equation_id | Basis | Derived unit | derivation_id | alignment_id |
| --- | --- | --- | --- | --- |
| H85-DU-001 | eq. (1) | r[t]=theta*y[t]/k[t] | H85-DER-001 | H85-CA-007 |
| H85-DU-002 | eq. (1) | w[t]=(1-theta)*y[t]/h[t] | H85-DER-001 | H85-CA-008 |
| H85-DU-003 | eqs. (1)-(8) | consumption Euler equation | H85-DER-005 | H85-CA-009 |
| H85-DU-004 | eqs. (1),(5),(7) | w[t]=A*c[t]/(1-h[t]) | H85-DER-005 | H85-CA-005 |
| H85-DU-005 | eqs. (1),(13)-(14) | w[t]=B*c[t] | H85-DER-007 | H85-CA-006 |
| H85-DU-006 | footnote 15 | q=1/beta-(1-delta) | H85-DER-009 | H85-CA-010 |
| H85-DU-007 | footnote 15 | k/h=(theta/q)^(1/(1-theta)) | H85-DER-009 | H85-CA-011 |
| H85-DU-008 | steady resource | c/h=(k/h)*(q-theta*delta)/theta | H85-DER-009 | H85-CA-012 |
| H85-DU-009 | footnote 15 | hD=(1-theta)*q/((1-theta)*q+A*(q-theta*delta)) | H85-DER-010 | H85-CA-013 |
| H85-DU-010 | eq. (14) | B=-A*log(1-h0)/h0 | H85-DER-006 | H85-CA-014 |
| H85-DU-011 | footnote 15 | hI=(1-theta)*q/(B*(q-theta*delta)) | H85-DER-011 | H85-CA-015 |
| H85-DU-012 | equality rule | B=A/(1-hD) | H85-DER-012 | H85-CA-016 |
| H85-DU-013 | eq. (4) | centered lambda law | H85-DER-003 | H85-CA-004 |
| H85-DU-014 | footnote 18 | two-sided HP, LAMBDA=1600 | H85-DER-013 | H85-CA-017 |
| H85-DU-015 | Table 1 note | mean and SD across 100x115 samples | H85-DER-014 | H85-CA-018 |

## Table 1 Comparator IDs

| comparator_id | Series | Divisible mean/MC SD | Indivisible mean/MC SD | Role |
| --- | --- | --- | --- | --- |
| H85-T1-SD-Y | output SD | 1.35/0.16 | 1.76/0.21 | primary |
| H85-T1-SD-C | consumption SD | 0.42/0.06 | 0.51/0.08 | primary |
| H85-T1-SD-I | investment SD | 4.24/0.51 | 5.71/0.70 | primary |
| H85-T1-SD-K | capital SD | 0.36/0.07 | 0.47/0.10 | primary |
| H85-T1-SD-H | hours SD | 0.70/0.08 | 1.35/0.16 | primary |
| H85-T1-SD-P | productivity SD | 0.68/0.08 | 0.50/0.07 | primary |
| H85-T1-CORR-C | corr(y,c) | 0.89/0.03 | 0.87/0.04 | primary |
| H85-T1-CORR-I | corr(y,i) | 0.99/0.00 | 0.99/0.00 | primary |
| H85-T1-CORR-K | corr(y,k) | 0.06/0.07 | 0.05/0.07 | timing veto |
| H85-T1-CORR-H | corr(y,h) | 0.98/0.01 | 0.98/0.01 | primary |
| H85-T1-CORR-P | corr(y,prod) | 0.98/0.01 | 0.87/0.03 | primary |

Output correlation with itself is an identity, not a promotion criterion.

## Coverage And Limits

All printed model equations (1)-(14), Appendix equations (A.1)-(A.7), and
needed derived units have stable IDs. Table values were read from the PDF
image. This inventory cannot certify execution, replication, paper typo,
foundation readiness, or product capability.
