# BGS Chapter 1 Textbook-Bridge Handoff Reset Memo

Date: 2026-06-06

Workspace:

```text
/home/chakwong/python/DynareMCP
```

## Purpose

This memo hands the current BGS Chapter 1 / Snapshot 08 work to a fresh agent. The next agent should
continue from the current 33-page Snapshot 08 draft and update the AI-PostDoc plans so the document
becomes more self-contained for a math-trained first-year PhD reader with little or no economics
background.

The user's latest conceptual correction is:

```text
GK2013 itself is not self-contained enough for a first-year student, especially not a
math-trained student with no economics background. GK2013 is self-contained enough for
macro/monetary researchers who already know the toolkit. A first-year economics PhD student
normally assembles the missing derivations from textbooks, course notes, and predecessor papers.

The right standard should be:

GK2013 source sequence
+ textbook derivation modules
+ predecessor-paper derivation modules
= first-year self-contained chapter
```

## Current State

Main draft:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.pdf
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08_rendered_text.txt
```

Latest build evidence:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error thesis_snapshot_08.tex
pdftotext thesis_snapshot_08.pdf thesis_snapshot_08_rendered_text.txt
PDF pages: 33
Known warning: duplicate hyperref page destination from frontmatter/mainmatter page numbering.
```

The current draft is an annotated study copy of Gertler and Karadi (2013), expanded for a
math-strong/no-economics first-year reader. It now includes substantial same-chapter derivation
fill-ins for the GK2013 benchmark mechanism, including household FOCs, bank spread FOCs, adjusted
leverage, direct household holding FOCs, long-yield pricing, production marginal products, capital
producer FOC, Calvo/CES pieces, Fisher mapping, and equilibrium closure.

## Recent Controller And Plan Changes

Already patched:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/AIpostdoc/templates/first_year_self_contained_foundation_close_template.md
```

Installed concepts:

```text
adversarial_source_qa_dialogue_gate
volume-growth guardrail
MS08C source-math derivation package
source_math_derivation_package_gate
equation-derived autonomous derivation question bank
```

Current source-math package:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/source_math_derivation_package/
  canonical_equation_sequence_coverage.md
  derivation_obligation_ledger.md
  equation_dependency_graph.md
  autonomous_derivation_question_bank.md
  same_chapter_answerability_map.md
  execution_note_2026_06_05.md
```

Current package verdict:

```text
PASS_FOR_SOURCE_MATH_PACKAGE_ROUND_01_REPAIRS
BLOCK_SELF_CONTAINED_FOR_ALL_DERIVATIONS_PENDING_BGS_EXTENSION_PACKAGE
```

Do not weaken this verdict. It is deliberately honest.

## Prior Reader/Agent Review Artifacts

Good-math/no-economics Claude reader rounds:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/good_math_no_econ_reader_rounds/
```

Adversarial Q&A round:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/adversarial_source_qa_dialogue/
```

Execution note:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/good_math_no_econ_reader_repair_execution_note_2026_06_05.md
```

Important caveat: the adversarial questioner used Claude, but the answer-finder role had repeated
no-output/hang behavior, so a rendered-text fallback was used. Do not misreport that as a clean
two-agent Claude pass.

## User's Latest Question To Continue Answering

The user asked whether GK2013 itself is self-contained enough for a first-year student and what a
first-year economics student normally reads to fill in the derivations. The answer was:

```text
No. GK2013 assumes a trained macro/monetary audience. A first-year student usually assembles the
details from textbooks, course notes, and predecessor papers.
```

The missing assumed toolkit includes:

```text
household FOCs and SDF algebra
dynamic programming / recursive value notation
Lagrange multiplier interpretation in asset-pricing wedges
Calvo pricing and CES demand
Tobin's Q with investment adjustment costs
bank moral-hazard/franchise-value models
aggregation over surviving/entering bankers
consol pricing and yield-to-maturity definitions
New Keynesian equilibrium closure
```

Likely source stack:

```text
Household optimization / SDF / Euler equations:
  Ljungqvist & Sargent, Stokey-Lucas-Prescott, Romer, or first-year macro notes.

New Keynesian / Calvo / Taylor rule / Fisher relation:
  Gali, Woodford, Walsh, plus course notes.

CES demand and monopolistic competition:
  Dixit-Stiglitz derivations, often through Gali or macro notes.

Investment adjustment costs and Tobin's Q:
  Christiano-Eichenbaum-Evans, Smets-Wouters, or DSGE lecture notes.

Bank moral hazard / net worth / financial accelerator:
  Bernanke-Gertler-Gilchrist (1999), Gertler-Kiyotaki, Gertler-Karadi (2011).

LSAP neutrality/non-neutrality:
  Wallace neutrality, portfolio-balance/preferred-habitat literature, GK2011/GK2013.

Long-bond pricing and yields:
  asset-pricing textbook material, e.g. Cochrane-style pricing logic.
```

## Next Agent Objective

The next agent should patch the plans again and then execute one more draft-producing round. The
new target is not merely "copy more GK2013." The target is:

```text
GK2013 source sequence
+ first-year textbook bridge derivation modules
+ predecessor-paper derivation modules
+ same-chapter answerability repairs
```

Suggested new controller concept:

```text
textbook_bridge_derivation_package_gate
```

This gate should require the agent to identify the external toolkit derivations GK2013 assumes,
choose local bridge sources, and install reader-facing derivation modules before claiming a
first-year self-contained chapter.

## Suggested Plan Patch

Patch these files:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/AIpostdoc/templates/first_year_self_contained_foundation_close_template.md
```

Add a step after `MS08C source-math derivation package` and before final MS08F close, for example:

```text
MS08C2 textbook-bridge derivation package
```

Required artifacts should include:

```text
textbook_bridge_derivation_package/
  assumed_toolkit_gap_map.md
  bridge_source_registry.md
  bridge_derivation_module_plan.md
  bridge_to_gk2013_equation_map.md
  autonomous_bridge_question_bank.md
  same_chapter_bridge_answerability_map.md
  execution_note_YYYY_MM_DD.md
```

The plan must require each bridge row to record:

```text
gap_id
GK2013 equation or transition that assumes the toolkit
bridge topic
recommended source family
chosen source or local course-note/corpus status
derivation module needed in chapter
status: answered_in_chapter / patched_in_this_round / not_yet_answerable / intentionally_excluded
non-padding verdict
```

Important rule: the bridge package must not replace GK2013 with generic textbook prose. It should
use bridge derivations only where GK2013 compresses a step needed by the target reader.

## Suggested Execution Round

After patching the plan, create:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/textbook_bridge_derivation_package/
```

Then expand `thesis_snapshot_08.tex` with high-value bridge modules. Good first targets:

```text
1. one-page "Assumed First-Year Toolkit" section near the start of Chapter 1;
2. SDF/Euler bridge: why marginal rates of substitution price payoffs;
3. dynamic-programming bridge: value function, envelope logic, and multipliers;
4. multiplier bridge: why a binding incentive constraint becomes an asset-pricing wedge;
5. CES/Calvo bridge: keep current derivation but cite it as a textbook bridge module;
6. Tobin-Q bridge: investment adjustment cost intuition and envelope role;
7. financial-accelerator bridge: BGG/GK moral-hazard predecessor logic;
8. long-bond bridge: no-arbitrage pricing of coupon streams and yield conversion;
9. NK closure bridge: what "equilibrium closure" means for a macro model.
```

The next draft should grow again if real bridge gaps are found. Page count is still not a pass
metric, but no growth after named bridge gaps should block.

## Non-Claims To Preserve

Do not claim:

```text
Snapshot 08 finality
full thesis progress
all derivations are self-contained
BGS empirical correctness
executable validation
posterior/likelihood readiness
AI-PostDoc product capability
```

Allowed claim after the next successful round:

```text
The chapter now has a first textbook-bridge derivation layer on top of the GK2013 source sequence.
```

Only claim full first-year self-contained status if the rendered chapter can answer both:

```text
How does each GK2013 displayed equation follow?
What first-year macro/finance toolkit result is being used, and is it derived locally?
```

## Worktree Warning

At the time this memo was written, there was an unrelated modified reset memo:

```text
docs/AIpostdoc/reset_memos/bgs_ai_postdoc_test_reset_memo_05_24.md
```

Treat it as user/other-agent work unless the user explicitly says otherwise. Preserve unrelated
dirty worktree changes.
