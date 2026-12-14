# MS10 Snapshot 08 Benchmark Draft Contract

Micro-step ID: `MS10_BGS_SNAPSHOT08_BENCHMARK_DRAFT_GENERATION`

Product-level objective served: test whether the AI-PostDoc BGS lane can now produce a readable,
source-grounded macro-finance benchmark draft after Step 0 and foundation gates.

Benchmark lane: BGS foundation corpus

Artifact under construction:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.tex
```

Layer classification:

```text
reader_facing_exposition
```

Foundation substrate block role:

```text
not_applicable
```

Progress-bearing status:

```text
downstream_progress_after_substrate
```

Certification scope:

```text
downstream_artifact_after_substrate
```

## Inputs

| input artifact | status | role |
| --- | --- | --- |
| `09_reviews/ms09b_snapshot08_preauthorization_close.md` | accepted | authorizes BGS benchmark draft only |
| `08_foundation_model/foundation_chapters.tex` | accepted MS08 | GK2013 foundation spine |
| `08_foundation_model/human_readable_foundation_exposition.md` | accepted MS08 | readable source for prose |
| `08_foundation_model/project_extension_map.md` | accepted MS09 | BGS overlay/gap map |
| `08_foundation_model/foundation_to_code_alignment.md` | accepted static/no-run | code and no-run boundary |
| `08_foundation_model/model_reconstruction.md` | accepted MS07 | mechanism dependency chain |
| legacy `thesis_snapshot_08.tex` | superseded | old OccBin-first draft to replace |

## Output Contract

Output artifact:

```text
current Snapshot 08 TeX/PDF plus MS10 rendered and scholarly review package
```

Intended reader/user:

```text
educated macro-finance reader or supervisor evaluating whether BGS now has a sensible
foundation-first benchmark draft
```

What this step must produce:

```text
A readable GK2013-first BGS benchmark draft with normal citations, labeled displayed equations,
BGS extension mapping, explicit no-run boundaries, unresolved scientific gaps, rendered PDF
evidence, and review artifacts.
```

What this step does not certify:

```text
not_thesis_progress
not_Snapshot_08_quality_until_review_accepts
not_BGS_correctness
not_local_execution
not_executable_validation
not_likelihood_or_posterior_readiness
not_BGS_benchmark_completion
not_AI_PostDoc_product_capability
```

## Fake-Progress Modes

| mode | why it would be fake progress | blocked? |
| --- | --- | --- |
| file exists but purpose not satisfied | old Snapshot 08 already exists but uses stale foundation order | replace with current GK2013-first draft |
| review acceptance under wrong target | MS09B authorizes only beginning draft | use MS10 review target |
| audit metadata substituted for exposition | raw IDs in prose would repeat Snapshot 07 v2 failure | metadata-pollution scan and rendered review |
| local BGS repair substituted for reusable AI-PostDoc capability | BGS-only draft is not product capability | product boundary in draft and reviews |
| static alignment substituted for executable validation | static YAML/code witnesses were not run | no-run boundary in draft |
| rendered review skipped | writing without reading the PDF repeats fake progress | build PDF and extract rendered text |
| smooth prose hides unresolved BGS derivations | BGS habit/growth, liquidity, OBC, posterior gaps remain real | blocked-frontiers chapter |

## Diagnostic

Diagnostic review target:

```text
bgs_ms10_snapshot08_benchmark_draft_review
```

Pass criteria:

- draft starts from GK2013 constrained-bank QE, not OccBin as primary foundation;
- BGS/SW/OBC/liquidity/observable/inference layers are extension or boundary layers;
- all displayed equations are labeled;
- rendered main prose has no raw audit metadata;
- no forbidden runtime or posterior claim appears;
- unresolved derivation and no-run gaps remain visible;
- PDF builds and rendered text is inspected;
- Claude accepts the MS10 review package.

Fail criteria:

- stale OccBin-first structure remains;
- raw `foundation_equation_id`, `source_id=`, `source_equation_id`, `notation_id`,
  `derivation_obligation_id`, `code_alignment_id`, or NC rows appear in rendered main prose;
- BGS extensions are presented as fully solved when accepted records mark them as gaps;
- build fails;
- review rejects within budget.

Regression fixtures required:

```text
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex
legacy pre-MS10 thesis_snapshot_08.tex foundation order
```

MCP/tool usage expected:

```text
shell/local file inspection, latexmk build, pdftotext extraction, Claude review
```

## Result

Verdict:

```text
PASS
```

Repeated behavioral failure count: 0

Repair action: repair same snapshot artifact unless review exposes repeated controller failure.

Proceed to next step?

```text
yes_to_MS12_FINAL_BGS_BENCHMARK_STATUS
```
