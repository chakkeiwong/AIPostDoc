# Methods, limitations and implementation choices

These notes link the local reading copies to the original publications and the specific implementation files inspected. Line numbers refer to the linked revisions. The paper and the current repository can differ. All code observations are from reading the source. No external evaluator was executed.

## Reading notes

### [SciPIvot: Benchmarking Principal-Investigator Judgment at Pivotal Moments of Scientific AutoResearch Agents](https://arxiv.org/abs/2610.21082v1)

Youran Sun et al. (2026). [Reading copy](papers/pivots.pdf)

§§3–4, Table 4, App. A, D, E. Selection uses response disagreement. Compare record versus plans alone and counterbalance both orders. The public mean scores choices, leaving even a correct choice with faulty reasoning (p. 15) undetected.

### [Beyond Accuracy: Behavioral Testing of NLP Models with CheckList](https://aclanthology.org/2020.acl-main.442.pdf)

Marco Tulio Ribeiro et al. (ACL 2020). [Reading copy](papers/checklist.pdf)

§2.2. Separate minimum functionality, invariant and directional expectations. Make particle-count confounding invariant when seed identity changes.

### [Evaluating Models' Local Decision Boundaries via Contrast Sets](https://aclanthology.org/2020.findings-emnlp.117.pdf)

Matt Gardner et al. (Findings of EMNLP 2020). [Reading copy](papers/contrast.pdf)

§§2.2–2.5, 4.3. Require consistency across the group, keep errors by member. This probes a local edit and says little about unrelated tasks.

### [WhatWorkedBench: Benchmarking Experimental Understanding in AI Agents](https://arxiv.org/abs/2609.27490v2)

Jingjie Ning et al. (2026). [Reading copy](papers/whatworked.pdf)

§§3, 5. Compare effects on edges of a factorial table, conditioned on observed entries. Borrow one-factor perturbations. A changed record is no causal intervention on the underlying experiment.

### [Fact or Fiction: Verifying Scientific Claims](https://aclanthology.org/2020.emnlp-main.609.pdf)

David Wadden et al. (EMNLP 2020). [Reading copy](papers/scifact.pdf)

§§3–6. A document hit, a complete evidence set and the correct stance are distinct. Score the missing clinic as unknown until a result appears.

### [Enabling Large Language Models to Generate Text with Citations](https://aclanthology.org/2023.emnlp-main.398.pdf)

Tianyu Gao et al. (EMNLP 2023). [Reading copy](papers/alce.pdf)

§§3.3, 6 and p. 15. Citation recall asks if statements are supported, precision asks which citations contribute. Partial support can hide an unsupported clause. Check population and causality separately.

### [ReFACT: A Benchmark for Scientific Confabulation Detection with Positional Error Annotations](https://aclanthology.org/2026.eacl-long.381.pdf)

Yindong Wang et al. (EACL 2026). [Reading copy](papers/refact.pdf)

§§3–5, App. A, C. Controlled transformations with span labels separate detection, localization and correction. A replacement can remove a valid qualification. Check it against the source.

### [FLAWS: A Benchmark for Error Identification and Localization in Scientific Papers](https://arxiv.org/abs/2511.21843v2)

Sarina Xi et al. (2026). [Reading copy](papers/flaws.pdf)

§§3–5. Controlled errors invalidate a claim. Location matches among many suggestions can inflate the apparent benefit for a busy PI. Ask for the offending phrase and inspect the first repair.

### [TRACES: A Benchmark for Epistemic Reliability in Scientific Reasoning by LLMs](https://arxiv.org/abs/2608.11415v1)

Valentin Rodionov and Shamil Assylbekov (2026). [Reading copy](papers/traces.pdf)

§2.2. A response can recognize a defective premise yet build on it. Check the last recommendation separately. This is an analogy to a single response, with no restart evidence.

### [FrontierEcon: Can AI Agents Meet the Standards of Economics' Top Five Journals?](https://arxiv.org/abs/2612.12909v1)

Yi Duan et al. (2026). [Reading copy](papers/economics.pdf)

§§3–4, 6, App. E.2 pp. 26–27. Study-level aggregation differs from pooling checkpoints. The examples distinguish generic robustness from testing the actual identification threat. Trace pre-trend warnings into the policy conclusion.

### [Language agents achieve superhuman synthesis of scientific knowledge](https://arxiv.org/abs/2409.13740v2)

Michael D. Skarlinski et al. (2024). [Reading copy](papers/paperqa.pdf)

§§3, 5. Contextual summaries after passage retrieval can surface contradictions. Compare the summary with the source condition before trusting the synthesis. The title carries the authors’ claim.

### [OpenScholar: Synthesizing Scientific Literature with Retrieval-Augmented LMs](https://arxiv.org/abs/2411.14199v1)

Akari Asai et al. (2024). [Reading copy](papers/opensci.pdf)

§§2, 5. Reranking and feedback can revise an answer with additional sources. Compare against an identical corpus with supplied passages. Expert preferences on other questions do not transfer automatically.

### [Assisting in Writing Wikipedia-like Articles From Scratch with Large Language Models](https://arxiv.org/abs/2402.14207v2)

Yijia Shao et al. (2024). [Reading copy](papers/storm.pdf)

§§3, 5–6, App. B. Perspective-driven interviews inform an outline. Use for omitted questions. An outline can preserve inconsistent accounts without explaining them.

### [The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292v3)

Chris Lu et al. (2024). [Reading copy](papers/scientist.pdf)

§§3, 8 and App. A. Template-based experiments, plots and manuscript generation assume a runnable task. The first six records require none.

### [ScienceAgentBench: Toward Rigorous Assessment of Language Agents for Data-Driven Scientific Discovery](https://arxiv.org/abs/2410.05080v3)

Ziru Chen et al. (ICLR 2025). [Reading copy](papers/agentbench.pdf)

§§2.3, 4.2. Task-specific output checks distinguish successful execution from a usable result. Inspect the revised paragraph separately from the edit trace.

### [PaperBench: Evaluating AI's Ability to Replicate AI Research](https://arxiv.org/abs/2504.01848v3)

Giulio Starace et al. (2025). [Reading copy](papers/paperbench.pdf)

§§2–4. Decompose the rubric, distinguish code-only assessment from a clean reproduction. Reserve execution for claims requiring it.

### [ResearchClawBench: A Benchmark for End-to-End Autonomous Scientific Research](https://arxiv.org/abs/2606.07591v5)

Wanghan Xu et al. (2026). [Reading copy](papers/researchclaw.pdf)

§3.4. Weighted criteria assess rediscovery. Such aggregation can obscure a consequential failure in a single recommendation. Preserve individual outcomes.

### [SciResearch-Eval: Evaluating Scientific Judgment in Autonomous Experimental Agents](https://arxiv.org/abs/2611.21541v1)

Brian T. Weston et al. (2026). [Reading copy](papers/research_eval.pdf)

§2.3. Interval score adds miss penalties to width. Parameters use a log scale and predictions use noise units. Hidden truth enables this test, which the filter record lacks.

### [ResearchRubrics: A Benchmark of Prompts and Rubrics for Evaluating Deep Research Agents](https://proceedings.iclr.cc/paper_files/paper/2026/file/92808d4b229345ae40fce84b4bf038d0-Paper-Conference.pdf)

Manasi Sharma et al. (ICLR 2026). [Reading copy](papers/rubrics.pdf)

§§3.3–3.4. Weighted positive and negative criteria make failures explicit. Locally require a defensible explanation and action independently. This stricter decision rule is our adaptation.

### [AI Agents That Matter](https://arxiv.org/abs/2407.01502v1)

Sayash Kapoor et al. (2024). [Reading copy](papers/inspect.pdf)

§§2, 5. Match cost and task conditions. Define generalization before holding out cases. Public examples used to design a repair remain development material.

### [Measuring AI Ability to Complete Long Software Tasks](https://arxiv.org/abs/2503.14499v4)

Thomas Kwa et al. (2026). [Reading copy](papers/horizon.pdf)

§2 and Fig. 2, v4. Fit success against human duration. The inverse at a given success level cannot measure time to first required PI correction.

### [BRIDGE: Predicting Human Task Completion Time From Model Performance](https://arxiv.org/abs/2602.07267v2)

Fengyuan Liu et al. (2026). [Reading copy](papers/previous_time.pdf)

Bibliographic exclusion only. The title page identifies a different work behind v0's Kwa URL. Excluded from scientific conclusions.

## Implementation review

Each link points at the file inspected. License descriptions refer to the captured license file. Verify additional terms before redistributing data, model weights or third-party material.

| Public file | Lines | License | Reuse decision |
|---|---|---|---|
| [AutoResearch-Factory/SciPIvot](https://github.com/AutoResearch-Factory/SciPIvot/blob/7756ba0ed2212f2a459b4664456695c527178c94/scripts/score.py) | 62–112 | CC BY 4.0 | Compare choices across both orders. Check coverage before using the mean. The scorer warns about a single order. Paper Appendix A also resamples projects, while the script offers a case bootstrap. |
| [marcotcr/checklist](https://github.com/marcotcr/checklist/blob/4e6e5e33a26f30c20ed602b2050f6c73e123cc23/checklist/expect.py) | 102–179 | MIT | Pairwise expectations and aggregation across a test case. Use the pattern in pytest. |
| [allenai/contrast-sets](https://github.com/allenai/contrast-sets/blob/e2b87316ba7b30093bc9ffbc340e6550cab79f67/DROP/consistency.py) | 47–96 | No root license located | All variants plus the original have to pass. Reimplement the criterion without copying code. |
| [allenai/scifact](https://github.com/allenai/scifact/blob/68b98a56d93e0f9da0d2aab4e6c3294699a0f72e/verisci/evaluate/lib/metrics.py) | 36–63 | Apache 2.0 code, CC BY 4.0 claims, ODC-By 1.0 abstracts | Test set containment for a complete rationale separately from label correctness. |
| [ddz5431/ReFACT](https://github.com/ddz5431/ReFACT/blob/37d662c68b620a31d679dbf8489f3130794ba33c/README.md) | README | CC BY 4.0 data | Data documentation and correction task only. No grading implementation reviewed. |
| [xasayi/FLAWS](https://github.com/xasayi/FLAWS/blob/80309b1948c45a43ab6b9c128247eecdf4c4db0e/src/utils/evaluation_helpers.py) | 42–65, 115–198 | MIT | Span similarity and top-k matching. Inspect the actual sentence for scientific correctness. |
| [princeton-nlp/ALCE](https://github.com/princeton-nlp/ALCE/blob/246c476a4edfc564266b7346b6e29ef4861ae937/eval.py) | 301–429 | MIT | Compare support from joint citations and individual contributions. Validate a small sample by hand. |
| [EthanNing/WhatWorkedBench](https://github.com/EthanNing/WhatWorkedBench/blob/ddb68ea0f59965d2270b0334ed1fb1b4de56dd8c/benchmark/evaluator/episode.py) | 46–80 | Apache 2.0 | Known observations overwrite predictions before differences are calculated on one-bit edges. |
| [Future-House/paper-qa](https://github.com/Future-House/paper-qa/blob/c692d0dfeac4a0296599f7fe21a253a58b7ac12a/src/paperqa/docs.py) | 492–588 | Apache 2.0 | Document context selection and evidence gathering. Compare retrieved excerpts before summaries. |
| [AkariAsai/OpenScholar](https://github.com/AkariAsai/OpenScholar/blob/0e9b8fb912273d3dae39e593da86e4f6d3bf8de1/src/open_scholar.py) | 641–698 | Apache 2.0 | Inspect the iterative retrieval and revision path when a conflicting source goes missing. |
| [stanford-oval/storm](https://github.com/stanford-oval/storm/blob/fb951af7744dab086e34962e9bc6fe878e145f83/knowledge_storm/storm_wiki/modules/outline_generation.py) | 84–126 | MIT | Compare the draft and refined outline against an omitted question. |
| [Btwestyo/sciresearch-eval](https://github.com/Btwestyo/sciresearch-eval/blob/7c6ab00c7dfac2835f0abd936eac6750f8b2e8df/src/sciresearch_eval/grader.py) | 24–53 | CC BY 4.0 | Score intervals only when an independent reference is available. |
| [SakanaAI/AI-Scientist](https://github.com/SakanaAI/AI-Scientist/blob/22eb79b747d6df6cef821d495b5e99996c9771ee/ai_scientist/perform_experiments.py) | 30–49, 116–166 | Custom AI Scientist Source Code License v1.0 | Experiment execution loop assumes a runnable baseline. Defer execution and check license before adaptation. |
| [osu-nlp-group/ScienceAgentBench](https://github.com/osu-nlp-group/ScienceAgentBench/blob/cc87b58cddf3954673c8ed29ac0d5a4a081b5d00/evaluation/harness/grading.py) | 168–209 | MIT | Test resolution based on outcomes. Inspect scientific output separately. |
| [openai/frontier-evals](https://github.com/openai/frontier-evals/blob/b78dab1da774a6456b1ed9c48c9ff194ee3ff36d/project/paperbench/paperbench/rubric/tasks.py) | 48–100, 358–407 | MIT repository license | Task tree and category weights. Distinguish reproduction and code inspection. |
| [InternScience/ResearchClawBench](https://github.com/InternScience/ResearchClawBench/blob/32e1dfdf7188928dd691d04c2203b1d29b759915/evaluation/score.py) | 248–281 | MIT | Item scores receive weights, grading failures can receive zero. Separate grader failure from scientific error locally. |
| [UKGovernmentBEIS/inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai/blob/b0a495330a9284fb6a43ef1924a3351f98c99f13/src/inspect_ai/scorer/_metrics/accuracy.py) | 14–39 | MIT | Average converted sample scores. Requires an independent grading rule. Optional runner only. |

[FrontierEcon](https://frontierecon.github.io/) marks the repository as requiring access. The public API returned 404. No access request was sent. We use the design described in the paper.
