# ON-BANK-01 Banking C.75 Settlement/Sign And C.77 Entry-Law Branch

Date: 2026-05-18
Target class: `chapter_package_candidate`
Objective class: `research_salvage`
Status: `admitted_partial_input_with_expanded_children`

## Controller Header

```text
node_id: ON-BANK-01
parent_id: phase10_stop_certificate_2026_05_17
research_question: Can the unresolved C.75 banker-SDF sign branch and C.77 new-banker entry branch
  be advanced without claiming a final paper typo, code bug, or corrected banking block?
selection_score: 12
round_budget: 3
rounds_used: 3
disposition: admitted_partial_input_with_expanded_children
```

## Round 1: Evidence And Hypotheses

Evidence read:

- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_banking_c71_c76/chapter_package_candidate.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_banking_c71_c76/proof_obligation_ledger.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_banking_c71_c76/source_witness_packet.md`
- `docs/AIpostdoc/run_records/phase10a_postdoc_round_08/c71_c76_timing_normalization_audit.md`
- `docs/FullRealLifeCaseStudy/04_proposition_packets/banking_c71_c75_c76_c77_proposition_packet.md`
- `docs/AIpostdoc/run_records/phase10a_postdoc_round_07/banking_coefficient_derivation_packet.md`

Witness summary:

- C.71 and C.76 already have local derivations under explicit assumptions. This node does not reopen
  them except as surrounding support.
- C.75 has a sign fork. The primitive identity and YAML line 64 support the negative
  deposit-return contribution. The rendered C.75 crop appears to show a positive contribution.
- C.77 has an asset-base fork. The rendered/paper primitive route uses bank-held lagged assets
  `kb` and `bb`; YAML line 68 uses aggregate `k` and `b`.
- Existing diagnostic `.mod` branches already encode the relevant worlds:
  `bgs-branch-iter02-b` for YAML aggregate C.77, `bgs-branch-iter03-c` for paper-positive C.75
  with paper-bank-held C.77, and `bgs-branch-iter07-b` for the dominant broad branch using
  primitive/YAML-minus C.75 and paper-bank-held C.77.

Hypothesis worlds:

| World | Statement | Current status |
| --- | --- | --- |
| `BANK-W1-PRIMITIVE-MINUS-C75-PAPER-C77` | C.75 uses the negative deposit-return sign implied by the deposit-SDF identity; C.77 uses bank-held lagged assets. | `dominant_survivor` |
| `BANK-W2-PAPER-PLUS-C75-PAPER-C77` | The rendered positive C.75 sign is intentional under a settlement or notation convention not yet reconstructed; C.77 remains bank-held. | `survives_as_review_debt` |
| `BANK-W3-MINUS-C75-YAML-AGG-C77` | C.75 follows the primitive/YAML negative sign, while C.77 uses aggregate assets as an alias, shortcut, or generated implementation convention. | `survives_as_implementation_branch` |
| `BANK-W4-PLUS-C75-YAML-AGG-C77` | Both visible positive C.75 and YAML aggregate C.77 are intentional. | `weak_survivor_high_burden` |

## Round 2: Derivation And Diagnostics

### C.75 Settlement/Sign Derivation

Let

```text
X_t = Lambda_t / Lambda_{t-1}
```

be the household stochastic discount factor component in the banker SDF relation, and let `R^d_t`
be the gross deposit return. The primitive identity used in the existing packet is

```text
X_t R^d_t = 1.
```

Taking first-order log deviations gives

```text
hat X_t + rd_t = 0,
hat X_t = -rd_t.
```

Therefore the deposit-return contribution in the banker SDF is

```text
OM * hat X_t = -OM * rd_t.
```

Under the local timing convention used in the diagnostic branches this is `-OM*rd(-1)`, matching
YAML line 64. A positive-sign C.75 reading differs locally by

```text
2 * OM * rd(-1).
```

This supports `BANK-W1` and `BANK-W3` as primitive-dominant for C.75. It does not by itself prove
that the rendered paper sign is an error, because an undiscovered settlement convention, notation
definition, or source-layer artifact could still change the mapping.

MathDevMCP diagnostic attempted:

```text
mcp__mathdevmcp__check_equality(lhs="OM*x + OM*rd", rhs="0",
  assumptions=["x = -rd"], backend="sympy")
```

Result:

```text
status: unverified
reason: SymPy could not certify or refute this obligation by simplification.
backend_expression: OM*(rd + x)
```

Interpretation: this is a substitution-assumption limitation in the tool, not a mathematical
counterexample. The hand derivation remains the controlling evidence for this local claim.

### C.77 Bank-Held Versus Aggregate Entry-Law Derivation

The paper/new-banker primitive route is

```text
N^n_t = omega [Q_{t-1}K_{b,t-1} + Q^b_{t-1}B_{b,t-1}].
```

After output/growth normalization this gives the paper-bank-held diagnostic law:

```text
nn*N_N = omega/gamma * [
  KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1))
].
```

YAML line 68 instead uses aggregate variables:

```text
nn*N_N = omega/gamma * [
  KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1))
].
```

Let aggregate market-clearing decompositions be

```text
k = (KH/K) kh + (KB/K) kb + eps_qe_k,
b = (BH/B) bh + (BB/B) bb + eps_qe_b.
```

Then the YAML aggregate entry law minus the paper bank-held entry law is

```text
omega/gamma * [
  KB_Y*((KH/K)(kh-kb) + eps_qe_k)
  + QB*BB_Y*((BH/B)(bh-bb) + eps_qe_b)
].
```

This is not generically zero. It vanishes only under extra restrictions such as household holdings
moving one-for-one with bank holdings plus no QE residual, or a deliberate alias/shortcut where
aggregate variables are used to stand for bank-held variables. Those restrictions are child
hypotheses, not settled facts.

### Diagnostic `.mod` Portfolio

No new `.mod` candidate is needed for this node because the relevant hypothesis worlds already have
diagnostic branch representatives:

| World | Diagnostic witness | Interpretation |
| --- | --- | --- |
| `BANK-W1-PRIMITIVE-MINUS-C75-PAPER-C77` | `bgs-branch-iter07-b` and related iter03/iter06 paper-bank-held branches | dominant banking branch, still diagnostic-only |
| `BANK-W2-PAPER-PLUS-C75-PAPER-C77` | `bgs-branch-iter03-c` | paper-positive C.75 sign stress test |
| `BANK-W3-MINUS-C75-YAML-AGG-C77` | `bgs-branch-iter02-b`, `bgs-branch-iter03-b` | implementation/YAML aggregate-entry stress test |

None of these branches is implementation-ready. Their current value is diagnostic: they expose sign,
asset-base, timing, and closure consequences for later branch-specific tests.

## Round 3: Dossier Packet And Disposition

Admitted local subclaims:

1. Under the primitive deposit-SDF identity, the C.75 deposit-return contribution is negative in the
   local log-linear equation.
2. The paper-bank-held C.77 and YAML aggregate C.77 expressions are not generically equivalent under
   ordinary market-clearing decomposition.
3. Existing diagnostic `.mod` branches already cover the major C.75/C.77 worlds, so the next useful
   work is branch-ranking diagnostics and source/runtime explanation rather than another duplicate
   branch file.

Rejected or weakened worlds:

- `BANK-W4-PLUS-C75-YAML-AGG-C77` is weakened because it must simultaneously explain both a
  positive C.75 sign and an aggregate C.77 asset base. It is not mathematically impossible, but it
  has the highest explanatory burden.

Surviving worlds:

- `BANK-W1-PRIMITIVE-MINUS-C75-PAPER-C77`, dominant local branch.
- `BANK-W2-PAPER-PLUS-C75-PAPER-C77`, survives only as settlement/source-layer review debt.
- `BANK-W3-MINUS-C75-YAML-AGG-C77`, survives as implementation shortcut/source-generation branch.

Expanded child nodes:

| Child node | Reason |
| --- | --- |
| `ON-BANK-01a-SETTLEMENT-CONVENTION` | decide whether any paper convention can rationalize a positive C.75 sign |
| `ON-BANK-01b-C77-SOURCE-RUNTIME` | explain YAML aggregate C.77 as alias, shortcut, generated implementation artifact, or possible bug |
| `ON-BANK-01c-BRANCH-DIAGNOSTICS` | run branch-specific steady-state/determinacy gates when allowed by the Dynare diagnostic scope |

`.mod` candidate/no-mod decision:

- No new `.mod` file was created because existing diagnostic candidates already span the branch
  family.
- No implementation-ready `.mod` promotion is justified. The unresolved settlement convention,
  C.77 source/runtime explanation, closure equations, steady-state calibration, and determinacy
  gates remain open.

Disposition:

```text
admitted_partial_input_with_expanded_children
```

Forbidden claims:

- definitive C.75 paper typo;
- definitive C.77 code bug or shortcut;
- corrected banking block;
- implementation-ready banking `.mod`;
- production Dynare readiness.

Tool-design lesson:

MathDevMCP needs explicit symbolic substitution support for assumptions such as `x = -rd`, and the
MCTS controller needs a first-class "diagnostic branch already exists" decision so agents do not
create redundant `.mod` files just to appear productive.
