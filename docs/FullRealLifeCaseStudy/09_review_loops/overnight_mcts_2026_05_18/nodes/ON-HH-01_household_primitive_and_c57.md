# ON-HH-01 Household Primitive Derivation And C.57 Source-World Discharge

Date: 2026-05-18
Target class: `chapter_package_candidate`
Objective class: `research_salvage`
Status: `admitted_local_with_expanded_children`

## Controller Header

```text
node_id: ON-HH-01
parent_id: phase10_stop_certificate_2026_05_17
research_question: Can the household primitive derivation and C.57 source-world fork be advanced
  beyond partial_thesis_candidate_v1 without claiming a final typo or corrected household block?
selection_score: 11
round_budget: 3
rounds_used: 3
disposition: admitted_local_with_expanded_children
```

## Round 1: Evidence And Hypotheses

Evidence read:

- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_household_c52_c57/chapter_package_candidate.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_household_c52_c57/proof_obligation_ledger.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_household_c52_c57/source_witness_packet.md`
- `docs/AIpostdoc/run_records/phase10a_postdoc_round_08/c57_source_definition_witness_audit.md`

Witness summary:

- C.52 paper crop, YAML line 27, and diagnostic branches use `h/gamma` for the habit-growth
  convention.
- C.57 visible paper witness uses `h gamma`.
- YAML lines 29, 30, 95, and 96 and diagnostic branches use `h/gamma` for the wage/MRS object.
- Existing witness packets do not include author TeX; visible PDF and implementation witnesses are
  therefore competing witnesses, not ground truth.

Hypothesis worlds:

| World | Statement | Current status |
| --- | --- | --- |
| `HH-W1-CURRENT-TREND` | Household consumption is normalized by current trend, so lagged habit enters as `h/gamma`. | `admitted_local` |
| `HH-W2-C57-TYPO-CANDIDATE` | C.57 visible `h gamma` should be `h/gamma`. | `strong_survivor_not_final` |
| `HH-W3-HIDDEN-NORMALIZATION` | C.57 uses a different consumption normalization from C.52/YAML. | `expanded_child` |
| `HH-W4-SOURCE-LAYER` | Visible PDF differs from source TeX or intended notation. | `expanded_child` |
| `HH-W5-DEGENERATE-GAMMA-ONE` | `h gamma` and `h/gamma` coincide because `gamma=1`. | `pruned_general_case` |

## Round 2: Derivation And Diagnostics

### Primitive MRS Route

For a household with separable labor disutility and external habit, take a period utility fragment

```text
u_t = ((C_t - h C_{t-1})^{1-sigma_c})/(1-sigma_c)
      - chi L_t^{1+sigma_l}/(1+sigma_l).
```

With current-trend normalization `c_t^n = C_t/A_t` and `A_t = gamma A_{t-1}`,

```text
(C_t - h C_{t-1})/A_t
  = c_t^n - h C_{t-1}/A_t
  = c_t^n - (h/gamma)c_{t-1}^n.
```

The intratemporal marginal-rate-of-substitution object therefore depends locally on

```text
c_t^n - (h/gamma)c_{t-1}^n
```

under this primitive. This supplies the primitive route for the YAML/diagnostic C.57-style
`h/gamma` world. It does not complete the full household block because the full budget constraint,
taxes/transfers, RANK/H2M split, stochastic discount factor, and aggregation remain separate
objects.

### C.57 Non-Equivalence Test

Under the same normalized consumption variable, compare the lag coefficient in the visible paper
world and YAML/diagnostic world:

```text
paper: - h gamma / (1 - h gamma)
yaml:  - (h/gamma) / (1 - h/gamma)
```

Equality of the positive fractions requires, for `h != 0` and nonzero denominators,

```text
h gamma / (1 - h gamma) = (h/gamma)/(1 - h/gamma)
gamma(1 - h/gamma) = (1/gamma)(1 - h gamma)
gamma - h = 1/gamma - h
gamma = 1/gamma
gamma^2 = 1.
```

For positive gross trend growth, this is not a generic equality. Thus the two C.57 readings cannot
be silently interchanged under the same variable definition.

### MathDevMCP Diagnostic

Command/tool:

```text
mcp__mathdevmcp__check_equality(lhs="h*gamma - h/gamma",
rhs="h*(gamma^2 - 1)/gamma", assumptions=["gamma != 0"], backend="sympy")
```

Result:

```text
status: inconclusive
reason: SymPy could not encode this obligation: Not.eval() takes 2 positional arguments but 3 were given
```

Interpretation: this is a tool-design gap for assumption-aware rational simplification. It is not
used as mathematical proof or disproof.

## Round 3: Dossier Packet And Disposition

Admitted local subclaims:

1. Current-trend normalization of external habit gives `h/gamma` in the current normalized habit
   gap.
2. A C.57 `h gamma` coefficient is not generically equivalent to `h/gamma` under the same normalized
   variable.
3. The existing implementation-side witnesses consistently support `h/gamma` for C.57-like MRS
   equations.

Rejected world:

- `HH-W5-DEGENERATE-GAMMA-ONE` is rejected as a general BGS explanation because it only works under
  a special/unit-growth convention and does not explain the broader growth-normalization use of
  `gamma`.

Surviving worlds:

- `HH-W2-C57-TYPO-CANDIDATE`, strong but not final.
- `HH-W3-HIDDEN-NORMALIZATION`, still possible without a complete source-definition map.
- `HH-W4-SOURCE-LAYER`, still possible without author TeX/source confirmation.

Expanded child nodes:

| Child node | Reason |
| --- | --- |
| `ON-HH-01a-SDF-BUDGET` | full utility/budget/SDF derivation remains needed before full C.52-C.57 admission |
| `ON-HH-01b-RANK-H2M` | RANK/H2M aggregation and variable split remain unresolved |
| `ON-HH-01c-SOURCE-TE X` | source-layer discharge requires author/source TeX or stronger visual/source witness |

The child `ON-HH-01c-SOURCE-TE X` is intentionally not executed here because new external source
discovery or author TeX would require evidence beyond existing local artifacts. It is recorded as a
future evidence node, not a final blocker.

`.mod` candidate/no-mod decision:

- No new `.mod` candidate is required for this node. Existing diagnostic branch `bgs-branch-iter07-b`
  already represents the `h/gamma` household world.
- No `.mod` promotion is justified because full household SDF/budget/RANK-H2M closure remains
  incomplete.

Disposition:

```text
admitted_local_with_expanded_children
```

Forbidden claims:

- definitive C.57 typo;
- corrected household block;
- implementation-ready household `.mod`;
- thesis-grade household chapter.

Tool-design lesson:

MathDevMCP needs robust assumption-aware rational simplification for simple DSGE notation
identities; otherwise transparent hand derivations remain necessary for even elementary
coefficient-world pruning.
