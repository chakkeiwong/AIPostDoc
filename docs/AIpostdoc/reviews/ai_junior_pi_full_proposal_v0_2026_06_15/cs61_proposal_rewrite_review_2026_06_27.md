# CS61 Proposal Rewrite Local Review

Date: 2026-06-27

Artifact under review:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_cs61_case_study_rewrite_2026_06_27.tex
```

## Verdict

```text
CS61_READER_FACING_CASE_STUDY_REWRITE_ACCEPT_WITH_LIMITS
```

## What Changed In The Proposal

The canonical proposal now renders a new case-study layer:

1. `Case Study Chapter 1: The Paper That Would Not Become One Clean Model`
2. `Case Study Chapter 2: The Proposal That Knew The Law And Still Failed`
3. `Case Study Synthesis: The Missing Composition Layer`

The older CS59 case-study block remains hidden in the TeX source inside `\iffalse`, but it is absent
from the rendered PDF/text. The rendered proposal uses the CS61 layer.

## Reader-Facing Delta

The new layer improves the prior case-study material in four ways.

First, it no longer asks the reader to admire a private archive. It opens with two ordinary research
situations: reconstructing a damaged technical paper and turning a messy research history into a
proposal.

Second, it explains the repeated failure in public language: useful local controls existed, but they
did not compose into authority over the next consequential action.

Third, it turns abstract product claims into visible transitions. The worker proposes a tempting next
action; the system checks evidence, permissions, reader understanding, or goal-completion state; the
wrong action is narrowed, blocked, continued, or routed to a real senior-PI decision.

Fourth, it treats serious baselines fairly. A strong prompt, skill file, reset memo, review template,
templated audit, or thin wrapper can win or tie if it keeps wrong files absent, live uncertainties
visible, review packets blocked until repair, and senior-PI attention protected until a real decision.

## Local Human-Readability Check

Status: `PASS_WITH_LIMITS`

The CS61 layer is understandable without knowing internal filenames or the CS60/CS61 planning history.
It still appears late in a 117-page proposal that contains broader vocabulary debt from earlier
sections, including terms such as protected actions, side effects, and restart records. That broader
problem is not solved by this narrow rewrite.

Within the CS61 layer, the strongest human-readable moves are:

- "the old workflow had good instruments, but no single action path";
- "the wrong file not appearing" as a physical proof of product behavior;
- the "files exist, PDF builds, checklist ticks appear" scene showing false completion;
- the one-sentence baseline loss conditions.

## Overclaim Check

Status: `PASS`

The rewrite does not claim final proposal readiness, product capability, benchmark victory, funding
readiness, implementation readiness, BGS correctness, or unsupervised scientific autonomy. It states
that the first prototype must be judged by whether prompts, skills, reset memos, templates, and thin
wrappers can beat it.

## Remaining Weaknesses

1. The case-study layer is still short relative to the full scale of the failure corpus. It is a proposal
   layer, not the serious 15,000-trace scholarly/industrial autopsy the user ultimately wants.
2. The broader proposal still contains older product vocabulary and internal-process residue. CS61
   improves the late case-study chapters but does not rewrite the whole document's public vocabulary.
3. The case studies now make the product behavior more visible, but they still do not include full
   diagrams, class structures, code skeletons, or runnable benchmark fixtures.
4. Placement remains a future issue: the strongest case-study material appears near the end rather than
   being fully woven into the opening promise.

## Verification

Commands run:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
pdfinfo ai_junior_pi_full_proposal_v0.pdf
rg -n "Warning|Error|Overfull|Underfull|undefined|Citation|multiply defined|Fatal|referenced but does not exist" ai_junior_pi_full_proposal_v0.log
rg -n "Case Study Chapter 1: The Paper That Would Not Become One Clean Model|Case Study Chapter 2: The Proposal That Knew The Law And Still Failed|Case Study Synthesis: The Missing Composition Layer|A Technical Paper That Would Not Become One Clean Model|A Proposal That Became More Careful But Less Convincing" ai_junior_pi_full_proposal_v0.txt ai_junior_pi_full_proposal_v0.toc
```

Results:

- PDF rebuilt successfully.
- PDF page count: 117.
- Build log scan returned no warning/error/undefined/citation/fatal hits under the pattern above.
- New CS61 headings appear in both rendered text and TOC.
- Old CS59 public headings are absent from rendered text.
- Patched same-artifact sentences appear in rendered text.

## Next Frontier

The next progress-bearing frontier is not to declare the full proposal final. The next frontier is a
broader proposal-flow rewrite that moves the strongest CS61 lesson earlier, reduces whole-document
private vocabulary, and adds build diagrams/classes/benchmark fixtures where the proposal still feels
too verbal.
