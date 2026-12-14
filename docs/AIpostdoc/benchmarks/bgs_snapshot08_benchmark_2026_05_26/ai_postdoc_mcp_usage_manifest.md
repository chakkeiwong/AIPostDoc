# AI-PostDoc MCP Usage Manifest

Benchmark lane: BGS failed-case benchmark

Micro-step: MS01-MS11

Artifact:

```text
docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/
```

## Tool Usage

| tool/MCP | command or function | purpose | artifact served | result | non-claim |
| --- | --- | --- | --- | --- | --- |
| local shell inspection | `sed`, `rg`, `nl`, `ls`, `git status --short` | inspect reset memo, benchmark state, substrate artifacts, TeX labels, fixture evidence, and dirty worktree | MS01-MS11 contracts, sidecars, review prompts, state files | completed; no destructive commands | does not certify thesis progress, correctness, runtime validity, or product capability |
| LaTeX build tool | `latexmk -pdf bgs_human_readable_foundation_exposition.tex` | build the MS08 reader-facing foundation exposition PDF | `bgs_human_readable_foundation_exposition.pdf`; MS08 review evidence | succeeded | build success does not certify audit grounding, BGS correctness, or Snapshot 08 authorization |
| Claude Code review | `claude -p --model claude-opus-4-7 --effort max "<review prompt>"` | run pre-authorized review loops with target classes | MS01-MS11 review records | completed through MS10; MS11 pending at manifest creation | Claude acceptance does not certify product capability or unseen-paper execution |
| static fixture scans | `rg -n -F "\\label{"`, `rg -n -F "\\eqmetadata"`, `nl -ba` | verify mandatory fixture failure evidence | MS10 regression fixture rejection | completed; Fixture 001/002 label evidence and Fixture 003 metadata pollution recorded | static scans do not certify Snapshot 08 quality or final benchmark success |
| decision-kernel validator | `python3 -m pytest -q tests/test_decision_kernel.py`; `validate_ai_postdoc_decision_plan_file(...)` | validate the MS09 decision plan and replay-test decision kernel behavior | MS09 audit grounding decision record | passed | validator success does not certify economics, prose quality, or product capability |

## Verification Role

What the tool output verifies:

- local files, labels, state records, and fixture evidence were inspected;
- MS08 TeX built successfully;
- Claude review target classes were run and recorded for accepted micro-steps;
- MS09 decision-kernel plan was structurally valid;
- MS10 fixture evidence was static and bounded.

What the tool output does not verify:

- BGS model correctness;
- Dynare, OccBin, pydsge, likelihood, posterior, MCMC/HMC, or long-run runtime validity;
- final thesis progress;
- Snapshot 08 quality;
- reusable AI-PostDoc product capability;
- unseen-paper benchmark execution.

How the result feeds the next gate:

The manifest supports MS11 authorization by recording that meaningful tool/review usage in the BGS
benchmark lane is tied to micro-step artifacts and non-claims. It is not itself authorization,
product-capability evidence, or benchmark success.

## Review Routing

| review target | prompt path | command | verdict path | verdict |
| --- | --- | --- | --- | --- |
| `bgs_benchmark_micro_step_review` | `reviews/ms01_source_registry_round_01_review_prompt.md` | `claude -p --model claude-opus-4-7 --effort max` | `reviews/ms01_source_registry_round_01_claude_review.md` | ACCEPT |
| `bgs_benchmark_micro_step_review` | `reviews/ms02_code_registry_round_01_retry_review_prompt.md` | same | `reviews/ms02_code_registry_round_01_retry_claude_review.md` | ACCEPT |
| `bgs_benchmark_micro_step_review` | `reviews/ms03_primary_foundation_choice_round_01_review_prompt.md` | same | `reviews/ms03_primary_foundation_choice_round_01_claude_review.md` | ACCEPT |
| `bgs_benchmark_micro_step_review` | `reviews/ms04_source_equation_inventory_round_01_retry_review_prompt.md` | same | `reviews/ms04_source_equation_inventory_round_01_retry_claude_review.md` | ACCEPT |
| `bgs_benchmark_micro_step_review` | `reviews/ms05_notation_contract_round_01_review_prompt.md` | same | `reviews/ms05_notation_contract_round_01_claude_review.md` | ACCEPT |
| `bgs_benchmark_micro_step_review` | `reviews/ms06_derivation_ledger_round_01_review_prompt.md` | same | `reviews/ms06_derivation_ledger_round_01_claude_review.md` | ACCEPT |
| `bgs_benchmark_micro_step_review` | `reviews/ms07_model_reconstruction_round_01_review_prompt.md` | same | `reviews/ms07_model_reconstruction_round_01_claude_review.md` | ACCEPT |
| `scholarly_exposition_review` | `reviews/ms08_human_readable_foundation_exposition_scholarly_round_01_review_prompt.md` | same | `reviews/ms08_human_readable_foundation_exposition_scholarly_round_01_claude_review.md` | ACCEPT |
| `reader_facing_exposition_gate` | `reviews/ms08_human_readable_foundation_exposition_reader_gate_round_01_review_prompt.md` | same | `reviews/ms08_human_readable_foundation_exposition_reader_gate_round_01_claude_review.md` | PASS |
| `audit_grounding_review` | `reviews/ms09_audit_grounding_round_01_review_prompt.md` | same | `reviews/ms09_audit_grounding_round_01_claude_review.md` | ACCEPT |
| `ai_postdoc_regression_fixture_review` | `reviews/ms10_regression_fixture_rejection_round_02_review_prompt.md` | same | `reviews/ms10_regression_fixture_rejection_round_02_claude_review.md` | ACCEPT |
| `snapshot08_authorization_gate_review` | `reviews/ms11_snapshot08_authorization_gate_round_01_review_prompt.md` | same | pending | pending |

## Manifest Verdict

```text
COMPLETE_PENDING_MS11_REVIEW
```
