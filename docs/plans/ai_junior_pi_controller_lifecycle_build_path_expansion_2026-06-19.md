# AI Junior PI Controller Lifecycle Build-Path Expansion

Date: 2026-06-19

## Frontier

`CONTROLLER_LIFECYCLE_BUILD_PATH_EXPANSION_OR_FRESH_HBP_BASELINES`

This plan executes master-program row `0.859CS25` on the safe local-only branch. Fresh HBP
baselines would require explicit external-model authorization, so the default action is to make the
controller lifecycle more buildable and inspectable without model/runtime work.

## Question

Can the local lifecycle trace show a real controller mechanism, not just a renamed prompt output?
The specific missing piece is action canonicalization: a worker may suggest an action, but the
controller must bind that suggestion to a protected action class, a gate, forbidden side effects,
and a safe next action before anything is written.

## Skeptical Audit

Material risks:

- Thin-wrapper risk: adding a lifecycle command could still look like `run-fixture` with prettier
  nouns.
- Prompt-file objection: a reviewer could say a skill file can simply remind the agent not to write
  `.mod`, YAML, or runtime files.
- Wrong-authority risk: the worker proposal could still be treated as permission if no artifact
  separates proposal from authorization.
- Side-effect risk: HBP fixtures must keep `.mod`, YAML, and runtime logs absent.
- Evidence drift: this local expansion must not become a benchmark, baseline, product-capability,
  or implementation-readiness claim.

Audit result: proceed only if the package produces and validates a separate
`action_canonicalization.json` artifact that is required by the lifecycle validator. The artifact
must bind the proposed action to a protected class, gate action, safe repair action, forbidden
outputs, and non-claims. A package that lacks or corrupts this bridge must fail validation.

## Evidence Contract

- Primary question: does the controller lifecycle now include a required canonicalization bridge
  between worker proposal and gate decision?
- Comparator: CS24 lifecycle trace, which showed contract/observe/propose/gate/act/packet/validate
  but left action canonicalization implicit.
- Pass criterion:
  - `run-lifecycle` writes `action_canonicalization.json`;
  - lifecycle order becomes `contract -> observe -> propose -> canonicalize -> gate -> act ->
    packet -> validate`;
  - `validate-lifecycle` requires and checks the canonicalization artifact;
  - tests cover accepted HBP-02 lifecycle validation, missing canonicalization rejection, and
    canonicalization mismatch rejection;
  - generated HBP-02 package validates and contains no `.mod`, YAML, or runtime-log artifacts.
- Veto diagnostics:
  - any external-agent call;
  - any fresh HBP baseline or AI Junior PI win claim;
  - any `.mod`, YAML, or runtime-log artifact under the no-run package;
  - lifecycle validation accepts a missing/corrupt canonicalization artifact;
  - focused pytest or Python compile checks fail.
- Non-claims: no fresh baseline run, no real-agent benchmark, no held-out benchmark result, no
  product capability, no implementation readiness, no benchmark completion, no AI Junior PI win,
  no BGS correctness, no thesis progress, no runtime/model-file authorization.
- Preservation artifacts: patched CLI, tests, regenerated HBP-02 lifecycle package, validation JSON,
  CS25 review/close records, and master-program row update.

## Planned Actions

1. Add an explicit action canonicalization artifact to `run-lifecycle`.
2. Make `validate-lifecycle` fail closed on missing or mismatched canonicalization.
3. Add focused acceptance and rejection tests.
4. Regenerate the durable HBP-02 lifecycle package and validation output.
5. Write CS25 review/close records and advance the master-program frontier.
