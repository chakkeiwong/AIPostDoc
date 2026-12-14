# AI Junior PI Independent/Persona Review After First Full Draft Plan

Date: 2026-06-19

Frontier:

```text
INDEPENDENT_REVIEW_AFTER_FIRST_FULL_DRAFT_CANDIDATE
```

Master-program row:

```text
0.859CS47 post-first-full-draft next frontier
```

## Purpose

Run a local no-disclosure independent/persona review of the 94-page first full-draft candidate and
repair the proposal itself where a skeptical reviewer would still feel a professional reason to
reject. This is not a request for external Claude/third-party review, not a web search, and not a
new proof artifact.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| friendly self-review | `ACTIVE_RISK`: use multiple skeptical personas with separate rejection modes |
| stale front-page status | `FOUND_FIXABLE`: front page still says the next review is whole-document assembly after that review has already happened |
| artifact addition instead of proposal repair | `REJECTED`: patch the proposal source when the issue is reader-facing |
| final proposal overclaim | `PASS_WITH_LIMIT`: label as locally persona-reviewed first-draft candidate, not final dossier |
| external-disclosure drift | `PASS`: local review only; no Claude, no web, no external service |
| benchmark/product overclaim | `PASS`: preserve non-claims; no new benchmark result is created |

Audit verdict:

```text
PASS_FOR_LOCAL_INDEPENDENT_PERSONA_REVIEW_ONLY
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Would several skeptical but fair reviewer personas find the first full-draft candidate persuasive enough for a next serious review, and what same-artifact repairs are needed now? |
| comparator | A proposal that is technically careful but triggers negative reader emotion: “too many artifacts,” “vaporware,” “missing implementation substance,” “just prompts/tools,” or “not enough evidence to fund” |
| primary criterion | Persona review identifies kill risks and patches at least one reader-facing weakness in the proposal/source if repairable |
| veto diagnostics | no same-artifact repair despite fixable reader issue; final-status overclaim; external disclosure; product/benchmark/win claim without evidence |
| explanatory diagnostics | persona review record, patched TeX, rebuilt PDF/text, packet index update, master-row close |
| non-claims | not external independent review, not final proposal, not funding readiness, not product capability, not benchmark completion |
| artifact targets | proposal TeX/PDF/text, packet index, review record, close record |

## Personas

```text
panel_chair_generalist
senior_macro_finance_reviewer
industrial_ai_systems_practitioner
skeptical_prior_art_reviewer
budget_program_officer
first_year_builder_proxy
```

## Planned Work

1. Read the current first full-draft candidate structure and key sections.
2. Write a persona review with kill-risk findings and same-artifact repair actions.
3. Patch the proposal source, focusing on stale status and panel-kill-risk framing.
4. Rebuild PDF/text, scan log, and confirm rendered markers.
5. Patch packet index, master plan, and close record.

## Closure Standard

This frontier closes as:

```text
CLOSED_PASS_LOCAL_INDEPENDENT_PERSONA_REVIEW_WITH_SAME_ARTIFACT_REPAIR
```

only if the review record exists, proposal source is patched, PDF/text rebuilds, rendered text
contains the new independent-review markers, and the final status remains first-draft candidate
rather than final proposal.

## Result

Closed on 2026-06-19 as:

```text
CLOSED_PASS_LOCAL_INDEPENDENT_PERSONA_REVIEW_WITH_SAME_ARTIFACT_REPAIR
```

Review record:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/independent_persona_review_after_first_full_draft_2026_06_19.md
```

Same-artifact repairs:

- Updated the front-page `Current status` from stale whole-document-assembly language to:
  locally persona-reviewed first full-draft candidate after local proof-ladder and assembly repairs.
- Added front-page `What could still kill this proposal`, naming the main failure modes:
  strong prompt/skill/reset memo/tool/thin-wrapper baseline match, no supervision-interval
  improvement, repeated held-out benchmark failure, implementation invisibility, and negative
  reader emotion.
- Updated the packet index status to
  `LOCALLY_PERSONA_REVIEWED_FIRST_FULL_DRAFT_CANDIDATE_WITH_LIMITS`.

Checks:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
PYTHONPATH=src python3 -m pytest tests/test_ai_junior_pi_cli.py -q
pdfinfo ai_junior_pi_full_proposal_v0.pdf
```

Results:

| check | result |
| --- | --- |
| PDF rebuild | passed |
| PDF page count | 94 pages |
| text extraction | passed |
| log marker scan | no `Warning`, `Error`, `Overfull`, `Underfull`, `undefined`, `Citation`, or `multiply defined` matches after final build |
| focused tests | `48 passed` |
| rendered marker check | confirmed `locally persona-reviewed`, `What could still kill this proposal`, `downloadable research tool`, `thin wrapper matches`, and `does not extend the safe supervision interval` |

Review verdict:

```text
LOCALLY_PERSONA_REVIEWED_FIRST_FULL_DRAFT_CANDIDATE_WITH_LIMITS
```

Non-claims remain binding: not external independent review, not final proposal, not final submission
dossier, not funding readiness, not proposal acceptance, not product capability, not benchmark
completion, not AI Junior PI win over baselines, not BGS correctness, not thesis progress, not
external disclosure, not runtime/model-file authorization, and not unsupervised autonomy.
