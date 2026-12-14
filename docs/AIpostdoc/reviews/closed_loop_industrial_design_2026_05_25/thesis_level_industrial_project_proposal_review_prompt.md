# Thesis-Level Industrial Project Proposal Review Prompt

Review target:

```text
thesis_level_industrial_project_proposal_review
```

Active lane: AI-PostDoc industrial design thesis writing only.

Do not evaluate BGS foundation control, corrected-model claims, implementation readiness, or
production readiness.

Controlling artifacts:

```text
docs/plans/ai_postdoc_industrial_design_master_program_v2_closed_loop_product_design_2026-05-25.md
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_product_concept_package.md
docs/AIpostdoc/reviews/closed_loop_industrial_design_2026_05_25/product_concept_package_builder_actionability_claude_review.md
```

Rewritten thesis artifacts:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/build_thesis_monograph.py
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
```

Local diagnostics:

```text
python3 -m py_compile build_thesis_monograph.py: PASS
latexmk -pdf -interaction=nonstopmode -halt-on-error: PASS
PDF pages: 68, explanatory only
detex word count: 21,291, explanatory only
old scaffold labels scan: no matches for Failure translation, Worked Scenario,
Implementation Implication, or An implementation of this chapter would begin
required product-term scan: product surface/surface, workflow, MVP, component,
data model/data-state objects, state model/state transitions, control loop, MCP,
API, build path, evaluation, doc generator/document generator, implementation ticket present
appendix scan: no structural \appendix command; no Reader-Utility Appendix; only
Evidence Archive note and natural-language appendix rejection/externalization references remain
```

Question:

Does the rewritten thesis now read as a real thesis-level industrial project proposal for the AI
Postdoc Workbench, rather than governance commentary, row-filling, or appendix-preserving prose?

Required verdict format:

```text
VERDICT: ACCEPT
```

or

```text
VERDICT: BLOCK
```

Review questions:

- What is the AI Postdoc product?
- Who uses it?
- What problem/pain does it solve?
- What is the MVP?
- What are the product surfaces/workflows?
- What are the components?
- What is the data/state model?
- What is the control loop?
- What are the APIs/MCP boundaries?
- What are 2-3 possible build paths?
- What should be built first, and why?
- How would we test that the system is actually an AI Postdoc rather than a doc generator with rules?
- Did the appendix get removed or externalized?
- Does each major case-study defect receive a product response?

Veto diagnostics:

- product concept remains governance commentary;
- surfaces/workflows are absent or generic;
- appendix remains as a thesis appendix;
- case defects are not answered by product behavior;
- MVP tickets are not builder-actionable;
- components/data/API boundaries are only noun lists;
- review accepts row presence rather than thesis-level product quality;
- acceptance is transferred to Phase 7, monograph completion, implementation readiness, or production readiness.

Required response sections:

1. verdict;
2. answers to the review questions with pass/fail table;
3. appendix removal/externalization verdict;
4. strongest remaining weaknesses;
5. current verdict label;
6. next executable frontier;
7. explicit non-claims.

Non-claims to preserve:

- no Phase 7 acceptance unless explicitly reviewed and accepted under that target;
- no thesis progress certification unless objective delta is inspected and named;
- no monograph completion;
- no BGS correctness;
- no corrected-model status;
- no implementation readiness;
- no production readiness.
