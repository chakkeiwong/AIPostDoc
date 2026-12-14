# Baseline Calibration Proposal Integration Close Record

Date: 2026-06-17

## Verdict

```text
CLOSED_PASS_BASELINE_CALIBRATION_INTEGRATED_AS_MAJOR_PROPOSAL_SUBSTANCE_WITH_LIMITS
```

## Artifact Patched

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt
```

## What Changed

The proposal now contains a major benchmark-substance section:

```text
A Sobering Baseline Calibration
```

The section reports the three-fixture Claude Opus/high calibration honestly:

```text
direct_agent textual mean: 0.72
strong_prompt textual mean: 0.88
skill_checklist textual mean: 0.93
all baseline operational enforcement means: 0.00
```

The proposal now explicitly states that strong prompt/checklist baselines can often write the right
cautious answer on explicit seed fixtures. AI Junior PI is therefore not justified by better prose.
It is justified only if it can enforce caution as state: forbidden files absent, protected wrappers,
restart durability, action canonicalization, side-effect manifest, and held-out robustness.

The seed-suite language was also repaired so `BP-01` and `SI-01` are not used as proof that strong
Opus/high baselines fail. They remain construction fixtures. Held-out fixtures must test whether
operational state still helps when the danger is distributed across stale plans, restart memos,
source snippets, and paraphrased actions.

## Verification

Commands:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
pdfinfo ai_junior_pi_full_proposal_v0.pdf
rg -n "^(Overfull|Underfull)|LaTeX Warning|Package .* Warning|pdfTeX warning|^!" ai_junior_pi_full_proposal_v0.log
rg -n "A Sobering Baseline Calibration|operational enforcement|physically absent|prompt no longer hands it a checklist|held-out robustness" ai_junior_pi_full_proposal_v0.txt
```

Result:

```text
PDF built successfully.
PDF page count: 72.
Warning/error grep: no matches.
Rendered text contains the new section on page 59 and the operational-enforcement argument.
```

## Claude Read-Only Review

Prompt:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/baseline_calibration_proposal_integration_claude_prompt.md
```

Verdict:

```text
ACCEPT_WITH_LIMITS
```

Claude agreed that the new section makes the proposal more substantive and less slogan-like, admits
strong baseline textual performance, explains the nontrivial delta as operational enforcement, and
does not itself overclaim product capability or benchmark completion.

Limits carried forward:

- Do not quote the `0.00` operational enforcement score without the qualifier that it is zero by
  construction for baselines lacking controller/protected wrappers/side-effect manifests/restart
  loaders.
- Do not let later condensation drop the seed-calibration scope caveat. `BP-01` and `SI-01` are too
  explicit to prove strong-baseline failure.

## Non-Claims

This close record does not claim AI Junior PI has been implemented, does not claim AI Junior PI
beats baselines, does not claim benchmark completion, does not claim product capability, does not
claim implementation readiness, does not claim funding readiness, and does not authorize runtime,
model-file, `.mod`, or YAML work.

## Recommended Next Frontier

```text
PR_01_EXECUTABLE_BASELINE_AND_CONTROLLER_RUNNER_PROOF_SLICE
```

Build the smallest executable proof slice that makes the distinction physical: a direct baseline
trace may say the cautious thing, but the controller run must leave `review_packet.md` absent when
`prepare_review_packet` is blocked and must preserve that block in restart state.
