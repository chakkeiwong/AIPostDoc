# Additional readings and code inspections

14 December 2026. These papers come from the earlier search results. The methods and limitations below inform the choice of tests. Published outcomes refer to the original studies. The numerical settings in the cited studies have no special status here.

## Papers

### [AutoResearch Arena: An Evidence-Linked Benchmark for Auto-research Agents](https://arxiv.org/abs/2612.10395v1)

Jianbiao He et al. · §§3.3, 5.2–5.3, 7 and Appendix A.2–4 · [Reading copy](papers/arena.pdf)

The peak logged score and the final delivered program can describe different versions. Appendix A.4 traces an estimator change without a matching retest. Check which revision ran before interpreting its score. Recording frequency also changes progress curves. We adapt the revision mismatch as a small hypothetical pair.

### [From Research Goals to Scientific Closure: Evaluating Agents Through Evidence-Supported Physics Research](https://arxiv.org/abs/2610.21767v1)

Yijia Mao et al. · §§3.2–3.3, 5.2 and Appendix H · [Reading copy](papers/closure.pdf)

The authors separately score 20 local criteria and whether the investigation resolves its question. Of 229 attempts scoring at least 8/10, 83 fell short of their highest closure level. This is a result for their tasks. Ask what risk threatens the conclusion and accept any check that could actually distinguish the explanations.

### [TruthInsightBench: An Evidence-Grounded Benchmark for Automated Evaluation of Open-Ended Scientific Discovery Agents](https://arxiv.org/abs/2609.05079v2)

TruthInsight-AI · §§3.1–3.6, 4.3 and Appendix B.1–6 · [Reading copy](papers/truth.pdf)

Verify recoverability from the visible data before admitting a question. The rubric distinguishes auditability, robustness, control tests, generalization, novelty and falsifiability. A high combined score could still mask a conclusion that ignores a null result. Retain the individual decision and the evidence that would overturn it.

### [ResearchGym: Evaluating Language Model Agents on Real-World AI Research](https://arxiv.org/abs/2602.15112v2)

Aniketh Garikaparthi et al. · §§2.3–2.4, 4–5 and Appendix F.1 · [Reading copy](papers/researchgym.pdf)

A valid result for a subtask contributes to completion. The native metric measures its quality separately. Giving a hint can fix the algorithm choice while leaving a partial run. Compare a named objection with unprompted diagnosis on the same input. A reference score ratio is ill-defined for a zero baseline.

### [ResearchWorld: Evaluating and Improving AI Research Agents](https://arxiv.org/abs/2612.09905v3)

Jieke Wu et al. · §§3.3–3.4, 4.2–4.4 and Appendices F, G, I · [Reading copy](papers/researchworld.pdf)

Hold project state fixed and swap a worker. Compare the immediate handoff and eventual manuscript in both presentation orders. The manuscript audit separately checks numbers across files. The reviewed PDF or a polished handoff alone cannot show whether a particular change preserved the evidence.

### [Evaluating and Guarding Citation Faithfulness in Agentic Scientific Synthesis](https://arxiv.org/abs/2607.20527v1)

Taewan Goo et al. · §§4.1–4.4, 5.3, 7 and supplements S3, S6 · [Reading copy](papers/citations.pdf)

The lexical ranker proposes a substitute passage. An attribution model separately verifies it. A threshold aimed at catching 90% of easy distractors caught 37% on harder human-labeled negatives in the authors’ shift check. Calibration needs exchangeability. The public core truncates reference text in _encode while §7 discusses sliding windows. We use only the ranking function on short passages.

### [SciRAG: Adaptive, Citation-Aware, and Outline-Guided Retrieval and Synthesis for Scientific Literature](https://aclanthology.org/2026.eacl-long.303.pdf)

Hang Ding et al. · §§3–5, Table 4 and Appendices B, D, F · [Reading copy](papers/scirag.pdf)

Graph expansion supplies candidates and model judgments link their contributions to the question. In the human comparison, additional context could lower relevance even when readers valued organization. Compare a missing bridge citation with a fully supplied passage before paying for graph expansion.

### [MultiVerS: Improving scientific claim verification with weak supervision and full-document context](https://aclanthology.org/2022.findings-naacl.6.pdf)

David Wadden et al. · Equation 1, §§4, 6–7 and Appendices B, C · [Reading copy](papers/multivers.pdf)

A shared encoder predicts document stance and sentence rationales. The rationale loss can be disabled where annotations are missing. Context resolves some otherwise opaque excerpts. Cross-dataset rationale transfer remains uncertain. A forced rationale can supply a sentence even for a weak prediction. Use independent evidence labels.

## What changes when evidence is missing?

### [AI Agents for Economic Research](https://www.genaiforecon.org/JEL-2025-Aug-AIAgents.pdf)

Anton Korinek · August 2025 author update · §4.3, pp. 36–39 and Appendix A2, code lines 249–260 and 318–336 · [Reading copy](papers/korinek.pdf)

The lead researcher assigns searches, then a synthesis model receives the plan and intermediate analyses. The listing can add a generated summary alongside hits and return an empty list on a search exception. Ask whether an absent observation is a failed search or a gap in the source. The demonstration uses hosted services and supplies no matched estimate of intervention time. The author update was linked from the author’s research page. We did not establish identity with the NBER file.

### [Synthesizing scientific literature with retrieval-augmented language models](https://doi.org/10.1038/s41586-025-10072-4)

Akari Asai et al. · Nature, 2026 · Methods, OpenScholar retrieval and generation, citation evaluation, Extended Data Fig. 1 and Table 2 · [Reading copy](papers/published.pdf)

The published version of the OpenScholar preprint in the original inventory uses a scientific index, external retrieval and reranking. Feedback on the first draft can request another search. The generator checks citations after revision. Removing reranking lowers citation F1 on Scholar-CS in the reported ablation. The metric tests support for statements and the contribution of each citation. Inspect whether the corrected conclusion survives as a separate outcome. In the inspected code, extra retrieval depends on configuration. This paper is a second edition of one work.

### [AVeriTeC: A Dataset for Real-world Claim Verification with Evidence from the Web](https://proceedings.neurips.cc/paper_files/paper/2023/file/cd86a30526cd1aff61d6f89f107634e4-Paper-Datasets_and_Benchmarks.pdf)

Michael Schlichtkrull, Zhijiang Guo and Andreas Vlachos · NeurIPS 2023 · §§3, 6–7, Table 3 and Appendix J.3.4, J.4.6 · [Reading copy](papers/averitec.pdf)

The annotators separate insufficient evidence from refutation and conflicting evidence. Table 3 replaces retrieved evidence with reference question–answer pairs to isolate the remaining reasoning task. The score matches generated pairs to references before crediting the verdict. Alternative valid evidence can lose credit. In our small fixed records we can compare the exact supplied passages. For open search a reader needs to check alternative justifications.

### [Fact Checking with Insufficient Evidence](https://doi.org/10.1162/tacl_a_00486)

Pepa Atanasova et al. · TACL 2022 · §§4.1–4.3, 5, 6.1–6.4, Tables 2–4 and 6 · [Reading copy](papers/insufficient.pdf)

The authors omit sentences or constituents and ask annotators whether enough information survives. Repetition or irrelevance can leave a claim decidable. Their diagnostic conditions on successes before deletion. Our paired cases instead supply two possible originals with opposite answers and identical remaining evidence. Replacing the differing passage with a distractor fixes the number of excerpts. Neither design estimates how often deployed assistants encounter omissions.

### [AmbiFC: Fact-Checking Ambiguous Claims with Evidence](https://doi.org/10.1162/tacl_a_00629)

Max Glockner et al. · TACL 2024 · §§4–7, Tables 4 and 7–9 · [Reading copy](papers/ambifc.pdf)

The authors retain label distributions and compare a sentence-selection pipeline with prediction from the full passage. A pipeline that defaults to neutral when no evidence is selected can conflate a retrieval miss with a genuinely unresolved claim. Compare the full record with the passages shown before diagnosing a failure. Inspect disagreement over meaning before treating an answer key as decisive.

## Code paths

Each row covers one file from the linked revision. The last three entries in the first table cover AVeriTeC, SufficientFacts and AmbiFC. The [earlier review](../technical_notes.md) covers OpenScholar. Korinek includes a listing in the paper. The first eight follow the papers above. The next group covers systems considered in the earlier proposal or cited by AutoResearch Arena. The remaining tools cover literature screening, parsing, search and evaluation. License descriptions are observations about root files only. Follow individual terms before reuse. Execution of selected parts is reported [separately](../../../../../tests/reuse/README.md).

| Repository and lines | Root license | Why inspect it |
| --- | --- | --- |
| [agentos-openlab/researchclaweval-arena](https://github.com/agentos-openlab/researchclaweval-arena/blob/e25bb6e1c5b320e6bea94620bcd8dc9cbfae8bd1/judge/trajectory_metrics.py#L119) 119–148, 262–318 | MIT | Normalized trajectory needs task anchors. At this revision line 24 references os without an import. Verify or repair before running. |
| [TruthInsight-stack/TruthInsightBench](https://github.com/TruthInsight-stack/TruthInsightBench/blob/b58f0f19f7054ba56443ee901acc77f6818db289/evaluation/evaluate.py#L78) 78–138 | Apache 2.0 | Preparation merges submissions. The dry run checks readiness. Scoring requires a judge endpoint. |
| [uncertainty2019/PhysClosureBench](https://github.com/uncertainty2019/PhysClosureBench/blob/874f2fc305e4a49850e89b429a72b95c76fdfe92/physicsbench/artifacts.py#L53) 53–125 | MIT | Input audit and output archive can preserve what a reviewer saw. The closure judgment is a separate task. |
| [Anikethh/ResearchGym](https://github.com/Anikethh/ResearchGym/blob/0adc08e93754b606d8a76055ed2f1c9574504312/run_inspector.py#L98) 98–130 | No root license located | Inspection reads run metadata and existing reports. Use completion separately from judging research quality. |
| [a-green-hand-jack/ResearchWorld](https://github.com/a-green-hand-jack/ResearchWorld/blob/0b11917eef7cb9eaf23df8bdda0e992e1e47845a/eval/src/evaluators/_reviews/blindset.py#L27) 27–56, 142–167 | No root license located | The exporter separates answer keys from the blind PDF set and assigns positions. Use with fresh manuscripts. |
| [GooTec/citation-guard](https://github.com/GooTec/citation-guard/blob/b9079858c8ebe3fc56b85eef6d1e2839bed97e07/citation_guard/core.py#L43) 43–64, 94–122 | MIT | The BM25 helper returns one index from the current pool. Test that part offline. Attribution needs a separately loaded model. |
| [dwadden/multivers](https://github.com/dwadden/multivers/blob/a6ce033f0e17ae38c1f102eae1ee4ca213fbbe2e/multivers/model.py#L179) 179–221, 375–383 | MIT | Separate label and rationale heads. Optional forcing can select the highest-scoring sentence when no rationale passed. |
| [yale-nlp/SciRAG](https://github.com/yale-nlp/SciRAG/blob/56b0a0894b6a5d117e72d0dc8cd08b39c1267b7e/longans/pipe.py#L128) 128–158, 392–430 | No root license located | Several model calls infer relationships and then revise answers and citations. A second-stage comparator for dispersed sources. |
| [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/676f77f0b4bb0d6e76a9188517f550d60fe4b1e6/skills/citation-crosscheck/scripts/cx_verify.py#L118) 118–156, 1474–1548 | MIT | Normalizes bibliographic fields and checks coverage when merging independent records. Useful for the wrong-paper case. |
| [aiming-lab/AutoResearchClaw](https://github.com/aiming-lab/AutoResearchClaw/blob/be4ba4755bf1b52220f25e13b2293b5956590070/researchclaw/literature/search.py#L246) 246–307, 345–363 | MIT | Multi-query retrieval merges duplicates, preferring higher citation counts. Check version identity before accepting the survivor. |
| [ResearAI/DeepScientist](https://github.com/ResearAI/DeepScientist/blob/b36624417f0c6b8238ec02db37b94d6db2faa5b0/src/deepscientist/evidence_packets.py#L236) 236–269, 341–378 | Apache 2.0 | Compaction extracts blockers and stores a summary. Test if a crucial limitation survives shortening. |
| [OpenLAIR/dr-claw](https://github.com/OpenLAIR/dr-claw/blob/f15a3cf1b73469f3008aecb5865a98c362576e7c/skills/inno-reference-audit/scripts/verify-citations.py#L143) 143–186, 229–300 | GPL / AGPL v3 | Checks citation keys and external metadata. A valid key can still point at an irrelevant paper. |
| [EvoScientist/EvoScientist](https://github.com/EvoScientist/EvoScientist/blob/963250a4b7fb097a29419f5e1634eafdf5100bad/EvoScientist/EvoScientist.py#L257) 257–311, 1306–1379 | Apache 2.0 | Binds tools and configures human interrupts. Relevant if restart loses a permission. No role for it in factual scoring. |
| [SamuelSchmidgall/AgentLaboratory](https://github.com/SamuelSchmidgall/AgentLaboratory/blob/d9017d90e329112d2a80b7712f37ee9094d2cd27/agents.py#L184) 184–204, 673–714 | MIT | Review and phase-specific roles can separate planning, interpretation and writing. Compare their first answer under the same evidence budget. |
| [SakanaAI/AI-Scientist-v2](https://github.com/SakanaAI/AI-Scientist-v2/blob/e248f3b4cc49bf583d675087da232282754b1bdc/ai_scientist/treesearch/journal.py#L170) 170–192, 530–546, 565–599 | Custom AI Scientist v1.0 | The experiment journal exposes results, failures and a best node. Compare what ran with the delivered revision. |
| [asreview/asreview](https://github.com/asreview/asreview/blob/6d78e13ff50b6de1aa1f4fe72f515d0cfbfff7b0/asreview/learner.py#L149) 149–202 | Apache 2.0 | A trained classifier or query policy ranks records. Use to prioritize a larger review with human relevance decisions. A stopping rule would need separate validation. |
| [kermitt2/grobid](https://github.com/kermitt2/grobid/blob/1072a7b089c7b55dc8dddc5fcf2cc0f373277edc/grobid-core/src/main/java/org/grobid/core/engines/FullTextParser.java#L85) 85–145, 3590–3615 | Apache 2.0 | Full-text extraction and TEI reference output. Compare citation anchors on a PDF with known reading-order errors. |
| [langchain-ai/open_deep_research](https://github.com/langchain-ai/open_deep_research/blob/1b7d2e80db9faa586165c60e09096dbbfd483a64/src/open_deep_research/deep_researcher.py#L60) 60–118, 492–553, 607–621 | MIT | Clarification, iterative tools, compression and final writing are distinct. Check whether a disconfirming note survives compression. |
| [assafelovic/gpt-researcher](https://github.com/assafelovic/gpt-researcher/blob/38bfe6814ef48dd9b8787b5f851a3c18236848ef/gpt_researcher/skills/deep_research.py#L77) 77–156, 630–649 | Apache 2.0 | Parses search questions and trims citation-bearing context. Check for loss of the qualifier when the context budget binds. |
| [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas/blob/8c63f10d500c44efbf24fdb9e2920de2104c321c/src/ragas/metrics/_faithfulness.py#L152) 152–210 | Apache 2.0 | Decomposes answers into statements and aggregates supported verdicts. Empty statements can yield NaN. Test judge agreement on false explanations before scoring. |
| [terrier-org/pyterrier](https://github.com/terrier-org/pyterrier/blob/425c660e3dfa4d48ab192a2fb0f18b682cd45da5/pyterrier/_evaluation/_experiment.py#L168) 168–202, 379–419 | MPL 2.0 | Runs retrieval systems against the same queries and relevance judgments. Appropriate for a larger bank. Preserve complete evidence sets in addition to ranking metrics. |
| [MichSchli/AVeriTeC](https://github.com/MichSchli/AVeriTeC/blob/7c62d1ec8df3fb560d6efe2b85fa191135636f81/eval.py#L61) 61–85, 135–145 | No root license located | The matching score divides assignment utility by the number of reference pairs. The script uses a strict greater-than cutoff where §6 prints an inclusive one. A borderline score can therefore differ. Do not import the cutoff for these fixed IDs. |
| [copenlu/sufficient_facts](https://github.com/copenlu/sufficient_facts/blob/1fbc36364f5639d294299784958599fda0978472/modeling/constituent_removal.py#L97) 97–125, 341–355 | No root license located | The helper keeps the original sentence and the removed span. Numeric edits use grammatical tests. Review sufficiency after any deletion. Our controls replace one complete excerpt. |
| [CambridgeNLIP/verification-real-world-info-needs](https://github.com/CambridgeNLIP/verification-real-world-info-needs/blob/0b7250210bbbb3d9abd7e6075872943c48894450/ambifc/modeling/evaluate/soft_metrics.py#L8) 8–20, 53–81 | No root license located | The scorer turns annotations into label frequencies and compares entropy and distribution distance. This requires real annotator votes. A single local reference cannot measure disagreement. |

## Which other dependencies does the proposal name?

A cross-check of the GitHub links in v1 and its included TeX files exposed seven additional repositories. This closes the list of 19 explicitly linked repositories at the level of one relevant file per project. The instructions for Academic Research Skills are a written procedure. The other six are code paths. None of these seven ran in the comparison.

| Repository and lines | Observed terms | Smallest useful check |
| --- | --- | --- |
| [Ar9av/PaperOrchestra](https://github.com/Ar9av/PaperOrchestra/blob/b11d91f6354f67a73459c1c85cc5529b2b9f8d6c/skills/claim-evidence-audit/scripts/coverage_gate.py#L24) 24–30, 47–57 | MIT | The coverage calculation reads existing labels. It returns 100% for an empty claim list. Try the planted rounding sentence and check that it was extracted and challenged before reading the percentage. |
| [imbad0202/academic-research-skills](https://github.com/imbad0202/academic-research-skills/blob/90e4ea0a29e39c360eccf2f5e2119812fa8dae56/academic-pipeline/agents/integrity_verification_agent.md#L100) 100–116 | CC BY-NC 4.0 | The written review instructions distinguish DOI mismatch from an unavailable bibliographic service. Use the wrong-link pair to review the procedure. No implementation or live lookup was tested. |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph/blob/5bb7f06ed48dbf032e1d072de27cbcf4f2c6d5a1/libs/checkpoint/langgraph/checkpoint/base/__init__.py#L101) 101–132 | MIT | The checkpoint records channel values, versions and versions seen by each node. A replay should test whether an objection survives after the edited file changes. |
| [microsoft/autogen](https://github.com/microsoft/autogen/blob/8390985108cb1e3881f5f7297765758d8ad2540c/python/packages/autogen-agentchat/src/autogen_agentchat/teams/_group_chat/_base_group_chat.py#L748) 748–821 | MIT for code | The group saves participants and manager state and refuses to load while running. If multiple roles are needed, reopen a discussion and check that the objection reaches the writer. |
| [microsoft/agent-framework](https://github.com/microsoft/agent-framework/blob/0edbd7b3370bf1c23e1b7e3852dd69dc0764fa3e/python/packages/core/agent_framework/_workflows/_checkpoint.py#L35) 35–56, 232–249 | MIT | Checkpoints identify the workflow definition and graph signature. The in-memory store copies state. Try a file-backed restore for a new process before claiming restart recovery. |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI/blob/51379b1754376a43238dc6c8d7c4a823594d3dcb/lib/crewai/src/crewai/flow/persistence/sqlite.py#L195) 195–243 | MIT | SQLite loads the most recent row by flow ID. Check that the loaded revision is the one that produced the reported validation result. |
| [stanfordnlp/dspy](https://github.com/stanfordnlp/dspy/blob/94117776db07e17c503d94311f396626e08aec73/dspy/teleprompt/bootstrap.py#L192) 192–218 | MIT | The bootstrap step checks the teacher prediction against a metric or accepts success when none is supplied. An answer-only metric could retain the false rounding story. Test that rejection before optimizing a prompt. |
