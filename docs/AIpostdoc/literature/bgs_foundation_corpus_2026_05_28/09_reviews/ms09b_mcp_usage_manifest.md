# MS09B MCP Usage Manifest

Benchmark lane: BGS foundation corpus
Micro-step: `MS09B_FORMAL_SNAPSHOT08_PREAUTHORIZATION_GATE`
Artifact: `09_reviews/ms09b_snapshot08_preauthorization_gate.md`

## Tool Usage

| tool/MCP | command or function | purpose | artifact served | result | non-claim |
| --- | --- | --- | --- | --- | --- |
| shell/local files | `sed`, `rg`, `find`, `test -f` | inspect prerequisite records and confirm cited paths exist | MS09B preauthorization gate | prerequisite files found and reviewed locally | does not certify paper correctness, prose quality, or product capability |
| Decision Kernel validator | `python3 -c ... validate_ai_postdoc_decision_plan_file(...)` | verify MS09B decision object admits the selected preauthorization path | decision validation record | accepted with no errors/warnings | does not authorize Snapshot 08 prose by itself |
| local LaTeX/PDF tools inherited from MS09A | `latexmk`, `pdftotext` outputs under `ms09a_rendered_foundation/` | provide rendered foundation evidence used by MS09A | MS09A rendered common-sense review | rendered foundation PDF/text existed before MS09B | does not certify Snapshot 08 quality |
| Claude Code review | `claude -p "$(cat .../round_01_prompt.md)"` | external review of the MS09B authorization gate | MS09B review loop | pending before review, to be filled by close record | Claude acceptance is internal validation, not PI approval or product capability |

## Verification Role

What the tool output verifies:

```text
The MS09B decision object is structurally valid, cited local prerequisite artifacts exist, and the
Claude review route is specified.
```

What the tool output does not verify:

```text
It does not verify empirical BGS correctness, executable model validity, likelihood/posterior
readiness, Snapshot 08 quality, thesis progress, benchmark completion, or AI-PostDoc product
capability.
```

How the result feeds the next gate:

```text
The manifest supports only the MS09B authorization review. If MS09B accepts, the next action may be
bounded Snapshot 08 benchmark draft generation followed by rendered/common-sense/audit/exposition
review. If MS09B rejects, the named prerequisite or controller-learning blocker must be repaired.
```

## Review Routing

| review target | prompt path | command | verdict path | verdict |
| --- | --- | --- | --- | --- |
| `snapshot08_authorization_gate_review` | `09_reviews/ms09b_claude_review_rounds/round_01_prompt.md` | `claude -p "$(cat 09_reviews/ms09b_claude_review_rounds/round_01_prompt.md)"` | `09_reviews/ms09b_claude_review_rounds/round_01_accept.md` or rejection/invalid/procedural record | pending |

## Manifest Verdict

```text
COMPLETE_FOR_PRE_REVIEW
```
