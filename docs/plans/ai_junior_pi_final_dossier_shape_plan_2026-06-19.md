# AI Junior PI Final-Dossier Shape Plan

Date: 2026-06-19

Frontier:

```text
EXTERNAL_OR_FRESH_REVIEW_AUTHORIZATION_OR_FINAL_DOSSIER_PLAN
```

Master-program row:

```text
0.859CS48 post-persona-review finalization frontier
```

## Purpose

Close the post-persona-review frontier by deciding the shape of the next proposal package. The
current 94-page PDF is a locally persona-reviewed first full-draft candidate with real evidence, but
it is not yet a final submission dossier. This step decides what belongs in a persuasive main
proposal, what belongs in an evidence supplement, what should be cut or demoted, and what must wait
for target-format or external-review authorization.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| page count mistaken for persuasiveness | `ACTIVE_RISK`: a single 100-150 page wall can punish the reviewer for caring |
| over-compression into a short pitch | `ACTIVE_RISK`: a few-page document would revive the "weekend script" objection |
| appendix used defensively | `REJECTED`: appendix/evidence material must reward a skeptical reader by answering a concrete question |
| stale PDF status | `PASS_WITH_LIMIT`: do not claim the existing PDF is final; record this as a package-shape decision |
| target venue absent | `PASS_WITH_LIMIT`: choose a venue-neutral default and keep target-format adaptation as a next frontier |
| external-review drift | `PASS`: this is local-only; no Claude, web, or external disclosure |
| product/benchmark overclaim | `PASS`: no benchmark win, product capability, funding readiness, or proposal acceptance is created |
| plan drift | `PASS`: CS48 is the active master row and this plan closes that row |

Audit verdict:

```text
PASS_FOR_LOCAL_FINAL_DOSSIER_SHAPE_DECISION_ONLY
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | What final-dossier architecture makes the proposal most persuasive to a skeptical senior reviewer without hiding missing proof? |
| comparator | Either a terse few-page pitch that feels trivial, or a single massive artifact wall that feels like process residue |
| primary criterion | A decision artifact exists that specifies main proposal, supplement/evidence drawers, section disposition, page targets, reader purpose, and next frontier |
| veto diagnostics | calls the current PDF final; treats appendix size as progress; hides missing benchmark/product proof; creates external disclosure; edits TeX/PDF without rebuild |
| explanatory diagnostics | current packet index, current rendered proposal text, CS46/CS47 reviews, final-dossier decision artifact, packet-index pointer, master-row close |
| non-claims | not final proposal, not final submission dossier, not funding readiness, not product capability, not benchmark completion, not AI Junior PI win |
| artifact targets | this plan, final-dossier shape decision, packet index, master plan row, close record |

## Planned Work

1. Inspect the current packet status and first full-draft candidate framing.
2. Write a local final-dossier shape decision: main proposal, evidence supplement, page targets, and
   section disposition.
3. Patch the packet index so future readers know the PDF is a first-draft candidate with a recorded
   final-package architecture.
4. Patch the master plan to close CS48 and open the next frontier.
5. Run local marker checks. Because this step does not patch TeX/PDF or code, no LaTeX rebuild or
   code test is required unless checks show stale rendered claims.

## Closure Standard

This frontier closes as:

```text
CLOSED_PASS_FINAL_DOSSIER_SHAPE_DECISION_LOCAL_ONLY_WITH_LIMITS
```

only if the decision artifact exists, the packet index points to it, the master plan closes CS48
with honest limits, and the next frontier is explicit.

## Result

Closed on 2026-06-19 as:

```text
CLOSED_PASS_FINAL_DOSSIER_SHAPE_DECISION_LOCAL_ONLY_WITH_LIMITS
```

Decision artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/final_dossier_shape_decision_2026_06_19.md
```

Decision:

```text
Use a 45-60 page reader-first main proposal plus a purposeful evidence supplement, not a single
undifferentiated wall and not a short pitch.
```

Checks:

```text
rg -n "FINAL_DOSSIER_SHAPE_DECIDED|final_dossier_shape_decision_2026_06_19|0.859CS49" ...
```

Non-claims remain binding: not final proposal, not final submission dossier, not external review,
not funding readiness, not proposal acceptance, not product capability, not benchmark completion,
not AI Junior PI win over baselines, not BGS correctness, not thesis progress, not external
disclosure, not runtime/model-file authorization, and not unsupervised autonomy.
