# Results of the reuse program

The [master program](../../../plans/aipostdoc_reuse_master_2026-12-15.md) and [executable steps](../../../../tests/reuse/program/README.md) preserve the original 22-hour cap. The work completed within that window. All comparison runs used local CPU. The public test bank was visible during tool selection and prompt design.

Read [the critical review](critical_review.md), [the manual response review](reader_review.md) and [the disposition for every surveyed tool](tool_decisions.md). They explain what each observation means for reuse. This was a development screen on seven paired questions. It does not rank current systems or close the literature survey.

## Main findings

- The local Qwen baseline made 146 calls at 160 tokens and 146 at 320 tokens. Neither prompt condition passed any pair on both option orders, choice correctness and required evidence. In the 28 forced-choice calls per style, truncations were 1 plain and 4 checklist at 160 tokens, then 0 plain and 2 checklist at 320 tokens.
- The original open-advice prompt was ambiguous. At 160 tokens, 5 of 38 plain replies and 13 of 38 checklist replies were cut short. At 320 tokens the counts were 0 and 8. Both original checklist runs exceeded the plan's 20% limit for this task and count as incomplete. We used a separate clarified comparison for sufficiency.
- In the clarified open questions, both styles got 22 of 38 evidence-sufficiency labels right. One checklist response was cut off at the output limit. A correct sufficiency label could accompany a wrong conclusion.
- All 56 routed answers finished. The model repeated the same search string twice for six of seven questions with the plain prompt and three with the checklist. With two calls, ResearchAssistant alone, Citation Guard alone and both crossed routes [found both required passages](comparison_final/route_controls.json) for the same three pairs covering citation identity, false claims and trend intervals.
- Every routed answer named at least one displayed passage. Only 4 to 5 of 14 answers per condition cited both required passages. All eight replies on the interval pair cited the rule and values and reversed whether the interval excluded zero. All eight clinic replies claimed full coverage without seeing the register passage. In `scope_a`, the register contains five clinics and only four outcomes are reported. In `scope_b`, the register contains four clinics and all four have outcomes. The routed prompts omitted both register passages, so neither version supplied the denominator needed to make a register-wide coverage claim.
- The [editing tests passed with a planted false explanation](evidence/components/edit-error.txt). They checked that the edit was applied. A reviewer still had to reject the inference that a sign change proved rounding noise.
- All five checkpoint stores restored the latest paragraph and objection across separate processes. The [test deliberately left validation at revision 1](../../../../tests/reuse/program/restart.py) when delivering revision 2. The revision check caught this mismatch in all five cases.
- Across five ASReview seeds, the next ten titles contained 2 to 9 prior positive title dispositions. This is a descriptive comparison with earlier triage, not a relevance-recall estimate. PyTerrier, MiniLM, TF-IDF, ResearchAssistant and Citation Guard each found the same three complete pairs. PaperQA's sparse stage found two.

## Reproducibility review

The original 17 isolated package environments were independently rebuilt under new paths from captured locks. Each installed package set matched its lock, and each dependency check passed. The regenerated lock directory compared byte for byte with the original. The campaign restaged all 49 registry rows. The 48 pinned source records passed their SHA-256 checks. FrontierEcon remained an access-limited row. The model, tokenizer, Terrier JAR and tokenizer-cache assets matched their recorded digests.

The six generated input files matched the original fixtures byte for byte. A fresh run of the baseline comparison matched tests/reuse/baseline.json. A fresh CPU inference reproduced all 14 saved query formulations exactly. The saved model and route predictions were rescored, and the review worksheet values were checked against their source responses. The arithmetic and interpreter checks, four retrieval implementations, title screening, two local source checks, seven component probes and all five state write/reopen tests passed.

All 28 fixture tests passed in both the [first smoke replay](evidence/smoke_fixtures.txt) and the [cached replay](evidence/smoke_offline_fixtures.txt). A [standalone rerun](evidence/final_fixture_tests.txt) without `AIPOSTDOC_REUSE_PYTHON` passed 24 and skipped the four optional integration tests. The [seven editing tests](evidence/final_edit_tests.txt), [result verifier](evidence/final_verify_results.txt) and [mission-control validator](evidence/mission_control_validation.json) passed.

The [setup, smoke and score manifests](evidence/) preserve commands, CPU setting, time and output paths. Check the [source records](evidence/source_checks.json), [clean environment locks](evidence/clean_locks/) and [raw model responses](evidence/recordings/) without rerunning inference by running this command from the repository root.

    CUDA_VISIBLE_DEVICES=-1 python3 -B tests/reuse/program/verify_results.py

The first pilot and failed route-cap attempt are preserved under runs/reuse_2026_12_15 as debugging history. The evidence archive keeps the corrected outputs and labels separate from those earlier attempts.

The [real-project benchmark program](../../plans/aipostdoc_real_project_benchmark_2026-12-16.md) uses pinned code and documentation from four research repositories. Its task keys remain visible development material.

## Scope and remaining limits

The comparison uses public fixtures that informed the tool selection and prompt design. Seven pairs can expose a failure but cannot estimate comparative performance or transfer to another research project. The model size, quantization, fixed decoding and retrieval rules are convenience choices. Package reinstallation and smoke checks were performed on Linux x86_64 with Python 3.11 and 3.13.

Only selected functions or local stages were exercised for many tools. GROBID resolved a local PDF without running a GROBID server. Open Deep Research's message helper, DeepScientist's compactor, Ragas' supplied-verdict aggregation and Inspect AI's score aggregation were component checks, not complete agent workflows. No hosted service, citation API, model judge, generated experiment or paper reproduction was tested. Remaining survey citations were not exhaustively closed. Read the [per-tool record](tool_decisions.md) for individual limits.
