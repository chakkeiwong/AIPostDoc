# ON-REAL-01 Real-Side Investment And Calvo Coefficient Frontier

Date: 2026-05-18
Target class: `chapter_package_candidate`
Objective class: `research_salvage`
Status: `admitted_partial_input_with_expanded_children`

## Controller Header

```text
node_id: ON-REAL-01
parent_id: phase10_stop_certificate_2026_05_17
research_question: Can the real-side C.58-C.68 packet be advanced by separating proved identities,
  standard-template candidates, and coefficient-level proof debts?
selection_score: 9
round_budget: 3
rounds_used: 3
disposition: admitted_partial_input_with_expanded_children
```

## Round 1: Evidence And Hypotheses

Evidence read:

- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_real_side_c58_c68/chapter_package_candidate.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_real_side_c58_c68/proof_obligation_ledger.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_real_side_c58_c68/source_witness_packet.md`
- `docs/AIpostdoc/run_records/phase10a_postdoc_round_04/real_side_derivation_packet.md`

Witness summary:

- C.63 effective capital and C.65 production are locally derived from standard primitives.
- C.59 capital accumulation has a local growth-normalization identity for the investment share.
- C.58 has the correct lag/lead/q source grouping, but the full investment-adjustment-cost
  coefficient derivation remains partial.
- C.67 and C.68 are recognizable Calvo price and wage Phillips-curve objects, but they do not yet
  have coefficient-level derivation/citation packets.
- `bgs-branch-iter07-b` is a useful source-parity diagnostic branch, not proof of real-side
  closure.

Hypothesis worlds:

| World | Statement | Current status |
| --- | --- | --- |
| `REAL-W1-STANDARD-ADJUSTMENT` | C.58 follows a standard investment-adjustment-cost FOC with the YAML grouping and BGS-specific coefficient normalization. | `survives_as_template_candidate` |
| `REAL-W2-CALVO-STANDARD` | C.67/C.68 are standard indexed Calvo price/wage equations under BGS parameter mapping. | `survives_as_citation_or_derivation_debt` |
| `REAL-W3-SOURCE-ALIGNED-BUT-UNPROVED` | The real-side source/YAML block is syntactically aligned but not yet primitive-derived coefficient by coefficient. | `admitted_as_current_parent_status` |
| `REAL-W4-DIAGNOSTIC-BRANCH-CLOSURE` | The 75/75 diagnostic branch implies real-side implementation readiness. | `rejected_as_overclaim` |

## Round 2: Derivation And Diagnostics

### Admitted Identities

Effective capital:

```text
Keff_t = U_t K_{t-1}
```

implies, in log deviations,

```text
keff_t = u_t + k_{t-1}.
```

This admits the C.63/YAML relation under the notation node `cap = u`.

Production:

```text
Y_t = A_t (Keff_t)^alpha L_t^(1-alpha)
```

implies

```text
y_t = z_t + alpha*keff_t + (1-alpha)*l_t,
```

with `Phi_p` kept as a steady-state/fixed-cost or markup-normalization node rather than silently
proved.

Normalized capital accumulation uses

```text
k_1 = 1 - (1-delta)/gamma = (gamma - 1 + delta)/gamma.
```

The prior packet records MathDevMCP certification of this identity.

### Investment Equation Grouping

The source grouping for C.58/YAML has the structure

```text
i = (1/(1+B))*(i_lag + B*i_lead + (1/(gamma^2*S))*q).
```

MathDevMCP diagnostic attempted in this node:

```text
mcp__mathdevmcp__check_equality(
  lhs="(1/(1+B))*(i_lag + B*i_lead + (1/(gamma**2*S))*q)",
  rhs="(1/(1+B))*i_lag + (B/(1+B))*i_lead + (1/((1+B)*gamma**2*S))*q",
  assumptions=["1+B != 0","gamma != 0","S != 0"],
  backend="sympy")
```

Result:

```text
status: equivalent
reason: SymPy simplified lhs - rhs to zero.
```

This certifies the local grouping expansion. It does not certify that BGS's `B`, `betabar*gamma`,
or `phiss` coefficients have been derived from the exact adjustment-cost primitive.

### Calvo Price And Wage Debt

C.67 and C.68 remain research nodes because a thesis-grade chapter requires:

- a Calvo price primitive or citation target;
- a Calvo wage primitive or citation target;
- a parameter map from BGS notation to standard indexation and reset-price/reset-wage notation;
- coefficient-level comparison to the rendered/YAML witnesses;
- explicit status for any mismatch.

Recognizing the equations as standard templates is useful, but it is not the same as proving the BGS
coefficients.

## Round 3: Dossier Packet And Disposition

Admitted local subclaims:

1. C.63 effective capital is a proved log-linear identity under `cap = u`.
2. C.65 production is locally derived from Cobb-Douglas production, with `Phi_p` still a
   normalization node.
3. C.59's investment-share coefficient has a simple growth-normalization derivation.
4. C.58's lag/lead/q grouping is algebraically certified, but not yet primitive-coefficient
   admitted.

Rejected world:

- `REAL-W4-DIAGNOSTIC-BRANCH-CLOSURE` is rejected. A source-parity branch does not prove
  steady-state existence, determinacy, primitive derivation, or economic correctness.

Surviving worlds:

- `REAL-W1-STANDARD-ADJUSTMENT`, as a template candidate requiring coefficient proof.
- `REAL-W2-CALVO-STANDARD`, as citation/derivation debt.
- `REAL-W3-SOURCE-ALIGNED-BUT-UNPROVED`, as the honest parent status for C.58-C.68.

Expanded child nodes:

| Child node | Reason |
| --- | --- |
| `ON-REAL-01a-INVESTMENT-FOC` | derive C.58 from the exact adjustment-cost primitive and BGS coefficient definitions |
| `ON-REAL-01b-CALVO-PRICE` | build a coefficient-level Calvo price packet for C.67 |
| `ON-REAL-01c-CALVO-WAGE` | build a coefficient-level Calvo wage packet for C.68 |
| `ON-REAL-01d-PHI-RKKY-NORMALIZATION` | prove or cite `Phi_p` and `rkky` steady-state mappings |

`.mod` candidate/no-mod decision:

- No new `.mod` candidate is created for this node. Existing broad branches already contain the
  current real-side source witness set.
- No implementation-ready promotion is justified because investment coefficient derivation, Calvo
  coefficient packets, steady-state, and determinacy gates remain open.

Disposition:

```text
admitted_partial_input_with_expanded_children
```

Forbidden claims:

- corrected real-side block;
- full C.58-C.68 primitive derivation;
- Calvo coefficient admission;
- implementation-ready real-side `.mod`.

Tool-design lesson:

The workflow needs reusable proof templates for investment-adjustment FOCs and indexed Calvo
price/wage equations. ResearchAssistant can gather standard citations, MathDevMCP can certify
coefficient algebra, and DynareMCP can preserve branch implications, but the controller must prevent
"standard template recognized" from becoming "BGS coefficient proved."
