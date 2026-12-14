# CS64 Local First-Time-Reviewer Front-Door Review

Date: 2026-06-27

Target:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
```

## Local Persona Read

### Senior Academic Reviewer

The opening now answers the academic reviewer's first question: what is being proposed and why it is
not just fluent text generation. The supervision-interval metric is understandable. The case-study
chapters are framed as proof scenes, which makes their late placement acceptable.

Residual risk: the proposal is still long and will need venue-specific submission shaping. The current
document is a serious v0, not a final panel packet.

### Seasoned Industrial Manager

The first blocked-action proof helps materially. The manager can now imagine a product behavior: a
premature review packet is refused. This is better than a governance claim or a file archive.

Residual risk: later build sections still need implementation tickets and an executable/fixture package
before the proposal can claim implementation readiness.

### Skeptical AI-Tool Reviewer

The front door now names the fair kill baseline: strong prompt, skill/checklist, reset memo, existing tool,
or thin wrapper can beat or shrink the product if it matches operational protection. This lowers the
smoke-and-mirrors risk.

Residual risk: benchmark wins are not yet executed held-out results.

### First-Year Builder

The first build behavior appears early: protect one consequential action. The later CS63 section gives the
filled `prepare-review-packet` slice and ten-check scoring protocol.

Residual risk: the next build-facing supplement should translate this into tickets, module boundaries,
and acceptance tests.

## Same-Document Patch

The front door was patched after local and Claude review to:

- remove dense "Russian-doll" language from the opening claim box;
- add "concrete blocked-action proof" to the first-page reviewer-feeling statement;
- add the first shipped behavior: refusal to create a premature review packet plus repair path;
- describe the two late case-study chapters as proof scenes, not project history;
- make the Capability 2 case-study purpose more product-facing.

## Rendered Verification

Commands/checks:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
pdfinfo ai_junior_pi_full_proposal_v0.pdf
rg -n "Warning|Error|Overfull|Underfull|undefined|Citation|multiply defined|Fatal|referenced but does not exist" ai_junior_pi_full_proposal_v0.log
```

Results:

- PDF builds successfully.
- PDF page count is 130.
- Warning/error/undefined/citation/fatal scan returns no hits.
- Rendered text on the opening pages includes `concrete blocked-action proof`.
- Rendered text on the opening pages includes `when review is premature, the system refuses to create
  the review packet`.
- Rendered text on the opening pages says the case-study chapters are `proof scenes, not project history`.

## Verdict

```text
CS64_FRONT_DOOR_ALIGNMENT_PASS_WITH_LIMITS_AFTER_NARROW_PATCH
```

This verdict does not certify final proposal readiness, funding readiness, product capability,
implementation readiness, benchmark victory, BGS correctness, runtime/model-file authorization, or
unsupervised autonomy.
