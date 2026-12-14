# D44 Close Record

Date: 2026-06-19

Verdict:

`CLOSED_PASS_WITH_LIMITS_D44_PYDSGE_EXECUTABLE_SEMANTICS_AUDIT`

## Work Completed

- Created the D44 plan with evidence contract, default/assumption audit,
  skeptical plan audit, no-run boundary, and non-claims.
- Inspected the runnable pydsge YAML, author-script witness, replication README,
  D37-D43 results, source-led delta atlas, branch witness map, and D29 branch
  ledger.
- Wrote row-level YAML anchor semantics table.
- Wrote branch-world implication table.
- Wrote author-script divergence table.
- Wrote the D44 audit report and local check record.

## Main Result

D43 sampled the official BGS pydsge/YAML author-code lane:

```text
L64-A / L68-B / EQ8-A
```

The planning-leading Dynare candidate remains:

```text
cand_l64a_l68a_eq8a = L64-A / L68-A / EQ8-A
```

Therefore D43 is strong evidence that the official pydsge YAML lane is
mechanically runnable, but it is not direct validation of the planning-leading
Dynare candidate. The mismatch is L68: the pydsge YAML uses total `k,b` in the
new-bankers net-worth row, while the source-static planning-leading Dynare
candidate uses bank-held `kb,bb`.

## Decision Table

| decision | primary criterion status | veto diagnostic status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- |
| close D44 as passed with limits | `PASS` | no runtime, source edit, branch-truth, final-model, or posterior overclaim occurred | whether final work should follow author-code L68-B or source-static L68-A | D45A pydsge L68 source-vs-YAML branch decision gate before longer sampler | no posterior validity, convergence, branch truth, final BGS model, Dynare equivalence, counterfactual, shock extraction, or headline QE claim |

## Post-Run Red-Team Note

The strongest alternative explanation for D43's success is that the official
author-code lane is runnable but represents a different branch world from the
source-static model we have been using as planning-leading in Dynare. If we
ignore this, a longer pydsge chain could create expensive evidence for
`L64-A/L68-B/EQ8-A` while the final-model report talks about
`L64-A/L68-A/EQ8-A`. D44 prevents that drift.

## Exact Next Frontier

`BGS_D45A_PYDSGE_L68_SOURCE_VS_YAML_BRANCH_DECISION_GATE`

D45A should decide the next executable lane:

- author-code replication lane: continue pydsge as `L64-A/L68-B/EQ8-A`; or
- branch-preserving candidate lane: create a reviewed pydsge L68-A variant or
  equivalent alignment plan before comparing pydsge evidence to
  `cand_l64a_l68a_eq8a`.

## Non-Claims

D44 does not establish posterior validity, convergence, parameter estimates,
branch truth, final BGS model status, BGS correctness, pydsge-Dynare
equivalence, counterfactual replication, shock extraction, QE transmission
validation, or the paper's headline QE result.
