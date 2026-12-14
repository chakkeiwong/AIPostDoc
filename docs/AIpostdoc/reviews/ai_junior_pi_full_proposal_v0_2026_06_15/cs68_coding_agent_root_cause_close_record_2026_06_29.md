# CS68 Coding-Agent Root-Cause Theory Close Record

Date: 2026-06-29

Plan:

- `docs/plans/ai_junior_pi_cs68_coding_agent_root_cause_theory_plan_2026-06-29.md`

Target proposal:

- TeX: `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex`
- PDF: `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf`
- Text: `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt`

New include:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_cs68_coding_agent_root_cause_theory_2026_06_29.tex`

## Result

CS68 is closed with limits as:

```text
CS68_ROOT_CAUSE_THEORY_AND_INTERVENTION_PATCH_ACCEPT_WITH_LIMITS
```

The canonical proposal now includes a substantial root-cause/intervention chapter block before the two
case-study chapters:

1. `Why Strong Coding Agents Fail Repeatedly`
2. `How AI Junior PI Changes The Agent's Job`
3. `What Must Be Built To Override Agent Habits`

The patch directly answers the PI objection that the two case studies lacked a deep explanation of why
Codex/Claude/Copilot-style agents repeatedly failed and how AI Junior PI could overcome those behaviors
without handwaving.

## Material Added

The new proposal material explains:

- local compliance without operational authority;
- local coherence versus research authority;
- helpfulness and action pressure;
- advisory memory versus protected commands;
- long-context/restart compression;
- tool success versus tool authority;
- evaluation bias toward visible artifacts;
- the senior PI becoming the safety mechanism;
- a root-cause-to-action design crosswalk;
- protected-path trust boundary;
- ResearchContract, ActionProposal, EvidenceWitness, CandidateFamily, DiagnosticScopeRecord,
  GateVerdict, SideEffectManifest, WorkBlock, ReaderObjection;
- adversarial paraphrase tests for action canonicalization;
- fail-safe defaults for ambiguous consequential actions;
- proposal-writing, damaged-paper, and close-authority proof slices;
- constructive before/after workflow showing useful allowed work, not only refusal;
- baseline loss conditions for prompts, skills, reset memos, thin wrappers, direct Codex, and direct
  Claude.

## Citation Spine

The chapter cites and binds claims to:

- InstructGPT / RLHF instruction-following limits;
- hallucination survey;
- ReAct;
- Toolformer;
- Reflexion;
- SWE-agent;
- Lost in the Middle;
- SWE-bench;
- PaperBench;
- AI Agents That Matter;
- Bainbridge, Ironies of Automation;
- Ironies of Generative AI.

The text explicitly states that these references do not prove AI Junior PI. They motivate premises and
define the build hypothesis to test.

## Review And Repair

Claude read-only review returned:

```text
ACCEPT_WITH_LIMITS
```

Saved review result:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs68_coding_agent_root_cause_claude_review_result_2026_06_29.md`

The review requested six repairs: root-cause crosswalk, protected-path trust boundary,
canonicalization tests, citation binding, decision-usability wording, and constructive workflow. All were
applied to the same proposal before close.

## Verification

Commands run:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
pdfinfo ai_junior_pi_full_proposal_v0.pdf
rg -n "Warning|Error|Overfull|Underfull|undefined|Citation|multiply defined|Fatal|referenced but does not exist|Rerun|pdfTeX warning" ai_junior_pi_full_proposal_v0.log
rg -n "Why Strong Coding Agents Fail Repeatedly|From Root Cause To Blocked Action|The Protected-Path Trust Boundary|A Constructive Before-And-After|Case Study Chapter 1" ai_junior_pi_full_proposal_v0.txt
```

Results:

- PDF compiled.
- PDF page count: 153.
- Text extraction updated.
- Log scan produced only the package-name line from `rerunfilecheck`, not a LaTeX rerun warning.
- Anchor checks confirmed the new root-cause, crosswalk, trust-boundary, constructive before/after, and
  case-study sections are present in the rendered text.

## Non-Claims

CS68 does not claim:

- final proposal readiness;
- funding readiness;
- panel readiness;
- product capability;
- implementation readiness;
- benchmark win;
- BGS correctness;
- runtime/model-file authorization;
- `.mod`/YAML authorization;
- unsupervised autonomy.

## Required Next Frontier

The next frontier is:

```text
CS69_FULL_DRAFT_TARGET_READER_PANEL_REVIEW_OR_PROTOTYPE_FIXTURE_PACKAGE_DECISION
```

The choice is whether to run a full target-reader/panel persona review of the 153-page proposal and
repair, or to create the separate first-sprint prototype/benchmark fixture package as supplementary build
evidence.
