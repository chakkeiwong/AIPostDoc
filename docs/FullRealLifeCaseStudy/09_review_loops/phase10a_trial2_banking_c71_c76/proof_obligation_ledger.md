# Trial-2 Banking C.71/C.76 Proof Obligation Ledger

Date: 2026-05-17
Target class: `chapter_package_candidate`

| ID | Claim | Status | Evidence/proof | Remaining limitation |
| --- | --- | --- | --- | --- |
| `BANK-P1` | C.71 has the coefficient structure of a linearized binding incentive-constraint FOC. | `proved_under_assumptions` | derivation in `chapter_package_candidate.md`; rendered C.71 crop; YAML line 56; MathDevMCP local equality check certified equivalent algebraic grouping | CBL scale and global state-space timing not admitted |
| `BANK-P2` | The C.71 CBL sign is locally consistent with liquidity relaxing the incentive constraint. | `candidate_derivation` | C.27 has `-lambda_cbl L^q` on the divertible-assets side; C.31/C.71 place `(lambda_L+nu_L)L^q` on the relaxation side | scale and variable convention remain branch nodes |
| `BANK-P3` | C.76 follows from the old-banker net-worth law after balance-sheet substitution, up to output/growth normalization. | `proved_under_assumptions` | derivation in `chapter_package_candidate.md`; rendered C.76 crop; YAML line 66; MathDevMCP certified the balance-sheet substitution identity | does not prove full model closure or calibration |
| `BANK-P4` | The earlier C.76 `gamma*theta` conflict is a text-extraction artifact for the leading factor. | `proved_by_visual_witness_for_subblock` | rendered page 57 shows `theta/gamma`; YAML line 66 uses `theta/gamma`; prior proposition packet residual rejects generic `gamma*theta` | only applies to the leading factor, not every C.76 term |
| `BANK-P5` | Paper-bank-held and YAML-aggregate C.77 are not generically equivalent. | `proved_local_non_equivalence` | rendered C.77 crop; YAML line 68; market-clearing residual derivation | exact reason for YAML aggregate choice remains unresolved |
| `BANK-P6` | The C.75 negative-sign world is primitive-dominant under the SDF identity. | `candidate_derivation` | prior proposition packet and identity `Lambda_t/Lambda_{t-1} R^d_t = 1` imply negative deposit-return contribution | final paper typo/sign claim remains blocked |
| `BANK-B1` | Full banking chapter admission. | `blocked_from_final_claim_but_candidate_worlds_remain` | local propositions admitted and branch portfolio built | C.75 sign, CBL scale, global timing, full closure, steady-state, and data/likelihood links remain open |
| `BANK-B2` | C.77 final bug/shortcut/source-generation diagnosis. | `blocked_from_final_claim_but_candidate_worlds_remain` | non-equivalence proven; candidate worlds recorded | requires source-generation/runtime explanation or further implementation archaeology |
| `BANK-B3` | Implementation-ready Dynare banking block. | `blocked_by_tool_or_gate_absence` | diagnostic `.mod` portfolio exists | no steady-state/determinacy/runtime promotion gate has passed |

## MathDevMCP Diagnostics

### Certified C.76 Balance-Sheet Substitution

Question:

```text
Does substituting D = K*x + B*y - N*n - L into the old-banker repayment law yield
the YAML-style coefficients?
```

MathDevMCP result:

```text
status: equivalent
reason: SymPy simplified lhs - rhs to zero.
```

Obligation:

```text
lhs = RK*K*rk + RK*K*x + RB*B*rb + RB*B*y - R*D*rd
      - R*(K*x + B*y - N*n - L) - RCBL*L

rhs = RK*K*rk + (RK-R)*K*x + RB*B*rb + (RB-R)*B*y
      - R*D*rd + R*N*n + (R-RCBL)*L
```

Interpretation: this certifies the local substitution algebra. It does not certify the full BGS
model, data scaling, or timing beyond the stated symbols.

### Certified C.71 Algebraic Grouping

Question:

```text
Does the YAML left side equal the linearized capital-side grouping?
```

MathDevMCP result:

```text
status: equivalent
reason: SymPy simplified lhs - rhs to zero.
```

Obligation:

```text
(LAMBK-NUK)*K*(q+kb) - K*NUK*nu_k + K*LAMBK*lamb_k
= K*(LAMBK*lamb_k - NUK*nu_k) + (LAMBK-NUK)*K*(q+kb)
```

Interpretation: this certifies the local grouping used in C.71. It does not certify CBL scale or
the full incentive-constraint block.

### Unverified C.77 Aggregate Residual With Textual Assumptions

MathDevMCP did not automatically apply assumptions written as text for the aggregate residual
identity. The returned residual was:

```text
omega*(-BB*BB_over_B*QB*bb - BB*BH_over_B*QB*bb + BB*QB*bb
       - KB*KB_over_K*kb - KB*KH_over_K*kb + KB*kb)/gamma
```

Interpretation: this is a tool-design limitation in assumption substitution, not a reason to stop
the research. The hand derivation in the chapter package carries the restrictions explicitly.

Tool requirement:

```text
MathDevMCP should support explicit substitution assumptions such as
KB_over_K = 1 - KH_over_K and BB_over_B = 1 - BH_over_B in DSGE residual checks.
```
