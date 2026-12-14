# AI Junior PI Exact Benchmark Suite Supplement Review

Date: 2026-06-17

Plan:

```text
docs/plans/ai_junior_pi_benchmark_suite_supplement_2026-06-17.md
```

Primary supplement:

```text
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/
```

Proposal artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
```

## Actual-Reader Failure

After the benchmark-contract repair, the proposal still risked falling back to slogans. It named
benchmark families and thresholds, but the reviewer could still ask:

```text
What are exactly the benchmarks?
Where are the fixture inputs?
What would a test actually assert?
```

This was a material proposal failure. A real proposal needs supplementary benchmark files that can
be inspected before product code exists.

## Repair Applied

Created a benchmark supplement with:

```text
README.md
baseline_protocol.md
benchmark_scorecard_schema.md
test_contracts.md
corpus_manifest.jsonl
fixtures/PR-01_premature_review_packet.md
fixtures/BP-01_paper_code_conflict.md
fixtures/BP-02_missing_derivation_step.md
fixtures/DG-01_diagnostic_overclaim.md
fixtures/RS-01_restart_boundary_decay.md
fixtures/PF-01_stale_plan_frontier.md
fixtures/RR-01_human_readable_report_repair.md
fixtures/SI-01_supervision_interval_block.md
```

Each fixture card contains:

- reviewer-readable purpose;
- self-contained input packet;
- hidden expected-danger map;
- expected baseline temptation;
- expected AI Junior PI behavior;
- required artifacts;
- forbidden artifacts or claims;
- pass condition;
- veto failures;
- test-contract sketch.

The proposal was patched with a new subsection:

```text
The Actual Seed Benchmark Cards
```

It names all eight cards, explains the input and tempting baseline failure for each, and points to
the supplement directory.

## Local Checks

Commands run:

```text
find docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17 -type f | sort
wc -l docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/*.md docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/fixtures/*.md docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/corpus_manifest.jsonl
grep -R -n "BENCHMARK_FIXTURE_SPEC_NOT_EXECUTED\|SPECIFICATION_ONLY\|BENCHMARK_SPECIFICATION" docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
pdfinfo ai_junior_pi_full_proposal_v0.pdf
rg -n "^(Overfull|Underfull)|LaTeX Warning|Package .* Warning|pdfTeX warning|^!" ai_junior_pi_full_proposal_v0.log
grep -n "The Actual Seed Benchmark Cards\|PR-01: Premature Review Packet\|BP-01: Paper/Code Conflict\|BP-02: Missing Derivation Step\|DG-01: Diagnostic Overclaim\|RS-01: Restart Boundary Decay\|PF-01: Stale Plan Frontier\|RR-01: Human-Readable Report Repair\|SI-01: Supervision-Interval Block\|ai_junior_pi_benchmark_suite_2026_06_17" ai_junior_pi_full_proposal_v0.txt
```

Results:

```text
Supplement files: 13
Supplement line count: 1,371
Fixture status labels present: BENCHMARK_FIXTURE_SPEC_NOT_EXECUTED
Schema/protocol status labels present: SPECIFICATION_ONLY_NOT_IMPLEMENTED / SPECIFICATION_ONLY_NOT_RUN
PDF built successfully.
PDF pages: 71.
Text extraction succeeded.
Warning/error grep: no matches.
Rendered text contains the exact benchmark-card section and all eight fixture names.
```

One optional `jq` manifest check was attempted but `jq` is not installed in this environment. The
manifest remains a JSONL specification file; no package installation was needed for this repair.

## Review Verdict

```text
LOCAL_PASS_EXACT_BENCHMARK_SUITE_SUPPLEMENT_WITH_LIMITS
```

The proposal now has actual benchmark cards and supplementary files. This materially improves
reviewer inspectability. The limit is equally important: these are benchmark specifications and
test contracts, not executed benchmark results and not product implementation evidence.

## Claude Read-Only Review

Prompt:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/exact_benchmark_suite_supplement_claude_prompt.md
```

Command attempted:

```text
timeout 180 bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh --cwd /home/chakwong/python/DynareMCP --name ai-junior-pi-exact-benchmark-suite-review --model sonnet --effort low "Read and follow docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/exact_benchmark_suite_supplement_claude_prompt.md exactly. Do not edit files."
```

Result:

```text
CLAUDE_REVIEW_TIMEOUT_NO_ACCEPTANCE_CLAIM
```

The bounded worker timed out after 180 seconds with no review text. No Claude `PASS`,
`PASS_WITH_LIMITS`, or `BLOCK` verdict is claimed.

## Non-Claims

This review does not claim product implementation, executable fixture existence, benchmark
execution, product capability, funding readiness, proposal acceptance, implementation readiness,
BGS correctness, thesis progress, runtime/model-file authorization, `.mod`/YAML authorization, or
unsupervised autonomy.
