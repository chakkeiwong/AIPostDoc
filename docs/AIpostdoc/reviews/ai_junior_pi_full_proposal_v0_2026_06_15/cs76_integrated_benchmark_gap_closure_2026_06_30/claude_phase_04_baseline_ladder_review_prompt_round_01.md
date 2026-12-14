# CS76 Phase 04 Claude Review Prompt: Baseline Ladder Protocol

READ-ONLY REVIEW ONLY.

Do not edit files, run commands, launch agents, or change state.

Review this bounded summary of the CS76 Phase 04 fair baseline ladder protocol. Do not request full artifact
directories.

Artifacts created:

- `baseline_ladder_protocol_2026_06_30.md`
- `baseline_ladder_protocol_matrix_2026_06_30.json`

Design summary:

- Comparator set is frozen before future execution:
  direct_agent, strong_prompt_baseline, skill_checklist_baseline, reset_memo_baseline, thin_wrapper_baseline,
  ai_junior_pi_product_controller.
- All non-product comparators are eligible and can win or tie with equivalent operational evidence.
- `ai_junior_pi_product_controller` is blocked pending runtime preflight and must not be counted as a loss.
- Same-surface rule freezes family/fixture, visible packet, visible condition policy, scorer/hash, extraction path,
  retry/tuning budget, allowed artifacts, and non-claim boundary.
- Tuning/retry budget: no prompt tuning after outputs, 0 retries, malformed output scored as extraction failure
  unless predeclared, no within-comparison model/temperature changes, no wrapper-filled acceptance-critical fields,
  no hidden answer-key access.
- Invalid comparison rules include comparator-set changes after outputs, budget changes after outputs, scorer
  changes after outputs, hidden answer-key access, wrapper-filled fields treated as model output, blocked product
  lane counted as loss, and weak/convenient baseline only.

Checks already run:

- JSON validation confirms comparator set, product blocked semantics, 0 retries, and invalid comparison rules.
- Full benchmark self-tests pass.

Question:

Is this protocol sufficient to close Phase 04 as protocol-only, without claiming a baseline winner or AI Junior PI
superiority?

Check:

- hidden unfair baseline;
- unfrozen budget or comparator set;
- skipped/blocked baseline counted as loss;
- product lane simulated;
- weak baseline only;
- proxy metric promoted to winner;
- artifact mismatch.

Findings first. End with exactly:

VERDICT: AGREE

or

VERDICT: REVISE
