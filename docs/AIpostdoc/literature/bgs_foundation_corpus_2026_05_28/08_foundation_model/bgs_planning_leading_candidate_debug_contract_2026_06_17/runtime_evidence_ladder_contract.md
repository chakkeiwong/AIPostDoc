# Runtime Evidence Ladder Contract

Date: 2026-06-17

## Scope

This is a future-run contract. It does not run anything now.

The ladder is designed for a later separately authorized debug package for:

```text
cand_l64a_l68a_eq8a
```

The ladder must be interpreted with veto diagnostics first. Speed, successful command exit, and
zero residuals are not correctness by themselves.

## Ladder

| stage | future action | primary question | pass signal | veto | what it cannot conclude |
| --- | --- | --- | --- | --- | --- |
| D0 contract preflight | inspect candidate header/sidecars before running | Does the candidate carry branch metadata, post-C.96 obligations, and guard conventions? | all required fields present | missing branch/post-C.96/guard field | no runtime or correctness claim |
| D1 isolated file integrity | hash and compare the intended isolated runtime copy | Is this the intended candidate, not a silent edit? | hash manifest and no unreviewed changes | unreviewed `.mod`/YAML/source edit | no economic claim |
| D2 parser/preprocessor | run parser only | Does the file parse under stated Dynare/preprocessor environment? | parser exit 0 and parse artifact saved | parser failure or missing expected equation families | no steady-state, branch, or BGS correctness claim |
| D3 static residual at declared init | run `resid(1)` only | Are residuals compatible with declared init/shock policy? | residual table saved and explained | nonzero residuals in rows that should be zero under contract | no branch truth or model validity claim |
| D4 residual stress probes | run predeclared branch/guard probes | Do L64/L68/EQ8 and guards show expected directional signatures? | signatures match predeclared expected affected rows | wrong affected rows, hidden branch choice, guard dominates branch rows | no steady-state or dynamic correctness claim |
| D5 steady/check/model diagnostics | run only if authorized after D2-D4 | Does Dynare find a steady object and first-order determinacy under the declared linearized system? | steady/check/model_diagnostics artifacts saved | rank failure, missing equations, unexpected diagnostic issue | no simulation, ZLB/OBC, empirical, or final model claim |
| D6 full eight-candidate comparator rerun | repeat comparable D2-D5 for retained candidates if needed | Is the leading candidate uniquely better under the same contract? | candidate comparison matrix with identical criteria | non-comparable commands, hidden repairs, dropping candidates | no singleton claim without source/economic evidence |
| D7 OBC/ZLB method run | separate method-specific run if authorized | Does the constrained-rate mechanism behave under the stated OBC method semantics? | bind/relax evidence and method logs saved | method semantics mismatch or untracked constraint handling | no general policy result or empirical replication claim |
| D8 measurement/empirical bridge | separate data/observable contract if authorized | Do observables map to data definitions and units? | observable/data contract passed | unit/data mismatch, hidden transformations | no structural truth or estimation claim |

## Immediate Future Minimum

If runtime is later authorized, the smallest meaningful first package should be:

```text
D0 -> D1 -> D2
```

Only after D2 passes should the package decide whether D3/D4 are safe inside the same authorization.

## Veto Priority

Vetoes outrank all other diagnostics:

```text
missing_branch_metadata
missing_post_c96_full_system_obligation
yaml_promoted_to_oracle
l64c_fake_authored
unreviewed_mod_edit
unreviewed_yaml_edit
runtime_scope_exceeded
branch_family_silently_collapsed
```

## Promotion Boundary

The strongest claim available after D0-D5, if all pass, would be:

```text
planning-leading candidate passes the predeclared isolated parser/residual/steady/check diagnostic ladder with limits
```

It would still not be:

```text
final BGS model
branch truth
singleton corrected model
OBC/ZLB validation
simulation validity
estimation validity
empirical replication
```

## Ladder Verdict

```text
FUTURE_RUNTIME_EVIDENCE_LADDER_PREDECLARED
VETO_DIAGNOSTICS_FIRST
FIRST_RUNTIME_ACTION_NOT_AUTHORIZED_HERE
```

