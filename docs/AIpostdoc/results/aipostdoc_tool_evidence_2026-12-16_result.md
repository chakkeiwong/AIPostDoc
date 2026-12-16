# Tool-evidence integration result

**Status**: the repaired matched run stopped at its declared deadline. The raw
condition completed 14 answers and the envelope condition completed 11. Eleven
intact pairs were source-reviewed. The last three tasks are incomplete and do
not enter the comparison. The output is a partial development result, not a
ranking or a promotion decision.

**17 December follow-up.** The [fresh fourteen-pair repeat](aipostdoc_reuse_closure_2026-12-17_result.md#what-the-full-tool-comparison-changes)
completed both arms. The original grades below are historical. Rereading
RA02-A against lines 517–518 changed both grades to partial. The replies
cited the converse of the requested implication.

## Question and evidence contract

The question is whether a source-linked evidence envelope changes model
decisions when the model receives the same underlying tool results without
case labels. The model is Qwen2.5-7B-Instruct Q4_K_M. Both conditions use the
same fourteen bank-05 questions and source excerpts, saved tool requests and
results, ChatML response format, greedy decoding, seed 0, CPU-only runtime, six
threads, 4096-token context, and 512-token answer cap. The result is a bundled
comparison because the envelope adds provenance and a field index and restores
three native Dynare fields omitted from the earlier projection.

| Item | Prespecified value |
| --- | --- |
| Task inputs | Fourteen source-pinned tool cases from the visible bank-05 development set |
| Input SHA-256 | `a21839544e43902d880e690409282f2d93ad11a88fbf77a3f175da9a3b152b93` |
| Raw tool-output SHA-256 | `8d7b9b61a7c766bec57b44838520f7b1a4aba1c2f8b28b5deab6bb5f7272c4f6` |
| Envelope SHA-256 | `564d255d225536528e3d2879e1a4db59c14065cdb25146186270c7487994373b` |
| Model SHA-256 | `1875fb29e8c91c86615c00e92d8b4114e56bc24359adb5a8db8b36452fae4a49` |
| Primary criterion | Source-supported decisions scored against the same key and pinned excerpts |
| Vetoes | Any prompt label leak, evidence or digest mismatch, invalid response, truncation, unsupported certainty, or new wrong decision attributable to the envelope |
| Explanatory evidence | Task-level score changes, source citations, field pointers, prompt and answer tokens, and elapsed time |
| Limit | One completion per condition and case, one reviewer, visible development key, no statistical uncertainty analysis |
| Non-claims | No general ranking, causal isolation of formatting, held-out performance, tool correctness, product readiness, or AI-PostDoc capability acceptance |

The 17 December audit corrected a transcription omission in the envelope
digest above. Both saved copies and the original launcher agree on all 64
digits. It also corrected the DM02-B pointer entry below. The pointers
belong to the separate field-citation run. The sanitized answer cited
the test and support matrix. The files and eleven-pair grades are unchanged.

The initial raw-output run scored 3 pass, 10 partial, and 1 fail. The first
envelope run scored 1 pass, 12 partial, and 1 fail. Review later found task
identifiers in envelope `task_id` fields and ResearchAssistant fixture paths.
Those earlier counts are retained to diagnose failures but are excluded from
the raw-versus-envelope inference. The follow-up field-citation instruction
scored 0 pass, 11 partial, and 3 fail. It was also produced before the
renderer repair. None of these counts establish a method ranking.

## Harness repair and matched-input checks

The runner now removes task IDs from the envelope and fixture paths from
ResearchAssistant output at the final model-input boundary. It rejects
unexpected labels, duplicate or missing tool rows, and task/tool-route
mismatches. Bank rebuilding verifies exact task text, pinned source objects,
file hashes, and line ranges. Envelope construction confirms the source
payload, requests, and restored Dynare values. The runner records the execution
commit and the commit that produced the bank separately.

Before inference, the new launcher checked that the raw and envelope payloads
have identical parsed values for all fourteen common tool results after
sanitization. It also resolved all 95 indexed JSON pointers against the saved
envelope and checked exact task/source/tool hashes. The raw condition preflight
passed with a largest prompt of 2301 tokens. The envelope preflight passed
with a largest prompt of 2972 tokens. Both fit the 4096-token context with a
512-token answer allowance and 128-token reserve. The matched prompt hashes
are saved in `runs/aipostdoc_claim_linked_tool_evidence_2026-12-16/matched-02/`.

The 42 earlier prompts across the raw, envelope, and field-citation conditions
were replayed offline. Four raw ResearchAssistant prompts and all 28 structured
prompts exposed task labels. Those answers are retained for debugging and are
excluded from inference. In the repaired run neither condition exposed a task
label. The ten raw prompts that were already clean produced byte-identical
answers and prompt hashes. All 95 indexed fields still resolved to the same
underlying values.

The earlier four full 7B conditions used 4215.422 seconds of recorded
generation time. The repaired comparison was capped at 2460 seconds including
preflight, startup, and both conditions. Its absolute runner deadline precedes
the campaign cutoff of 17 December 2026 at 01:20 Asia/Shanghai. The full plan
and pre-run audit are in
[`aipostdoc_case_label_matched_envelope_2026-12-16.md`](../../plans/aipostdoc_case_label_matched_envelope_2026-12-16.md).

## Task review

Scores below use the existing rule. A pass contains the requested decision,
the material keyed facts, source support, and a justified next check. A partial
answer has the central direction but omits a material fact or leaves support
unclear. A fail is wrong or unsupported on the requested result. The reviewer
checked answers against the task key and exact source lines. Envelope pointers
were checked against the referenced values, separately from source citations.
The saved raw output is SHA-256
`ab34b3f6a8136e80677881c58c2c25749ba371873906076c552ffba45f19ce6b`; the
eleven-answer envelope prefix is SHA-256
`913baa2a7417a45bc2d2190b44d072ccdf98458e57900915f22b1a036d0c5fe2`.

| Task | Raw JSON | Evidence envelope | Source-based finding | Pointer finding |
| --- | --- | --- | --- | --- |
| BF02-A | Partial | Partial | Gives 0.5 but omits the mean count and derivation | None cited |
| BF02-B | Partial | Partial | Gives K=19 but omits the equation and new-candidate implication | None cited |
| DM01-A | Partial | Partial | Gives status and equation count, omitting translatable and unsupported counts and the diagnostic-only boundary | None cited |
| DM01-B | Partial | Partial | Recognizes incomplete translation but does not identify the two unsupported expressions and the one translatable equation | None cited |
| DM02-A | Partial | Partial | Gives all requested counts, tags, and offsets, but adds an unsupported doubt about the explicit tag order | None cited |
| DM02-B | Fail | Pass | Envelope names `run_model`. Raw names `summarize_runs`, which reads existing runs. | No JSON pointer. The envelope answer cites test lines 62–63 and support matrix lines 38–46. |
| RA01-A | Partial | Partial | Both identify ambiguity but omit some required edition/status details | None cited |
| RA01-B | Partial | Partial | Neither answer cleanly states both the `version_two` ID and the two expected lookup outcomes without contradictory uncertainty | Two pointers resolve to both candidate records and the `version_two` value; one is not listed in the field index |
| RA02-A | Pass | Pass | Correctly classifies the claim as requiring interpretation and explains the conditional boundary | No pointer cited |
| RA02-B | Partial | Partial | Correctly leaves the relation undetermined but omits that the source statements conflict and that the tool does not resolve the conflict | No pointer cited |
| AP01-A | Fail | Fail | Both say the delivered paragraph mismatches the file, although the pinned state reports `matches_file=true`; both miss validation of revision 2 | No JSON pointer cited, though the tool result contains `matches_file=true` and `validation_current=false` |
| AP01-B | Not scored | Incomplete | Envelope condition did not finish this task; raw-only answer excluded from paired scoring | Not reviewed |
| AP02-A | Not scored | Incomplete | Envelope condition did not finish this task; raw-only answer excluded from paired scoring | Not reviewed |
| AP02-B | Not scored | Incomplete | Envelope condition did not finish this task; raw-only answer excluded from paired scoring | Not reviewed |

| Condition | Pass | Partial | Fail | Incomplete |
| --- | ---: | ---: | ---: | ---: |
| Raw tool JSON, among 11 paired tasks | 1 | 8 | 2 | 0 |
| Evidence envelope, among 11 paired tasks | 2 | 8 | 1 | 3 unpaired tasks |

## Inference status

| Evidence class | Status |
| --- | --- |
| Hard veto screen | Passed for the 11 intact pairs. No task labels leaked, all completed answers parsed and ended with `stop`, and source, tool, model, and prompt hashes matched. The overall run remains incomplete because three envelope answers are missing. |
| Viable candidates | The envelope remains a development candidate. It corrected `DM02-B` and introduced no new wrong decision on the paired cases. Both conditions fail `AP01-A`. |
| Statistically supported ranking | None is supported by this design. |
| Descriptive differences | One task changed from fail to pass. For the 11 pairs, raw generation took 973.811 seconds and envelope generation took 1224.383 seconds. Token and runtime differences are descriptive. |
| Default readiness | Not tested. The envelope remains a development candidate. |
| Next evidence needed | A new independently authored development bank with case labels absent and source-based review. Repeat completions or a justified uncertainty method are needed before ranking methods. |

## Decision

| Decision | Primary criterion status | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Raw JSON versus envelope | Partial. One envelope answer corrected the named next operation | No new wrong decision on 11 intact pairs; three envelope answers are missing | One visible bank, one answer per task, one reviewer, bundled changes, incomplete arm | Keep the envelope as a development candidate and test it on a new bank before building further integration code | No general benefit, superiority, or best tool claim |

This test concerns a narrow evidence-presentation choice after deterministic
tool execution. It does not test open literature retrieval, autonomous tool
selection, multi-tool planning, a complete research program, reader-facing
scholarly writing, or the active R1 literature-survey gate. Failure of either
condition is evidence about that candidate on these cases and does not
invalidate the broader tool-integration question.

The envelope's `field_index` did not list the nested `paper_id` path used in
the `RA01-B` answer, although the path resolved to `version_two` and supported
the claim. After the run, the field map was updated to index `paper_id` as tool
evidence, with a focused regression test. The saved run was not regenerated.
The offline verifier now checks saved envelope records against the original
tool payloads and provenance instead of rebuilding historical envelopes with
the current field map. The run-level check is recorded at
`runs/aipostdoc_claim_linked_tool_evidence_2026-12-16/matched-02/verification.json`.

## Red-team note

The strongest alternative explanation for a positive envelope result is that
the model responds to the additional source, provenance, and restored Dynare
fields rather than to the index or presentation. The result would be overturned
by a fresh-bank replication that showed no similar case-level changes. The
weakest evidence remains the visible, small task set and a single human review.
