# Named-Tool Protected-Transition Example Close Record

Date: 2026-06-18

Master-program row:

```text
0.859CS1
```

Plan:

```text
docs/plans/ai_postdoc_named_tool_protected_transition_example_2026-06-18.md
```

## Result

```text
CLOSED_PASS_NAMED_TOOL_PROTECTED_TRANSITION_EXAMPLE_WITH_LIMITS
```

## What Changed In The Proposal

The live proposal now includes a fuller Section 14 subsection:

```text
A Named-Tool Protected Transition
```

The subsection uses the self-contained BP-01 paper/code conflict fixture: paper plus-sign witness,
code minus-sign witness, predecessor no-term comparator, zero-residual diagnostic that cannot
distinguish branches, and a PI instruction forbidding model files, YAML files, and runtime.

It shows existing tools succeeding locally:

- PaperQA2 or ResearchAssistant retrieves and organizes source evidence.
- STORM or Co-STORM discovers the live questions and perspective map.
- Academic Research Skills or PaperOrchestra writes a polished careful memo.
- LangGraph or Microsoft Agent Framework checkpoints and resumes the workflow.

It then shows why AI Junior PI is still needed: the controller records typed research state,
blocks `write_model_file(candidate.mod)`, leaves `candidate.mod` absent, reloads forbidden actions
on restart, and prepares a PI packet rather than silently turning a useful memo into authorization.

## Verification

Build:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
```

Text extraction:

```text
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
```

PDF info:

```text
Pages: 89
```

Focused checks:

```text
strict log grep: no fatal errors, LaTeX warnings, package warnings, pdfTeX warnings, overfull boxes, or underfull boxes
focused extracted-text grep: found no-run finite candidate-family packet, candidate.mod absence trace, and non-claim sentence
```

Claude review:

```text
PASS_WITH_LIMITS
```

Review record:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/named_tool_protected_transition_claude_review.md
```

## Non-Claims

No exhaustive market survey, final dependency selection, license/security review, third-party
install/run, benchmark execution, AI PostDoc win over existing tools, product capability,
implementation readiness, funding readiness, proposal acceptance, BGS correctness, thesis
progress, runtime/model-file authorization, `.mod`/YAML authorization, or unsupervised autonomy is
claimed.

## Next Frontier

The next proposal-facing frontier remains:

```text
TARGET_READER_REVIEW_OF_PRIOR_ART_AND_EXISTING_TOOLS_CHAPTER
```

After that, the broader proposal should receive a coherence review checking whether the beginning,
product definition, prior art, build plan, benchmark contract, and roadmap now tell one persuasive
story rather than a collection of strong parts.
