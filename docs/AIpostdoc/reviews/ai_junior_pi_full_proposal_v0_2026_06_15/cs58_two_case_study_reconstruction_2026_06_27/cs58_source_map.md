# CS58 Source Map

Date: 2026-06-27
Status: Phase 0 result, adversarial-depth addendum patched

## Purpose

This source map identifies the evidence classes for the CS58 two-case-study reconstruction block. It is
not a file census and not a proof that AI Junior PI works. Its job is to identify which sources support
which recurring failure mechanisms and where the evidence limits are.

## Scale Evidence

Direct counts in the current checkout:

| area | count command | result |
| --- | --- | ---: |
| BGS foundation corpus | `find docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28 -type f | wc -l` | 25,171 |
| BGS-named files under `docs/AIpostdoc` | `find docs/AIpostdoc -path '*bgs*' -type f | wc -l` | 25,585 |
| current AI Junior PI proposal packet | `find docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15 -type f | wc -l` | 362 |
| BGS plan files | `find docs/plans -maxdepth 1 -type f -iname '*bgs*' | wc -l` | 211 |
| AI Junior PI / Workbench / proposal / Postdoc plan files | filtered `find docs/plans -maxdepth 1 -type f` | 261 |

Interpretation: these counts prove scale and repeated work, not correctness, insight, or product
capability. They justify a reconstruction study only because the representative samples show repeated
failure mechanisms that ordinary prompt/checklist discipline did not reliably prevent.

## Representative Source Classes

| source class | sampled evidence | supports | limits |
| --- | --- | --- | --- |
| Damaged-paper failure archaeology | `bgs_failure_archaeology_matrix.md` | source/implementation authority conflict, branch decay, diagnostic overread, no-run leakage, stale frontier, sidecar memory loss, unreadable honesty | backstage evidence; public proposal must translate to ordinary scenes |
| First finite-candidate diagnostic ladder | `d6_result.md`, `candidate_ladder_matrix.md` | all eight finite candidates survived parser/residual/steady/check diagnostics; zero residuals did not choose model | D6 is runtime evidence from an authorized BGS lane, but CS58 does not authorize new runtime |
| Current-best restricted candidate consolidation | `current_best_restricted_candidate_report_d114.md`, `blocker_table_d114.md` | current-best restricted candidate remains diagnostic-only; controller stopped early after D112; major blockers remain | private BGS details are too dense for public chapters without translation |
| CS54 mechanism autopsy results | `cs54_phase_01_bgs_failure_mechanism_result_2026_06_21.md`, `cs54_phase_02_proposal_failure_mechanism_result_2026_06_21.md`, `cs54_phase_03_product_design_translation_result_2026_06_21.md` | existing mechanism cards and product-object translations | useful substrate but too table-like and private for final public chapters |
| Controller failure atlas | `controller_failure_atlas_2026_06_26.md` | generic controller failures across both cases | atlas IDs should remain backstage |
| Current public case chapters | `ai_junior_pi_full_proposal_v0.tex` / PDF text, sections 21-22 | improved public story after zero-private rewrite | readable but not yet deeply evidenced relative to corpus scale |
| Proposal-writing reader reviews | `cs56_target_reader_review_expanded_proposal_2026_06_22.md`, `cs57_first_time_reviewer_rewrite_close_record_2026_06_22.md`, `first_time_reviewer_law_2026_06_22.md` | polished but opaque proposal, private vocabulary leakage, reader-pull law, same-artifact repair | mostly review-level evidence; must be paired with public-document deltas |
| Proof slices and product-surface trials | `pr01_executable_proof_slice_package_2026_06_18`, `bp01_protected_candidate_family_package_2026_06_18`, `supervision_interval_si01_local_trial_2026_06_19`, `tool_integration_local_proof_2026_06_19` | first protected action, branch preservation, wrong artifact absence, supervision interval trial, tool authority boundary | seed evidence only; no held-out benchmark win or product capability claim |
| Comparator/baseline packages | `baseline_skill_prompt_comparator_design_2026_06_18`, `comparator_replay_package_2026_06_18` | fair baseline design and strong-baseline challenge | mostly design/replay substrate; cannot claim broad baseline win |
| This conversation | user critiques and rapid CS58 precursor output | live example of producing plausible structure too quickly and overclaim risk from 5-minute study | not independently archived except conversation context; should be described generically as "the current planning episode" |

## Adversarial-Depth Sampling Addendum

After the first repaired CS58 package, a second depth pass sampled additional anchors because the package
still risked treating artifact existence as completion. These anchors sharpen the source map:

| anchor family | sampled anchors | strengthened claim | boundary |
| --- | --- | --- | --- |
| work-block continuation | D112, D113, and D114 close/report artifacts | a valid subresult can be correct and still not be the end of the goal | no claim of final BGS truth or posterior validity |
| diagnostic-contract failure | D117 close record and ensemble diagnostic ledger | the system must audit whether a diagnostic gate is valid for the method, not only whether the number looks acceptable | no sampler or posterior promotion follows |
| protected-transition proof slices | PR-01, BP-01, HBP-01, HBP-02, and SI-01 close records | first protected actions can block forbidden side effects and preserve ambiguity | seed proof only, not a held-out benchmark win |
| fair-baseline design | strong prompt, skill-file, templated-audit, thin-wrapper, and direct-agent comparator package | baseline challengers must be real and may beat or narrow the product | no baseline execution result is claimed |
| live controller failure | the user's correction after premature CS58 close | future long-goal closure needs an explicit depth gate | conversation evidence must be translated into public prose, not pasted as private history |

## Evidence Limits

- The source map does not certify final proposal readiness.
- Large file counts are not proof; they are only scale evidence.
- Existing mechanism cards are strong substrate but do not replace a serious case-study reconstruction.
- Product proof slices show first protected transitions, not broad AI Junior PI capability.
- This CS58 run must not create new model files, YAML/configuration artifacts, runtime outputs, or final proposal prose.

## Phase 1/2 Handoff

Proceed to representative episode inventory with these required episode families:

1. source authority conflict;
2. branch family decays toward single model;
3. narrow diagnostic becomes emotionally overstrong;
4. no-run or no-authoring boundary leaks under helpful language;
5. safe work block stops too early or stale frontier remains active;
6. honest report becomes unreadable;
7. proposal draft becomes careful but purpose-opaque;
8. tables/evidence overwhelm rather than persuade;
9. "text files plus LLM" objection remains unanswered;
10. architecture nouns hide missing build contracts;
11. side review substitutes for same-document repair;
12. short-clean draft deletes substance;
13. this conversation repeats the "quick plausible substrate" failure.

## Non-Claims

No final chapter readiness, product capability, benchmark win, BGS correctness, runtime/model-file
authorization, final proposal readiness, or funding readiness follows from Phase 0.
