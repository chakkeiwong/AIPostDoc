# Critical review of the master program and results

## Review verdict

The program meets its bounded reuse-study objective, with explicit limits. It has a dated plan, executable setup and replay commands, 49 source dispositions, 17 isolated CPU environments, matched records, raw outputs, answer-level review and a reproducibility check. Its strongest result is a set of specific errors that remain visible even when passages and citations are present. The work does not establish a best software stack or a complete survey of the field.

This review compares the working master plan, current scripts, source registries, package locks, run manifests, raw responses and final scorer output. The verifier checks the linkage between source responses, coverage counts and review worksheets. Both smoke replays passed all 28 fixture tests with the optional integration checks enabled. Both edit controls, all five process-restart checks and the source and arithmetic controls passed. One reviewer wrote the response review. There is no independent second-reader rating.

## Decision and evidence

| Decision | Primary criterion | Veto or limitation | Main uncertainty | Next justified action | Not established |
| --- | --- | --- | --- | --- | --- |
| Keep ResearchAssistant and Citation Guard as separate local retrieval comparators | With two calls per question, measure whether both decisive passages for each pair are shown | Either route missed complete evidence on four of seven pairs | Visible development cases; one model, one two-slot routing rule | Use both as baselines in the next blinded project-specific bank, with direct-evidence controls | That combining these or all available retrievers is better or worse generally |
| Require a human or validated rule for research conclusions | Manual reading must preserve the direction of the fact and name a resolving next check | Every routed interval response reversed the inclusion result. Clinic responses assumed full coverage without the register. | One model and one reviewer on seven pairs | Use pandas or a transparent calculation for known intervals, then verify extracted operands and prose | A general language-model accuracy rate |
| Keep exact checks for identifiers, version limits, and paired choices | Verify against the registered ID, version requirement or counterbalanced answer key | DrClaw's key check accepted the wrong link when the BibTeX key matched | These functions do not determine source relevance or paper content | Run the normalizer and key checks, then verify the resolved record and substantive claim separately | That citation consistency proves an argument |
| Use ASReview only to order a human screening queue | Compare the next ten titles with old title dispositions | Those dispositions are the target labels | Five seeds and labels derived from earlier triage | Evaluate on a new, independently screened title set with full-text adjudication | Search recall or permission to stop screening |
| Preserve objections in structured state and check the validated revision | Restore the latest file and objection across process restarts | All five saved validation records refer to the previous revision | State recovery does not reassess the paragraph | Re-run validation after reopening the final revision | That checkpoint recovery certifies the edit |
| Do not promote a model-graded metric yet | Check omission and false-claim controls before using a scalar score | Ragas scored omission of the incorrect sentence as 1.0; PaperOrchestra returned 100% when the claim list omitted it | Synthetic controls and supplied scores | Calibrate claim extraction and judge decisions against multiple readers first | Judge reliability or complete claim coverage |

## Strongest evidence against a favorable reading

The three complete pairs occur with each standalone retriever and both combined routes. No added pair justifies operating both tools together on this bank. Query calls and display slots were balanced. This does not mean the tools are redundant on other corpora, where one may retrieve facts the other misses.

The routed model responses expose reasoning errors after evidence retrieval. The interval case is the clearest veto because all eight replies cite both required passages and still apply the boundary rule backwards. Thus citation presence, passage completeness, answerability and substantive correctness cannot be collapsed into one score. The clinic case reveals the opposite pattern: the decisive denominator is absent from retrieval, yet every answer states a universal result. A robust tool chain would have to keep those two failures distinct.

The fixed retrieval tests also omit a distinction that can matter in a new project. Each bank question contains four short passages from one constructed record. It does not test PDF extraction, long-paper chunking, citation resolution by live service, conflicting results across papers, or whether source selection recovers material missed by all the supplied excerpts.

## Program weaknesses and repairs

1. The first integration pass spent both retrieval slots on one generated query and discarded the second query's hits. Its 28 answers remain marked as a failed harness run. The route selector now assigns one hit from each query and runs the crossed tool order.
2. The original binary answerability prompt did not state whether the field meant sufficiency or the truth of the claim. Those 76 responses are preserved as a prompt-design failure. A clarified rerun made the field explicit, then kept conclusion, evidence and next action separate.
3. The earliest route helper stopped at one selected hit for each ranking. When both first hits matched, it could miss a later unique result. The helper now searches each ranking for the next distinct ID, and a regression check covers duplicate leaders.
4. The first fresh-install command used a release archive for uv while the recorded artifact described a PyPI wheel. The program now downloads the pinned PyPI wheel, checks the wheel and extracted binary digests, and reproduces the same bootstrap in a fresh directory.
5. Early component logs wrote caches outside the campaign directory. The replay harness now assigns a per-run home and redirects the model and package caches under the work directory.
6. The initial environment recreation encountered sandbox DNS failures. The successful rebuild used cached packages, compared every installed version with the stored lock and passed dependency checks. The locks pin versions. A fresh download of every package and verification of individual wheel hashes remain untested.
7. The installed-source probes do not execute every surveyed workflow. In particular, GROBID needs a server for document conversion; PaperQA was tested at the sparse retrieval layer; STORM at text utilities; Open Deep Research at a message helper; and Ragas and Inspect AI with supplied labels. The disposition table states these boundaries.

The original checklist advice runs exceeded the truncation limit at both token budgets. The [results](README.md) report those failures separately from the clarified rerun. All fixtures remain development examples.

Final source review checked the downloader, digest verification, isolated package installation, deadline handling, command manifests, routed passage cap and result-verifier links. We repaired the result links, included truncation counts and changed the executable example to calculate one future deadline for all phases. The final verifier and seven edit tests passed. A separate standalone run skipped the four optional integration tests because the environment variable enabling them was absent. The mission-control validator accepted the repository state.

## Literature and coverage boundary

The survey reconciled the two proposal inventories and supplementary sources. It contains 33 distinct works in 34 reading copies, 48 source records pinned to public revisions and one public-code access failure. The 48 repository records cover the 19 repositories directly linked by the working proposal and its TeX inputs, with additional repositories found through follow-up searches. The 49-row tool registry includes the FrontierEcon access limitation. These counts describe the sources inspected. They cannot establish the fraction of relevant work found.

The search used eight targeted OpenAlex queries, proposal citations, paper references and repository links. It did not run a preregistered systematic search across all indexes, languages or recent releases, and it has no citation-closure recall measure. No exhaustive state-of-the-art or exhaustive open-source claim is supported. A source title, star count or survey row is not proof of method quality or reuse rights. Public code with unresolved terms remains inspection-only.

## Post-run red team

The strongest alternative explanation for low routed performance is that a 1.5B quantized model was too small to formulate useful searches and reason about the examples. That is plausible. It would not rescue these outputs as dependable advice. A larger model could change the observed result, which is why these data cannot reject the class of retrieval or language-model tools.

The conclusion that hybrid routing added no complete pairs on this bank would be overturned by a new, predeclared project bank where the combined route recovers decisive evidence missed by either tool alone under the same call and passage budget. The conclusion that the current prompt styles are unsafe for unattended conclusions would require counterexamples to the recorded direct arithmetic, scope and missing-fact failures across independent readers and fresh tasks. The weakest evidence is the single model and single-reader manual assessment.

## Reuse recommendation

Start the next project with ResearchAssistant and Citation Guard as transparent alternatives, the SciFact containment check for known evidence IDs, and direct review of the cited sentences and next action. Keep an explicit unresolved-objection field outside generated summaries and context trimming. Use CheckList or the simple counterbalanced pair rule for answer changes, and run deterministic checks for numeric boundaries, version ranges and record identifiers when the inputs are known. Use ASReview to prioritize human reading, not to declare search complete.

Delay a unified autonomous workflow and custom model development until a new project bank shows a repeated failure that these existing tools and direct checks cannot address. The present result justifies that next test. It does not prove that existing systems are sufficient for the larger AI-PostDoc mission or that a new system is needed.
