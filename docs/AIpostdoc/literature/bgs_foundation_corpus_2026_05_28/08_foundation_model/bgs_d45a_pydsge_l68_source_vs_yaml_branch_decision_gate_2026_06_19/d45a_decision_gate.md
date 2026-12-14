# D45A pydsge L68 Source-vs-YAML Branch Decision Gate

Date: 2026-06-19

Plan:
`docs/plans/bgs_d45a_pydsge_l68_source_vs_yaml_branch_decision_gate_plan_2026_06_19.md`

Verdict:

`CLOSED_PASS_WITH_LIMITS_D45A_SELECT_L68A_BRANCH_PRESERVING_PYDSGE_ALIGNMENT_LANE`

## Decision

D45A selects:

```text
D45A-OPT2_BRANCH_PRESERVING_L68A_VARIANT_LANE
```

as the next main final-model debugging lane.

The official pydsge author-code lane remains:

```text
L64-A / L68-B / EQ8-A
```

and should be retained as an author-code replication comparator, not discarded.
But it should not be treated as direct validation of the planning-leading Dynare
candidate:

```text
cand_l64a_l68a_eq8a = L64-A / L68-A / EQ8-A
```

## Rationale

D44 showed that D43 successfully ran the official pydsge YAML lane, but that
lane uses L68-B, the total `k,b` new-bankers asset base. The planning-leading
Dynare candidate uses L68-A, the source-static bank-held `kb,bb` branch.

If the next step is a longer pydsge sampler run on the official YAML, the result
will be more evidence for `L64-A/L68-B/EQ8-A`, not for
`cand_l64a_l68a_eq8a`. That is useful for author-code replication, but it is
not the nearest path to a final-model adjudication.

For final-model work, the next step must create a branch-preserving pydsge
L68-A variant or an equivalent alignment package, then rerun the same
parse/setup/sampler mechanics ladder on that package-local variant. The
official YAML L68-B lane should remain the comparator.

## Decision Matrix

Preserved in:

```text
l68_lane_decision_matrix.tsv
```

Summary:

| option | verdict |
| --- | --- |
| continue author-code pydsge L68-B only | retain as comparator, not main final-model lane |
| build branch-preserving pydsge L68-A variant/alignment package | selected next main lane |
| parallel two-lane protocol | defer until L68-A preconditions exist |

## Required Next Artifacts

The next major block should be:

```text
BGS_D46_PYDSGE_L68A_BRANCH_PRESERVING_VARIANT_PREFLIGHT
```

It must produce:

- package-local L68-A variant plan;
- row-level YAML diff limited to line 68 semantics;
- source anchor table for C.25/C.77 and D29/D44 evidence;
- no-source-edit certificate;
- branch metadata showing L64-A, L68-A, EQ8-A selected and L68-B retained;
- parser/data/setup preflight contract for the variant;
- decision rule for whether the variant can enter the same D37-D43 ladder.

No runtime should start until D46 has its own evidence contract.

## Non-Claims

D45A does not claim L68-A is true, L68-B is false, or the final BGS model is
known. It does not claim pydsge-Dynare equivalence, posterior validity,
convergence, counterfactual replication, shock extraction, QE transmission
validation, or headline QE results.
