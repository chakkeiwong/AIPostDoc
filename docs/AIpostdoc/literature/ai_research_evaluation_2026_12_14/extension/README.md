# What to integrate and what still needs investigation

14 December 2026 • AIPostDoc

**Start with the evidence a reader would need to answer a specific question.** On the [seven paired tasks](../../../../../tests/reuse/README.md), two lexical searches often surfaced the same plausible distraction. Combining their ranked lists recovered both decisive passages for three pairs. Two hand-written searches per question recovered them for all seven. The latter used hindsight and extra calls. The next useful comparison is whether an assistant can identify both pieces of evidence from the question alone. It would be premature to write a custom search system.

## How far the survey goes

The [eight original searches](../search_manifest.jsonl) returned ten candidates each. We screened the [76 distinct OpenAlex records](screening.md) at title level. Ten matched earlier readings and 13 more received technical readings. Fifteen remain queued, 21 were deferred as specialized and 17 fell outside this pass. A record refers to an indexed item. A preprint and journal article can describe the same work.

The [first inventory](../technical_notes.md) also included sources found through other routes. Across both rounds we kept **33 distinct works** in 34 reading copies, counting OpenScholar once, plus one bibliographic exclusion. We inspected selected files from **48 public repositories** at specific revisions, including one dataset README and one set of review instructions. This covers all 19 GitHub repositories linked directly from the working proposal and its TeX inputs. [The additional 13 readings and 31 file reviews](reading_notes.md) describe methods, limitations and observed license terms. The [PDF manifest](corpus_manifest.jsonl) and [repository manifest](implementation_registry.jsonl) preserve provenance. We checked the additional files against the Git tree blob IDs. The prior FrontierEcon access limitation is separate from these counts.

For Korinek we followed the [author's research page](https://www.korinek.com/research) to the August 2025 update after the [NBER endpoint](https://www.nber.org/papers/w34202) returned HTTP 403. We have no NBER file digest or assurance of text identity. For SufficientFacts the publisher PDF returned HTTP 403. The [2022](https://aclanthology.org/volumes/2022.tacl-1/) and [2024](https://aclanthology.org/volumes/2024.tacl-1/) ACL volumes provided DOI matches for SufficientFacts and AmbiFC. The source PDFs resolved the wrapped repository links. ResearchAssistant flagged uncertain metadata, so we checked the five follow-up papers against their rendered titles and technical text. Only the retained editions and pinned repository files carry content hashes.

This remains a targeted survey. It has no systematic recall estimate, exhaustive citation closure, or common head-to-head comparison of current systems. Many recent sources are preprints. A working repository, a source license, a transferable method and a leading result on a common task each need different evidence. A public repository without an identified license still needs a terms check. Full external agents, learned retrievers and model-based evaluators were outside this offline run.

## How the parts fit

Treat rival tools as alternatives at the same step. Preserve the question, selected evidence, decision, explanation, proposed action and resulting paragraph so that a reader can locate the first failure. Use the tools' existing interfaces. Keep evaluation references separate from the assistant.

| Question to settle | First comparison | Alternatives and when to try them | Evidence for a change |
| --- | --- | --- | --- |
| Which sources are missing? | ResearchAssistant metadata and title screening | ASReview for prioritization, AutoResearchClaw for deduplication, GROBID for broken PDF extraction | A relevant paper or essential passage recovered with correct edition and location |
| Can the reader find the decisive facts? | SQLite FTS5, ResearchAssistant, Citation Guard lexical selection and alternating lists | PaperQA2 for passage summaries, SciRAG for links between papers, PyTerrier for larger retrieval comparisons | Both required passages within a matched budget, including cases with distracting overlap |
| Is the citation right and sufficient? | ARIS identifier check, SciFact rationale set, direct reader check | DrClaw for metadata, ALCE and Ragas for sentence coverage, MultiVerS or the learned Citation Guard verifier after local calibration | Separately detect wrong paper, right paper with wrong passage, and unsupported conclusion |
| Does the decision follow from the evidence? | SciPIvot order averaging, CheckList and DROP pair consistency | TRACES for defective premises, WhatWorkedBench for factorial effects, SciResearch-Eval for known simulation truth | The decision tracks the changed fact, the shared qualification survives and the next test would resolve the uncertainty |
| Was the argument repaired? | Current edit replay and a reader comparing old and new paragraphs | FLAWS for localization, ReFACT for corrections, ResearchRubrics for question-specific review | A reader can locate and explain the correction. The false rounding story and a heading-only change must fail |
| Should the assistant withhold judgment? | Supply the two decisive excerpts, then replace the changed one with a distraction | SufficientFacts for omissions, AVeriTeC for missing versus conflicting evidence, AmbiFC for disagreement | Report the known facts and ask for the missing observation. A claim of refutation needs contrary evidence |
| Would an automated review notice a missing claim? | Compare known errors with what the reviewer actually checks | PaperOrchestra for claim coverage, Academic Research Skills for bibliography checks, DSPy for optimization only after calibration | An empty list or a correct identifier cannot clear a false inference |
| Can two sources become one explanation? | Give the same assistant the correct passages directly | OpenScholar for iterative retrieval, STORM for perspective gaps, GPT Researcher or Open Deep Research for longer search | An independent reader can explain a contradiction, what evidence would decide it and which claim survives |
| Does an experiment support the recommendation? | Check that the reported run matches the delivered version | ScienceAgentBench, ResearchGym, PaperBench, ResearchClawBench and AutoResearch Arena when execution is needed | Valid task output, reproducible version and defensible conclusion assessed separately |
| Does the whole assignment require less PI intervention? | Direct assistant, checklist, then existing AIPostDoc on the same inputs | ResearchWorld for worker swaps, Agent Laboratory, EvoScientist and AI Scientist variants for actual workflow comparisons, DeepScientist for compaction, Inspect AI as a runner | Record corrections, silent errors, time and cost alongside reader assessment. Use PhysClosureBench, TruthInsightBench and FrontierEcon as design references |
| Can a second session resume the same discussion? | Reopen the existing unresolved edit | LangGraph, Microsoft Agent Framework, AutoGen and CrewAI each offer a different way to save state. Korinek illustrates the economic research workflow | The latest paragraph, missing observation and unresolved objection must survive together |

These are proposed comparisons except for the components explicitly marked as exercised in the [test bank](../../../../../tests/reuse/README.md). The first run used eight public repositories' functions or scripts plus ResearchAssistant and SQLite. It involved no learning, paid calls, external uploads, or held-out material.

## Next comparison

1. Give the same question list to an ordinary assistant and to the same assistant with a short checklist asking which two observations would resolve each question. Keep the passages, reference IDs and assisted queries out of view. Save the first two searches from each. Use the existing `--queries` option with equal call and passage budgets.
2. Hold retrieval fixed and compare each recommendation against the fully supplied version. Present both orders independently. Inspect the cited sentences, omitted qualification and recommended next check. A poor result even with full evidence points to interpretation. A loss only with retrieved evidence points to retrieval or query design.
3. Transfer to a fresh project with unresolved evidence and a second source. Include a case where withholding a conclusion is correct. Preserve the first answer and the first correction supplied by the PI. Inspect the actual paragraph after editing and reopening. Compare one substituted tool at a time under the same model and spending limit.
4. Consider custom development only for a recurring consequential error that survives the strongest applicable existing workflow. Keep the simpler approach if it suffices. A model-graded score needs calibration against human judgments before it can decide that question.

## How to extend coverage

Start with the remaining entries in the [screening table](screening.md), especially Denario, corrective retrieval, program-guided fact checking and citation tracking. Follow citations in both directions from SciPIvot, FrontierEcon and the new papers. Search ACL Anthology, arXiv, RePEc, economics replication archives and public software indexes beyond the capped OpenAlex results. Record each query, date, duplicate, exclusion and access failure. Reconcile conference, journal and arXiv versions. For each plausible alternative inspect the specific input, scorer, dependencies, license, failure behavior and human evaluation, then try a matched local example before claiming operational reuse. A future review can report coverage of a declared set as of a date. A global state-of-the-art ranking would require independent tasks, matched conditions and uncertainty estimates.

The [18 December follow-up on program-guided checking](../../../results/aipostdoc_reasoning_2026-12-18.md#what-to-reuse-from-programfc)
examines Pan et al.'s paper and the original ProgramFC implementation.
Its treatment of missing evidence matters when using subquestions in
a scientific comparison. The screening decisions and totals above
describe the original 14 December survey.
