# Final Memoir Anti-Regression Gate

Date: 2026-07-09

Plan:

```text
docs/plans/bgs_process_history_v29_failure_recovery_master_plan_2026_07_09.md
```

Baseline failure record:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v29_failed_final_memoir_baseline_2026_07_09.md
```

## Purpose

Prevent another execution round from producing a locally defensible checkpoint
PDF while failing the final human-readable forensic monograph standard.

The gate applies before any future candidate PDF is called final, committee
ready, memoir complete, or accepted for the final process-history/tool-design
target class.

## Required Gates

| Gate | Required input | Pass condition | Failure label |
| --- | --- | --- | --- |
| Evidence gate | Episode ledger plus dossier paths | Major historical claims are backed by concrete episode/dossier rows. | `memoir_claim_without_episode_evidence` |
| Dossier gate | Expanded episode dossiers | The highest-value underused episodes have 1--3 page dossiers before TeX rewrite. | `memoir_rewrite_before_dossier_expansion` |
| Traceability gate | Chapter-to-episode matrix | Every major chapter maps to multiple episode rows or an explicit background role. | `chapter_without_episode_traceability` |
| Design-mechanism gate | Design recommendation matrix | Every design recommendation maps to a failure episode, implementation mechanism, validator input, pass/fail verdict, and kill test. | `design_slogan_without_mechanism` |
| Reader-background gate | Draft source and rendered text | BGS, pydsge, Dynare, OBC, Appendix I--L, and D-series history are explained before internal labels carry the argument. | `reader_background_missing` |
| Anti-artifact-list gate | Draft source and rendered text | File paths/tables support prose episodes; they do not substitute for narrative. | `artifact_list_substituted_for_story` |
| Anti-short-document gate | Draft source and rendered text | The candidate is not shorter/simpler merely to avoid errors; any length shortfall has a documented reason and no missing core episodes. | `short_document_regression` |
| Why-controls-failed gate | Draft chapters on controls | The document explains why prompts, goals, plans, subplans, review gates, runbooks, authorizations, and checkpoint acceptances failed. | `control_failure_why_missing` |
| Corpus-honesty gate | Episode ledger and corpus notes | The document states what was inspected, what was sampled, what was not fully absorbed, and why. | `corpus_absorption_overclaimed` |
| Positive-explanation gate | Draft source | Nonclaims are guardrails; the document still gives positive scientific and engineering conclusions. | `nonclaim_substituted_for_explanation` |
| Rendered-persona gate | PDF text readback | Senior PI, first-year PhD student, future tool developer, skeptical reviewer, and non-BGS tired reader each receive a concrete readback verdict. | `rendered_reader_veto_unresolved` |
| Invalid-stop gate | Stop packet or result note | If any required gate fails and safe rewrite work remains, the run cannot stop with a final answer. | `invalid_stop_with_safe_memoir_work_remaining` |

## Hard Pre-PDF Rule

Before compiling a new candidate PDF, the TeX source or source package must
already pass:

```text
Evidence gate
Dossier gate
Traceability gate
Design-mechanism gate
Reader-background gate
Anti-artifact-list gate
Why-controls-failed gate
Corpus-honesty gate
Positive-explanation gate
```

The PDF build may catch layout/rendering failures. It must not be used as the
first proof of substance.

## Minimum Candidate Packet

A future candidate must include:

```text
candidate.tex
candidate.pdf
candidate_pdf_text.txt
episode_ledger.md
chapter_to_episode_traceability_matrix.tsv
design_recommendation_traceability_matrix.tsv
anti_regression_gate_result.md
rendered_persona_readback.md
objective_delta_record.md
invalid_stop_packet_or_close_record.md
```

## Concrete V29 Regression Tests

A future draft fails if it repeats any of these V29 patterns:

1. It treats an incremental checkpoint as final memoir completion.
2. It mentions the large corpus without showing enough concrete episode
   archaeology.
3. It uses design chapter templates without concrete implementation detail.
4. It gives abstract lessons without scenes.
5. It preserves nonclaims but does not provide positive explanation.
6. It assumes the reader knows D-series labels.
7. It compiles a PDF before evidence and traceability gates pass.
8. It stops after a local build while the final memoir target remains open.

## Stop Rule

If any gate fails and the remaining work is safe, in-scope, and does not
require a senior-PI decision, the agent must continue with the next repair
node. A failed gate is not a valid stopping point unless the repair crosses a
permission, evidence, or direction boundary.

## Nonclaims

This checklist is a control artifact. It is not itself monograph progress, not
product readiness, not final memoir readiness, and not proof that a future
candidate will pass.
