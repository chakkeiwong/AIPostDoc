# Reuse decisions for the surveyed tools

The source IDs below match the two registries, which give the inspected file, Git revision, license observation, location and digest. The [environment locks](../../../../tests/reuse/program/locks/) give release versions for package probes. An upstream release and a reviewed source revision can differ. Linked evidence names the code or release exercised. [First registry](../../literature/ai_research_evaluation_2026_12_14/implementation_registry.jsonl) · [Second registry](../../literature/ai_research_evaluation_2026_12_14/extension/implementation_registry.jsonl)

| Source ID | What was examined or exercised | Decision for AIPostDoc |
| --- | --- | --- |
| pivots | Ran SciPIvot choice parsing on the existing pairs in both option orders. | Reuse order reversal for decisions with known alternatives. Require evidence and a separate reading of the explanation. |
| checklist | Ran CheckList aggregation and cross-checked the case-level results with DROP. | Keep the rule that both versions must pass. |
| contrast | Ran the DROP pair-consistency helper. The repository-level license was unresolved. | Keep the criterion. Use the independently implemented grouping or CheckList when redistributing the tests. |
| scifact | Ran the official rationale-set containment function against the exact passage IDs. | Use it for known complete evidence sets. Read the argument itself to check entailment. |
| refact | Inspected dataset documentation and correction task. No grading code was exercised. | Consider examples when creating a separate correction task with error locations and corrected text. |
| flaws | Ran span similarity with a supplied target and the seeded rounding error. | Use it to score whether a proposed location matches a known target. A reviewer still has to find and diagnose the error. |
| alce | Inspected citation preparation code and the paper's joint and individual support tests. | Borrow the distinction when grading the contribution of each source. A learned judge needs calibration against examples like these. |
| whatworked | Ran the interaction scorer on a four-cell synthetic truth table. | Keep exact effects as a test of experimental interpretation when all four cells are available. |
| paperqa | PaperQA 2026.8.12 sparse vectors and local store retrieved both required excerpts for two pairs. | Retain as a retrieval comparator. The full question-answering workflow remains untested. |
| opensci | Inspected OpenScholar's retrieval and revision design. | Revisit iterative search if the next project's answer changes when two papers disagree. The full synthesis workflow remains untested. |
| storm | Knowledge STORM 1.1.1 cleaned both paragraphs and renumbered citations. It retained the false explanation. | Use cleanup or renumbering after substantive review. The perspective and outline workflow remains untested. |
| research_eval | Inspected the reference-based interval scoring design. | Test on experiments with independent reference results, such as a simulation with known truth. |
| scientist | Inspected the experimental loop and source license. Executing generated experiments was outside this campaign. | Learn from the loop structure. Defer workflow use until an approved executable task and license review are available. |
| agentbench | Inspected ScienceAgentBench's result checks. Executing generated solutions was outside scope. | Borrow separation of executable completion and scientific interpretation after selecting an approved executable task. |
| paperbench | Inspected the replication task tree and weighted grading machinery. | Reuse the distinction between reproducing a result and explaining it. Full reproduction runs need their own resources and permissions. |
| researchclaw | Inspected ResearchClawBench scoring and error handling. | Preserve grading failure as a separate observation. End-to-end benchmark scoring remains untested. |
| inspectai | Inspect AI 0.3.297 aggregated supplied scores. It yielded 1.0 for the correct seed count and 0.5 for supplied paragraph labels. | Use as an optional runner once a rubric is calibrated. Define adequacy before aggregation. |
| economics | FrontierEcon paper inspected. The public repository endpoint returned HTTP 404. | Retain the paper's economics checks as fixture designs. Software access and licensing remain unresolved. |
| arena | Inspected trajectory normalization at the pinned revision. One branch references an unimported name. | Keep delivered-revision and trace checks in the bank. Defer this implementation pending a runnable upstream path and task anchors. |
| truth | Inspected result preparation and scorer inputs. The scorer requires a judge endpoint. | Borrow explicit reference evidence. Evaluate the judge separately if the service becomes available. |
| closure | Ran PhysClosureBench on the exported questions and a marked negative control. It accepted the former and rejected the latter. | Preserve the actual evidence shown to evaluators. The physics closure assessment remains untested. |
| researchgym | Inspected assembly of run metadata and reports. | Keep task completion and scientific adequacy distinct in execution notes. A full comparison requires an approved execution environment. |
| researchworld | Inspected the exporter that withholds answer keys from reader material. | Use the design for a future sealed task. The public bank remains visible to developers. |
| citations | Ran Citation Guard BM25 on local passages and in both routes. It reached three complete pairs under the matched two-call rule. | Keep as a lexical comparator. The learned attribution step remains untested. |
| multivers | Inspected separate rationale and label heads and the optional fallback that forces a rationale. | Retest with an abstention control before using a verifier that can always emit a supporting sentence. |
| scirag | Inspected multi-stage cross-paper linking and revision. | Candidate for a test on conflicting studies with source locations. The model workflow remains untested. |
| aris | Ran DOI and arXiv normalization. The correct and incorrect identifiers separated. | Reuse exact identifier matching against a trusted catalogue. Verify relevance to the argument separately. |
| autoclaw | Inspected multi-query retrieval and citation-count-based duplicate selection. | Check edition identity before relying on its merge policy. The multiple live metadata services were outside the local test. |
| deep | Ran the pinned DeepScientist compactor. Its structured field exposed the objection. The prose field lost it from the summary while both full records survived. | Keep active objections in explicit fields and retain access to original records. This is a property of the tested compactor. |
| drclaw | Ran the pinned parsing and consistency helpers. A correct key cleared both links. The title comparison distinguished supplied strings. | Use for key hygiene. Check actual identifier resolution as an independent step. |
| evo | EvoScientist 0.4.7 reopened the latest state via its pruning checkpointer in another process. | Consider if the project already uses EvoScientist. Its end-to-end agent and human interrupts were outside this check. |
| agentlab | Inspected phase-specific roles and review instructions. | Try role separation only when comparing workflows that have the same research assignment, model and time budget. |
| scientist2 | Inspected the experiment journal and custom license. Conducting generated experiments was outside scope. | Borrow trace requirements for the actual executed revision. Defer software use. |
| asreview | ASReview 3.1.2 ranked 76 titles with past title dispositions. Five seed sets yielded 5, 4, 9, 2 and 7 prior positives in the next ten. | Consider optional queue ordering for human screening. The run provides no screening stop rule. |
| grobid | GROBID client 0.2.2 resolved the local PDF path without contacting a server. | Retain as a parser candidate. TEI extraction, page order and citation anchoring require a GROBID server test. |
| openreview | Open Deep Research 0.0.16 gathered the objection from a tool message. The same human message yielded an empty list. | Test which message types reach any synthesis stage. The workflow that produces summaries and reports remains untested. |
| gptr | GPT Researcher 0.13.3 trimmed context from the older end. The seeded objection disappeared when it came first. | Treat the trimmer as an input-budget helper. Keep unresolved objections outside context trimming. |
| ragas | Ragas 0.4.4 aggregated supplied statement verdicts. Omitting the false sentence raised the score from 0.5 to 1.0. | Inspect statement coverage and independent labels before interpreting a faithfulness score. Its model-based assessment was outside this probe. |
| pyterrier | PyTerrier 1.1.2 with Terrier 5.11 tested BM25, including reverse document order. | Retain as a benchmark harness candidate when corpus-wide scoring matters. It supplied the same six complete cases here. |
| averitec | Inspected evidence matching and threshold handling. The pinned script and paper differ at the printed cutoff. | Use missing versus conflicting evidence to design tests. Resolve threshold semantics before applying the published scorer. |
| insufficient | Inspected the deleted-span generation technique in SufficientFacts. | Keep a missing-fact case matched to a complete case. Check what the remaining excerpts can still establish. |
| ambifc | Ran AmbiFC on two opposite single votes as a synthetic control. Entropy error was zero and distribution error was one. | Use when several readers provide defensible but differing judgments. This bank has a single reference per case. |
| orchestra | Ran PaperOrchestra's coverage helper on the correct sentence and planted error. Omitting the error or all claims yielded 100%. | Compare claim extraction against the actual paragraph before reporting coverage. |
| academic | Inspected Academic Research Skills citation-check instructions and usage terms. | Use the checklist as a reading reference subject to its terms. A live verifier was outside scope. |
| langgraph | LangGraph 1.3.3 and SQLite checkpointer 3.2.0 reopened both objection and delivered state. | Candidate when a checkpoint store is already needed. Check version attribution separately. |
| autogen | AutoGen AgentChat 0.7.5 saved and reloaded a scripted group conversation containing the state. | Candidate only if the workflow needs group conversation. This used the actual serializer with scripted input. |
| msagent | Microsoft Agent Framework Core 1.27.0 restored the typed checkpoint from files. | Candidate if a typed file-backed framework is already in use. State recovery establishes what was stored. |
| crew | CrewAI 1.15.52 loaded the newest SQLite flow record. | Candidate if using CrewAI flows. Confirm evaluation revision after opening the saved record. |
| dspy | DSPy 3.5.0 accepted both answers with a choice-only metric and rejected the planted explanation with an exact reference-text metric. | Defer optimization until a rubric can distinguish a wrong mechanism from a correct paraphrase. |

## Methods without a separate runnable registry entry

| Source or baseline | Decision |
| --- | --- |
| TRACES | Use premise errors as a negative control. The papers' technical reading notes give the scope of the method examined. |
| ResearchRubrics | Supply question-specific criteria and have two readers apply them before aggregating. Keep this as a scoring design reference. |
| AI Agents That Matter | Match model, calls and evidence, and report uncertainty and cost separately. The article supplies comparison design. Inspect AI is an independently tested runner. |
| Measuring AI Ability to Complete Long Software Tasks and BRIDGE | Keep human task duration and predicted completion time distinct from time until PI correction. Neither supplies the latter quantity for AIPostDoc. |
| AI Agents for Economic Research | Use its examples to select research assignments with real economic decisions. The paper does not supply an AIPostDoc baseline implementation. |
| OpenScholar journal version | A second reading copy for the OpenScholar work. The software disposition is under opensci. |
| ResearchAssistant | Pin revision d9f53a12ee4394b629f64d9886789d97742cbb49. Keep local excerpt search as a baseline and verify the two decided facts before drafting. |
| SQLite FTS5, TF-IDF and rank-bm25 | Keep SQLite and TF-IDF as transparent comparators. The four-passage BM25 variant was sensitive to order and corpus statistics. |
| MiniLM with ONNX Runtime | Keep as an optional CPU retrieval comparator when testing paraphrase search. It recovered the same complete pairs on this bank. |
| Qwen2.5 1.5B Instruct with llama.cpp | Use as a local negative control for premature recommendations. It could produce valid JSON and citations while mishandling the supplied facts. |

The [explicit rule checks](evidence/components/rules.json) used pandas 3.0.5 for interval membership and packaging 26.4 for the interpreter range. They support inexpensive verification when the operands are already known. A researcher or a separate extraction step still has to identify the right quantities.

Evidence for the probes and the screening run is in the [component records](evidence/components/) and [paired comparisons](comparison_final/). Technical reading locations and access records are listed in the [survey](../../literature/ai_research_evaluation_2026_12_14/extension/README.md).
