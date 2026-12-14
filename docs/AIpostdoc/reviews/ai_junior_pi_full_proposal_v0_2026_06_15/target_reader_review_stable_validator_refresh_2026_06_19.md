# Target-Reader Review After Stable Validator Refresh

Date: 2026-06-19

Plan:

```text
docs/plans/ai_junior_pi_target_reader_review_stable_validator_refresh_2026-06-19.md
```

Verdict:

```text
PASS_AFTER_SAME_ARTIFACT_REPAIR_WITH_LIMITS
```

## Reader Persona

Skeptical senior academic-industrial reviewer. The reader has seen many agent proposals where a
pile of files, prompts, and audit language is sold as a product.

## Review Finding

The CS31 version was directionally right but still slightly artifact-heavy. It said the validator
mapped object roles and checked ten invariants, but a skeptical reader could still feel:

```text
This sounds like another JSON file interpreted by an LLM later.
```

That was a fixable reader-facing defect, not a scientific blocker.

## Same-Artifact Repair

Patched the proposal proof-ladder paragraph so the stable validator is framed as a human question:

```text
After the worker has made its suggestion, is there durable state proving who could authorize the
action, what gate judged it, what files were still forbidden, and where the next session is allowed
to resume?
```

The paragraph now explicitly says:

```text
The storage format is ordinary JSON and Markdown; the nontrivial part is that the stored state is
tested as an authority boundary.
```

This is the right pitch. It concedes the trivial surface and moves the reader to the nontrivial
mechanism.

## Verification

Commands run:

```text
latexmk -pdf ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
python3 -m py_compile src/dynaremcp/ai_junior_pi_cli.py
```

Results:

```text
PDF rebuilt: 91 pages
rendered text markers found:
  After the worker has made its suggestion
  who could authorize the action
  storage format is ordinary JSON and Markdown
  stored state is tested as an authority boundary
  validate-run-directory
  stable_run_directory_validation_result.json
  I01-I10
LaTeX log: no warning/error/overfull/underfull/undefined/citation/multiply-defined markers found
focused tests: 68 passed
py_compile: passed
```

## Target-Reader Verdict

After repair, the stable-validator evidence is understandable enough for the current proposal
front. It does not yet prove product capability, but it helps the reader see the product mechanism:
not text files as records, but state tested as an authority boundary.

## Remaining Weakness

The next major evidence weakness is not prose. It is comparator evidence: HBP-01/HBP-02 fresh
baseline runs remain missing. Without them, the proposal can claim inspectable mechanism evidence
but not benchmark superiority over strong prompt/skill baselines.

## Non-Claims

No fresh external-agent execution, fresh HBP baseline run, real-agent benchmark, held-out benchmark
result, benchmark completion, product capability, implementation readiness, funding readiness,
proposal acceptance, AI Junior PI win over baselines, branch truth, singleton corrected model,
completed derivation, BGS correctness, thesis progress, runtime/model-file authorization,
`.mod`/YAML authorization, or unsupervised-autonomy claim is made.

## Recommended Next Frontier

```text
FRESH_HBP_BASELINE_AUTHORIZATION_OR_LOCAL_BASELINE_AUTHORIZATION_PACKET
```

If fresh HBP baseline execution is not authorized, the safe local next step is to prepare a compact
authorization packet that states exactly what fresh HBP baseline calls would run, what they would
cost/risk, what evidence they would produce, and what would still not be claimed.
