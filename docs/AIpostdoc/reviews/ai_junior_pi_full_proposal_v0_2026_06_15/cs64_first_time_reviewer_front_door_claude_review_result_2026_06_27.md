# CS64 Claude First-Time-Reviewer Front-Door Review Result

Date: 2026-06-27

Target:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt
```

Prompt:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs64_first_time_reviewer_front_door_claude_prompt_2026_06_27.md
```

Command:

```text
timeout 300 bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh --cwd /home/chakwong/python/DynareMCP --name cs64-first-time-front-door-review --model opus --effort high "Read and follow docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs64_first_time_reviewer_front_door_claude_prompt_2026_06_27.md exactly. Do not edit files."
```

## Verdict

```text
FRONT_DOOR_PASS_WITH_LIMITS
```

Claude returned no `MUST_FIX` items.

## Useful Retell From Claude

- Product: a controller layer for AI-assisted research work that turns research state, evidence, and human
  boundaries into allowed or forbidden next actions.
- First proof: a premature review packet is not created; the system returns a blocked verdict and repair
  path instead.
- Case-study role: the damaged-paper case shows why ambiguity, witness authority, and no-run boundaries
  must survive; the proposal-writing case shows why polished prose can still fail if it authorizes the
  wrong next step.
- Kill baseline: a prompt, skill/checklist, reset memo, existing tool, or thin wrapper can beat or shrink
  the product if it matches protected-action blocking, restart inheritance, branch preservation, readable
  packets, and forbidden-side-effect absence.

## Should-Fix Items

Claude recommended a narrow front-door polish:

- make the product sentence, senior-PI pain, and first proof appear even more crisply before document
  framing language;
- reduce opening-page "Russian doll" and "evidence drawer" wording;
- add one plainer sentence stating that the first shipped behavior is refusing to create a premature review
  packet and explaining the repair path;
- state earlier that the two late case studies are proof scenes, not project history.

## Same-Document Patch Applied

Codex patched the opening claim boxes and Capability 2 front-door text to:

- replace the first-page "Russian-doll" framing with product-layer language;
- say the first prototype has a concrete blocked-action proof;
- add the sentence that, when review is premature, the system refuses to create the review packet and
  explains the repair path;
- describe the two late case-study chapters as proof scenes rather than project history;
- reframe the proposal-writing case as proof that more careful prose can still fail when product, first
  build, and decision path are not legible.

## Limits

This review does not certify final proposal readiness, funding readiness, product capability,
implementation readiness, benchmark victory, BGS correctness, runtime/model-file authorization, or
unsupervised autonomy.
