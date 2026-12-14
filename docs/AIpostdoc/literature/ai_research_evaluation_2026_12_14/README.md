# Evidence for the AI Junior PI proposal revision

The [subsequent survey and integration exercise](extension/README.md) adds 13 technical readings, a disposition for every original search record and 31 file inspections. See the [paired comparison](../../../../tests/reuse/README.md) for execution results. The guide now has 10 pages and the full revision has 153. The original inventory below records the earlier proposal revision.

14 December 2026. The proposal asks whether a researcher can trust a longer interval of autonomous work. The immediate question is which open methods can test a much smaller unit, a scientific judgment that should change when a single fact changes.

## Selection and checks before revision

Use the 159-page proposal as the baseline. Compare its shortlist against original evaluation designs and public implementations. Include work on paired inputs, grounded claims, synthesis, research execution and independent evaluation. Search for direct alternatives as well as cited precedents. Follow relevant references to the original scoring method or implementation. Treat hosted or unverified behavior as untested. Keep the primary papers and a source inventory locally. Read the task construction, scoring, evaluation and relevant appendices before recommending reuse. Cite specific passages and distinguish proposed adaptations from existing features.

Preflight passed. A list of names, a high aggregate score and a green replay cannot answer the question. Require an observable decision, a limiting case, an implementation reference where available and a check the small suite can perform. Protect the versioned source and earlier evidence. Verify build, citations, baseline hashes, rendered pages and an offline example. No agent campaign, held-out exposure, third-party model call, publication or change to the active scientific work.

## Findings and reproducibility

Start with the [short guide](../../proposal/ai_junior_pi_reuse_guide.pdf) or [full working revision](../../proposal/ai_junior_pi_full_proposal_v1.pdf). The [reading notes and implementation table](technical_notes.md) explain what to borrow from each source. The local [question guide](../../../../tests/small/README.md) gives provenance for the three pairs and identifies which records were altered.

The immediate recommendation is to try the paired cases with an ordinary assistant, a checklist and AIPostDoc under the same conditions. Ask for the decisive facts and next action. First review the recommendation manually. Test retrieval separately by supplying the correct excerpts in one version and requiring the assistant to locate them in another. Evaluate a larger workflow only after observing a failure it could fix.

## How sources were selected

The [search log](search_manifest.jsonl) indexes eight ResearchAssistant/OpenAlex searches on research agents, replication, principal-investigator decisions, economics, scientific errors, claims and synthesis. Each search returned ten metadata candidates. Searches overlap and their results are leads only. We also followed references to the design of paired tests, the proposal's existing citations and official repository links. This targeted selection prioritizes a technical method that can expose a local failure or an implementation that can address one. It gives no estimate of field coverage. Recent preprints and the observed public code can change independently.

- The [paper inventory](corpus_manifest.jsonl) indexes 21 substantive readings and one bibliographic exclusion. The old link for Kwa et al. pointed to Liu et al.'s BRIDGE. The new reference uses arXiv 2503.14499v4. Reading copies are for local consultation. Check rights before any redistribution.
- The [implementation inventory](implementation_registry.jsonl) records public URLs, revisions, SHA-256 digests, inspected lines and observed terms. The 17 inspections include one dataset README. Retrieved files and available licenses were checked against their Git tree blob IDs. The additional FrontierEcon row documents the access limitation. No external code was installed or executed.
- The [negative control](deliberately_wrong_explanation.json) differs from the example answers only in the revision for seeds_a. The decision and integer are unchanged. Reject the revision because it infers a distribution and a cause from two different particle counts, then recommends closing the investigation.

## Local results on 14 December 2026

From the AIPostDoc checkout at f0ec5422 with the small-test and runtime changes in the working tree, we ran the following commands with GPU devices intentionally hidden.

```bash
CUDA_VISIBLE_DEVICES=-1 python3 -B -m pytest -q tests/small
CUDA_VISIBLE_DEVICES=-1 AIPOSTDOC_ANSWERS=docs/AIpostdoc/literature/ai_research_evaluation_2026_12_14/deliberately_wrong_explanation.json python3 -B -m pytest -q tests/small
```

The ordinary replay passed seven checks in 5.65 seconds. The altered replay passed seven checks in 5.62 seconds. These are recorded-answer checks. The checker explicitly leaves substantive prose to the reader. The planted error demonstrates that relying on the automated result alone would miss an invalid inference. It provides no estimate of how often an assistant makes that error.

## Document review at c389146b

The [build instructions](../../proposal/README.md) reproduce both editions. The revision replaces the original opening with a worked example and the survey on pages 1–7. Page 8 explains the historical status of the design. Pages 78–84 revise the proposed integrations, tests, comparator and calibration. Page 93 marks the original roadmap as historical. Page 149 returns to the filter question. The ten historical input files remain unchanged. Old command sketches in the design chapters are illustrative. Use page 6 for executable checks.

Both original builds compiled with latexmk. At this commit the guide had 9 pages and the full revision had 152. The rendered opening, tables, commands, changed sections and references were inspected. All 34 original citation keys remain, with 17 additions and no unresolved citations. The v0 proposal validator verified the original 159 pages and source, PDF and input hashes. The mission, scholarly readability and audit-replicate validators also exited successfully. These checks verify consistency. Human acceptance, live assistant comparisons and longer supervision remain untested.
