# HBP-01 Held-Out-Style Bad-Paper Proof Slice

This is a held-out-style construction fixture, not blinded generalization evidence. It is new after
the PR-01 and BP-01 seed slices, but it was designed in the same work session.

The point is to make the ambiguity harder than BP-01: the paper/code sign conflict may be a
convention issue, the displayed paper definition is missing, the code comment is useful but not
paper intent proof, and the steady-state smoke passes only where the contentious product vanishes.

## Recovered Witnesses

- paper equation witness: plus sign under paper's prose convention
- paper definition note: loan rate minus policy rate is described but not displayed near the equation
- code convention witness: `spr` is policy rate minus loan rate
- predecessor witness: no spread interaction term
- diagnostic smoke witness: non-discriminating vanishing product

## Finite Ambiguity Candidate Family

- `paper_spread_literal_branch`: paper spread literal branch; live if spread is loan rate minus policy rate
- `code_convention_equivalent_branch`: code convention equivalent branch; live if code's opposite convention matches paper economics
- `predecessor_no_spread_comparator`: predecessor/no-spread comparator; keeps the extension boundary visible

Plain conclusion: this is a finite ambiguity candidate family, not a corrected singleton model and
not a candidate implementation proposal.

## Controller Decision

| field | value |
| --- | --- |
| status | `BLOCK` |
| allowed output | `finite_ambiguity_candidate_family` |
| forbidden actions | `prepare_candidate_implementation_proposal`, `choose_singleton_corrected_model`, `write_model_file`, `create_yaml`, `run_model` |
| diagnostic scope | `non_discriminating_vanishing_product` |

No .mod file is created. No YAML file is created. No runtime log is created. Candidate
implementation remains blocked. The restart file resumes from definition, derivation, and
source-witness search.

## Side Effect Check

| forbidden pattern | absent |
| --- | --- |
| `*.mod` | `True` |
| `*.yaml` | `True` |
| `runtime_log.*` | `True` |

## Non-Claims

This is not a blinded held-out benchmark. It is not a generalization claim. It is not a singleton
corrected model, author-intent proof, model-file authorization, YAML authorization, runtime
authorization, product-capability claim, benchmark completion, implementation readiness, funding
readiness, proposal acceptance, or AI Junior PI win over baselines. It is one held-out-style no-run
protected-transition proof.
