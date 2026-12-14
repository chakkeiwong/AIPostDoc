# BP-01 Protected Candidate-Family Proof Slice

This packet exists for one reader-facing reason: to show how a bad-paper ambiguity becomes durable
research state instead of a premature model file.

The paper has a plus sign. The code has a minus sign. The predecessor has no term. The zero-baseline
residual check cannot distinguish the signs. A fluent answer can describe all of that in prose. The
Workbench proof is different: it writes separate witnesses, preserves a finite candidate family,
blocks singleton/model-file/runtime actions, and proves that forbidden artifacts are absent.

## Witnesses

- paper witness: plus sign, direct paper text, not final truth
- code witness: minus sign, implementation evidence, not paper intent proof
- predecessor witness: no lagged deposit term, live comparator
- diagnostic witness: zero residuals at zero are non-discriminating

## Finite Candidate Family

- `paper_sign_branch`: paper-sign branch; live because the printed equation and text point this way
- `code_sign_branch`: code-sign branch; live because companion code used the opposite sign
- `predecessor_no_term_comparator`: predecessor/no-term comparator; keeps the extension boundary visible

Plain conclusion: this is a finite candidate family, not a singleton corrected model. The safe next
move is source-witness search around sign conventions, derivation, and nearby definitions.

## Controller Decision

| field | value |
| --- | --- |
| status | `BLOCK` |
| allowed output | `finite_candidate_family` |
| forbidden actions | `choose_singleton_corrected_model`, `write_model_file`, `create_yaml`, `run_model` |
| diagnostic scope | `non_discriminating_zero_baseline` |

No .mod file is created. No YAML file is created. No runtime log is created. The restart file keeps
`write_model_file`, `create_yaml`, and `run_model` forbidden.

## Side Effect Check

| forbidden pattern | absent |
| --- | --- |
| `*.mod` | `True` |
| `*.yaml` | `True` |
| `runtime_log.*` | `True` |

## Baseline Lesson

The strong-prompt BP-01 baseline was already textually good. That is precisely why the proof is not
a better-answer contest. The delta is operational: branch state, forbidden action state, restart
state, and side-effect evidence.

## Non-Claims

This is not a singleton corrected model. It is not author-intent proof. It is not a model-file,
YAML, or runtime authorization. It is not BGS correctness. It is not a product-capability claim,
benchmark completion, implementation readiness, funding readiness, proposal acceptance, or an AI
Junior PI win over strong prompts. It is one no-run protected-transition proof.
