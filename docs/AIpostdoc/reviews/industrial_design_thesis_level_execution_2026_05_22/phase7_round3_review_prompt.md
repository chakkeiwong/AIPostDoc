# Claude Review Prompt: Phase 7 Round 3

Review target class: `thesis_level_ai_postdoc_industrial_design_monograph_review`

Round 3 after two Claude BLOCK reviews. We are in
`/home/chakwong/python/DynareMCP`.

Critically review:

- `docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.tex`
- `docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf`
- `docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/phase6_fulfillment_audits.md`
- `docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/build_thesis_monograph.py`
- `docs/AIpostdoc/reviews/industrial_design_thesis_level_execution_2026_05_22/phase7_claude_review_round_01.md`
- `docs/AIpostdoc/reviews/industrial_design_thesis_level_execution_2026_05_22/phase7_claude_review_round_02.md`

Round 1 BLOCK was for:

- generator-repetitive body;
- packet/audit scaffold pseudo-fulfillment;
- copied-ledger-style pseudo-integration;
- formulaic scenarios;
- undermined audit credibility.

Round 2 BLOCK was for:

- explicit labels were cleaned up, but the body still behaved like a template generator;
- repeated sentence-level reuse across evidence, mechanism, repair, and scenario blocks;
- pseudo-integrative body prose rather than chapter-specific thesis-grade synthesis.

Round 3 repairs made:

- patched `build_thesis_monograph.py`, not only the generated TeX;
- added chapter-local operation surfaces, state fields, design moves, reader tests, and repair focuses;
- added packet-specific mechanism notes for PDP-01 through PDP-25;
- varied evidence-use prose by artifact role, control surface, state field, and chapter design move;
- varied failure translation prose by repair tactic and early diagnostic;
- varied worked scenarios by chapter-local actor, artifact, design surface, state field, gate, and consequence;
- rebuilt the TeX/PDF from the patched generator;
- remeasured PDF at 168 pages and TeX body at 66,877 `detex` words;
- verified old repeated phrases no longer match:
  `Packet Fulfillment Candidate`, `Integration candidate`,
  `The old behavior allowed this failure`, `The actor in this scenario is not merely`,
  `This scenario is distinct`, `bounded rule: the agent must preserve`,
  `state is the distinction between observed artifact`.

Return exactly one top-level verdict: `ACCEPT` or `BLOCK`.

BLOCK if a major blocker remains:

- still generator-repetitive rather than thesis-level synthesis;
- packet-name-only fulfillment;
- copied-ledger pseudo-integration;
- formulaic scenarios;
- dishonest audit counts;
- under hard quantitative gates;
- unsupported BGS scientific claims;
- corrected-model claims;
- implementation-readiness claims;
- production-readiness claims;
- thesis-progress claims;
- review-target-transfer claims;
- PDF/page count treated as sufficient proof.

If ACCEPT, state exactly what is accepted and residual risks.

Acceptance must not certify BGS correctness, implementation readiness,
production readiness, thesis progress, or anything outside this review target.
