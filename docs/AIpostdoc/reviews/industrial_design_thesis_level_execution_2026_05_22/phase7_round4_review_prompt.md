# Claude Review Prompt: Phase 7 Round 4

Review target class: `thesis_level_ai_postdoc_industrial_design_monograph_review`

Round 4 after three Claude BLOCK reviews. We are in
`/home/chakwong/python/DynareMCP`.

Return a final review in this single response. Do not return only a preamble or
intent-to-inspect note. The first non-whitespace line of the final answer must
be exactly `ACCEPT` or `BLOCK`.

Critically review:

- `docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.tex`
- `docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf`
- `docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/phase6_fulfillment_audits.md`
- `docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/build_thesis_monograph.py`
- `docs/AIpostdoc/reviews/industrial_design_thesis_level_execution_2026_05_22/phase7_claude_review_round_01.md`
- `docs/AIpostdoc/reviews/industrial_design_thesis_level_execution_2026_05_22/phase7_claude_review_round_02.md`
- `docs/AIpostdoc/reviews/industrial_design_thesis_level_execution_2026_05_22/phase7_claude_review_round_03.md`

Prior BLOCK reasons:

- Round 1: generator-repetitive body, packet/audit scaffold pseudo-fulfillment,
  copied-ledger-style pseudo-integration, formulaic scenarios, and undermined
  audit credibility.
- Round 2: label cleanup did not fix the formulaic body; evidence, mechanism,
  repair, and scenario blocks still behaved like a template generator.
- Round 3: surface variation improved, but the repeated rhetorical skeleton
  remained dominant across chapters, repair paragraphs, packet sections, and
  worked scenarios. The Round 3 review specifically blocked acceptance because
  the body still read as generated modular blocks rather than chapter-specific
  thesis-grade synthesis.

Round 4 repairs made:

- patched `build_thesis_monograph.py`, not only the generated TeX;
- replaced the repeated section architecture with `CHAPTER_SECTION_PLANS`,
  giving each chapter chapter-specific section titles;
- added `CHAPTER_ARGUMENT_EXTENSIONS`, `CHAPTER_ROUND4_EXTENSIONS`, and
  `CHAPTER_READER_ARGUMENTS`, so every chapter now has manually written
  chapter-specific argumentative body prose;
- removed the old `Mechanism Development From ...` section pattern entirely;
- rewrote packet, failure, and scenario rendering to reduce the exact repeated
  phrases named in the Round 3 block;
- rebuilt TeX and PDF from the patched generator;
- updated `phase6_fulfillment_audits.md` with Round 4 measurements and a
  non-claim that hard gates are veto evidence only, not proof of thesis quality.

Round 4 local measurements:

- `python3 -m py_compile .../build_thesis_monograph.py` passed.
- `python3 .../build_thesis_monograph.py` regenerated the TeX.
- `latexmk -pdf -interaction=nonstopmode -halt-on-error ai_postdoc_industrial_design_thesis_level_2026_05_22.tex` passed.
- `pdfinfo ...pdf` reports 151 pages.
- `detex ...tex | wc -w` reports 59,513 words.
- `rg -o 'Worked Scenario [0-9]+\.[0-9]+' ...tex | wc -l` reports 55.
- The old blocker-string check returns no matches for:
  `not as a row imported`, `scenario turns on`,
  `next artifact is therefore narrower`, `Mechanism Development From`,
  `Packet Fulfillment Candidate`, `Integration candidate`,
  `The old behavior allowed this failure`,
  `The actor in this scenario is not merely`, `This scenario is distinct`,
  `bounded rule: the agent must preserve`, and
  `state is the distinction between observed artifact`.
- The audit records 18 chapter-specific reader-argument passages.

Return exactly one top-level verdict: `ACCEPT` or `BLOCK`.

BLOCK if a major blocker remains:

- still generator-repetitive rather than thesis-level synthesis;
- Round 4 only adds more words/pages while preserving the Round 3 repeated
  rhetorical skeleton;
- chapter-specific prose is too isolated to repair the surrounding generated
  body;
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
