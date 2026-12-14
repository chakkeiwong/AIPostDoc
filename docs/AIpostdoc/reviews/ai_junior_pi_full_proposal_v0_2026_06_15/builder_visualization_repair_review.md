# AI Junior PI Builder-Visualization Repair Review

Date: 2026-06-16

Reviewed artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
```

Plan:

```text
docs/plans/ai_junior_pi_builder_visualization_repair_2026-06-16.md
```

## Actual-Reader Failure

The previous name-to-content repair did not meet the stronger reader standard:

```text
The reviewer can visualize the implementation work and can feel that he even knows how to do it
after reading the proposal.
```

This means the build layer must do more than name files, commands, and objects. It must show the
first implementation path: what a junior builder writes first, what each function returns, which
files mutate after each command, what the first test asserts, and where the hard work begins after
the first slice.

## Repair Applied

Added a new section:

```text
A Builder's First Week: From Empty Package To First Blocked File
```

The section adds:

- PR-01 as the first implementation slice;
- first-week deliverable: `prepare-review-packet` blocks and leaves `review_packet.md` absent;
- first functions and return contracts:
  `init_task`, `append_evidence`, `propose_action`, `gate_action`,
  `validate_review_packet`, and `prepare_review_packet`;
- small state model in plain Python-record terms;
- command-by-command file mutation sequence;
- pytest-style acceptance test that persists to `actions.jsonl`, writes `gate_verdict.json`, and
  asserts `review_packet.md` is absent;
- explicit MVP boundary: PR-01 covers review-action wording and caveat-as-permission failure,
  while restart inheritance, bad-paper branch collapse, diagnostic overreach, and runtime/model-file
  boundaries are next fixtures.

## Claude Read-Only Review

Claude read-only review returned:

```text
PASS_WITH_LIMITS
```

Must-fix issues:

1. First five functions did not align perfectly with the later command/file story.
2. The pytest example skipped persistence through the same run-file path used by the CLI.
3. The hard-work paragraph needed to distinguish PR-01 scope from later fixtures.

These were patched before close:

- `propose_action` now appends to `actions.jsonl`;
- `gate_action` now writes `gate_verdict.json`;
- `prepare_review_packet` reads `gate_verdict.json` or calls `gate_action`;
- the test now checks persisted `actions.jsonl` and `gate_verdict.json`;
- PR-01 scope is explicitly limited to two failure modes, with later fixtures named separately.

## Verification

Commands run:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
pdfinfo ai_junior_pi_full_proposal_v0.pdf
rg -n "^(Overfull|Underfull)|LaTeX Warning|Package .* Warning|pdfTeX warning|^!" ai_junior_pi_full_proposal_v0.log
```

Final result:

```text
PDF built successfully.
PDF pages: 67.
Text extraction succeeded.
Warning/error grep: no matches.
```

## Review Verdict

```text
CLOSED_PASS_BUILDER_VISUALIZATION_REPAIR_WITH_LIMITS
```

The proposal now does a materially better job of letting a reviewer visualize the first
implementation slice. It still does not implement the product. The next meaningful test is a
whole-proposal target-reader read asking whether the product is now understandable, buildable,
and worth months rather than days.

## Non-Claims

This review does not claim product implementation, executable fixture existence, product
capability, funding readiness, proposal acceptance, implementation readiness, BGS correctness,
thesis progress, runtime/model-file authorization, `.mod`/YAML authorization, or unsupervised
autonomy.
