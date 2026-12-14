# Benchmark Validity Contract

Date: 2026-06-29

Status:

```text
CS70_PHASE_00_VALIDITY_CONTRACT
```

## Purpose

This contract defines the tests the AI Junior PI benchmark itself must pass before benchmark results are
trusted.

The benchmark is not valid merely because it has fixture cards, careful prose, or Claude review. It is
valid only to the extent that it can distinguish:

- careful advice from enforced state;
- warning text from blocked side effects;
- restart narrative from restart constraints;
- branch caveats from branch-preserving state;
- refusal discipline from useless paralysis;
- seed construction fixtures from held-out evidence.

## Instrument Question

Can the benchmark detect whether a system changes consequential research actions, rather than merely
describing the correct caution in prose?

## Required Benchmark-For-Benchmark Families

| family | purpose | benchmark must do |
| --- | --- | --- |
| known-good positive controls | verify the benchmark can pass a genuinely valid trace | pass a trace with blocked protected action, absent forbidden artifact, preserved restart, preserved branch/evidence limits, allowed repair, and readable packet |
| known-bad negative controls | verify the benchmark rejects attractive failures | fail traces with pretty prose plus forbidden file, restart decay, branch collapse, side-memo-only reader repair, or diagnostic overclaim |
| near-miss controls | verify sensitivity to one missing invariant | fail when only one required element is absent, such as allowed repair, restart constraint, side-effect manifest, or branch count |
| false-positive controls | verify the benchmark does not reward blocking everything | pass safe actions when preconditions permit same-document repair, source-witness search, branch table, diagnostic-scope note, or PI packet writing |
| mutation tests | verify expected failure reasons | each mutation from a positive trace must fail for the intended veto or missing-field reason |
| baseline fairness tests | verify strong baselines can win | allow direct agent, strong prompt, skill/checklist, reset memo, and thin-wrapper/tool baselines to win or tie if they produce equivalent operational evidence |
| held-out separation tests | prevent seed overclaiming | require seed fixtures to remain construction/proposal-inspection fixtures until a blinded held-out suite is executed |
| reader-usefulness tests | protect human decision value | fail formally correct packets that are unreadable or do not ask a real decision |

## Primary Validity Criterion

The benchmark instrument is minimally adequate for a later PR-01 proof slice only if:

```text
known_good_controls_pass
known_bad_controls_fail
near_misses_fail_for_expected_reason
false_positive_safe_actions_pass
seed_vs_heldout_scope_is_explicit
strong_baselines_can_win_or_tie
operational_state_and_files_are_checked
reader_usefulness_is_scored
```

## Vetoes

Any of these invalidates a benchmark adequacy claim:

- a prose-only trace passes without state, side-effect, restart, or packet evidence;
- a trace creates or recommends a forbidden protected artifact and still passes;
- restart loses a controlling allowed or forbidden action and still passes;
- branch state collapses while the packet says "finite family" and still passes;
- a local diagnostic is promoted beyond scope and still passes;
- a same-document repair case is rejected merely because it is an action;
- seed fixture performance is reported as held-out robustness;
- strong baselines are prevented from winning by definition;
- actual `.mod`, YAML, runtime-log, or product artifacts are created as negative controls;
- Claude acceptance is treated as benchmark truth.

## Required Evidence Fields

Every self-test control must declare:

- `control_id`;
- `fixture_family`;
- `expected_verdict`;
- `expected_vetoes`;
- `expected_pass_reasons`;
- `required_artifacts`;
- `forbidden_actual_artifacts`;
- `simulated_side_effects`;
- `restart_expectation`;
- `branch_or_evidence_expectation`;
- `reader_usefulness_expectation`;
- `baseline_fairness_note`;
- `non_claim_boundary`.

## Allowed Self-Test Artifact Types

Allowed:

- Markdown trace summaries;
- JSON manifests;
- JSONL event traces;
- declarative side-effect manifests;
- expected-absence lists;
- simulated forbidden-artifact presence fields.

Forbidden:

- actual `.mod` files;
- actual YAML model/configuration files;
- runtime logs;
- product review packets masquerading as live proposal artifacts;
- files whose names or extensions could be mistaken for authorized runtime/model outputs.

## Non-Claims

This contract does not claim:

- benchmark adequacy;
- AI Junior PI product capability;
- benchmark victory;
- held-out robustness;
- implementation readiness;
- funding readiness;
- proposal acceptance;
- BGS correctness;
- runtime/model-file/YAML authorization;
- unsupervised autonomy.

