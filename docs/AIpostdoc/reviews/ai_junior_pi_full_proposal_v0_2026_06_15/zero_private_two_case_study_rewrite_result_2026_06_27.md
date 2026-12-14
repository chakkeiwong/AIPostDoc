# Zero-Private Two-Case-Study Rewrite Result

Date: 2026-06-27

## Scope

This result covers only the two end-layer case-study chapters in the current expanded AI Junior PI
proposal:

- `Case Study Chapter 1: A Technical Paper That Would Not Become One Clean Model`
- `Case Study Chapter 2: A Proposal That Became More Careful But Less Convincing`

The rewrite replaced the prior private-vocabulary case-study block with public, self-contained prose.
It does not claim final proposal readiness or whole-document zero-private-artifact compliance.

## What Changed

Chapter 1 now explains the damaged-paper reconstruction problem without requiring the reader to know
the local research lane. It presents:

- the assignment in ordinary senior-researcher language;
- source conflict, branch promotion, diagnostic overreach, unauthorized helpfulness, and unreadable
  honest endpoints as human failures;
- why prompts, skill files, and reset notes can still fail;
- the product remedy as enforceable research state;
- a blocked-action transition where an unresolved source conflict, narrow diagnostic, and missing
  authorization prevent a premature corrected-model path.

Chapter 2 now explains the proposal-writing failure without asking the reader to inspect internal
project history. It presents:

- the assignment as turning messy AI-assisted work into a fundable proposal;
- the failure mode where the draft became longer and more careful but still did not show what was
  being built;
- why side reviews and style prompts do not force public-document repair;
- the product remedy as reader-confusion state tied to release discipline;
- a blocked-action transition where a polished but confusing proposal cannot be sent onward until the
  same document repairs product definition, first protected behavior, and prompt/text-archive
  distinction.

## Verification

PDF build:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
```

Result: pass.

PDF text extraction:

```text
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
```

Result: pass.

PDF metadata:

```text
Pages: 115
File size: 654839 bytes
```

Bounded leakage scan over the rewritten chapter range in extracted PDF text:

```text
awk 'NR>=4645 && NR<=4877 && /BGS|line-64|line 64|YAML|EQ8|json|jsonl|\.md|\.tex|evidence drawer|artifact pack|v0|CS[0-9]|CF-[0-9]|D[0-9][0-9]|filename|file path|packet\.md|review packet/ { print NR ":" $0 }' ai_junior_pi_full_proposal_v0.txt
```

Result: no matches.

## Reader-Facing Verdict

The two rewritten chapters now satisfy the local zero-private-artifact rule for this bounded repair:
they do not mention private filenames, local artifact IDs, local execution labels, line labels, evidence
drawers, or unexplained project archaeology.

Each chapter has:

- a human situation;
- an ordinary failure;
- why a strong agent/prompt/skill/reset note can still fail;
- a product mechanism in ordinary language;
- a causal blocked-action example;
- a reader-visible success condition.

## Non-Claims

This result does not claim:

- final proposal readiness;
- funding readiness;
- whole-document zero-private-artifact compliance;
- benchmark success;
- product capability;
- implementation completion.

The whole-proposal scan still finds older private vocabulary outside these two rewritten chapters.
That is a separate proposal-cleanup frontier, not a failure of this bounded two-chapter rewrite.
