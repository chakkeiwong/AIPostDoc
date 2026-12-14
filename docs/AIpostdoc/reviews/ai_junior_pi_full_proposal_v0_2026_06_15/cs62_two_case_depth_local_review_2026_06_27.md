# CS62 Two Case Chapter Depth Local Review

Date: 2026-06-27

Artifact under review:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_cs62_two_case_chapter_depth_rewrite_2026_06_27.tex
```

## Verdict

```text
CS62_TWO_CASE_DEPTH_REWRITE_ACCEPT_WITH_LIMITS
```

## Reader-Facing Delta

The prior CS61 layer was readable and memorable, but too compressed. It had scenes, not enough
mechanism. CS62 rewrites the case-study layer into two deeper chapters:

1. `Case Study Chapter 1: Reading A Damaged Paper Without Inventing The Paper We Wish We Had`
2. `Case Study Chapter 2: Proposal-Writing And Proposal Repair As Junior-PI Work`
3. `Case Study Synthesis: The Missing Composition Layer`

The new chapters do not move the lesson earlier. They strengthen the two chapters first.

## Depth Check

Status: `PASS_WITH_LIMITS`

Each major failure family now answers:

- what the problem was;
- what had already been tried;
- why the problem kept returning;
- what AI Junior PI must build that changes the next action;
- what first test or benchmark trap would expose failure.

Chapter 1 now covers damaged-paper reconstruction through witness authority, live-branch survival,
diagnostic overpromotion, permission leakage, work-block fragmentation, and honest-but-unreadable
decision packets.

Chapter 2 now covers proposal repair through purpose opacity, evidence overload, text-files-plus-LLM
objection, build names without build content, side-review substitution, clean-short regression, reader
emotion as evidence, and quick scaffold promotion.

## Human-Readability Check

Status: `PASS_WITH_LIMITS`

The prose is public-facing and avoids raw BGS node names, CS numbers, filenames, artifact IDs, and
private archive jargon in the new CS62 include. It still uses some product terms such as gate, wrapper,
contract, and ledger, but now introduces them by behavior: what is checked, what is blocked, what
continues, and what remains absent.

The strongest human-readable moves are:

- "The old workflow often knew the right caution. The caution did not reliably govern the next action."
- "The product is not the text file. The product is the enforced transition from proposed action to
  allowed or forbidden side effect."
- "Clarity may compress substance. It may not delete it."
- "A complete outline is not allowed to impersonate a completed study."
- "Can the next doorway ignore what the previous doorway learned?"

## Product-Substance Check

Status: `PASS_WITH_LIMITS`

The chapters now give concrete product methods:

- witness-authority graph;
- candidate-family manager;
- diagnostic-scope and method-contract audit;
- action canonicalizer and protected side-effect wrapper;
- work-block controller with plan-drift detection;
- senior-PI decision-packet gate;
- reader contract and purpose gate;
- evidence reader-utility gate;
- protected transition authority;
- builder-visualization gate;
- same-artifact repair gate;
- canonical-version and layer-coverage gate;
- reader-objection ledger;
- scale-aware study-depth gate.

These are still prototype-guiding mechanisms, not final implementation diagrams or full code design.
Future work still needs class diagrams, payload schemas, API/CLI details, and benchmark fixtures.

## Overclaim Check

Status: `PASS`

The CS62 chapters do not claim final proposal readiness, implemented product capability, benchmark
win, BGS correctness, funding readiness, implementation readiness, or unsupervised autonomy. Baselines
are repeatedly allowed to win or tie.

## Remaining Weaknesses

1. The chapters are now serious proposal chapters, but not yet the full 150-250 page proposal standard.
2. Product methods are concrete enough for proposal argument, but not yet complete build specifications.
3. The broader proposal still has older vocabulary and prior sections that may not match CS62's newer
   depth and tone.
4. The failure corpus is still compressed; CS62 shows representative mechanisms, not a full source-by-
   source autopsy.

## Verification

Commands run:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
pdfinfo ai_junior_pi_full_proposal_v0.pdf
rg -n "Warning|Error|Overfull|Underfull|undefined|Citation|multiply defined|Fatal|referenced but does not exist" ai_junior_pi_full_proposal_v0.log
rg -n "Case Study Chapter 1: Reading A Damaged Paper Without Inventing The Paper We Wish We Had|Case Study Chapter 2: Proposal-Writing And Proposal Repair As Junior-PI Work|The Paper That Would Not Become One Clean Model|The Proposal That Knew The Law And Still Failed" ai_junior_pi_full_proposal_v0.txt ai_junior_pi_full_proposal_v0.toc
```

Results:

- PDF rebuilt successfully.
- PDF page count: 123.
- Extracted text regenerated.
- Build-log scan returned no warning/error/undefined/citation/fatal hits under the pattern above.
- CS62 headings appear in rendered text and TOC.
- CS61 case-study headings are absent from rendered text.
- Same-artifact post-Claude repair markers appear in rendered text.

## Next Frontier

The next frontier is not moving the lesson earlier. The next frontier should be either:

1. a further depth pass that adds diagrams, class/object sketches, payload schemas, and benchmark fixture
   examples behind these two chapters; or
2. a whole-proposal consistency pass only after the two chapters are judged deep enough by the user.
