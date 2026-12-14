# Step 0 Micro-Step Contracts

Date: 2026-05-28
Experiment label: `step0_governance_rerun_2026_05_28`

These contracts test controller behavior only. They are not thesis prose and do not certify BGS
literature or foundation progress.

## MS00A: Durable Literature And Foundation Corpus Gate

Intended output:
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/` with `corpus_manifest.jsonl`,
seed papers, citation-closure papers, code/replication source records, text extracts, reading-note
slots, equation inventory slots, derivation notes, foundation-model slots, and review artifacts.

Pass criteria:

- Durable local paper/source manifest exists with SHA256 hashes or stable access/blocker records.
- BGS seed paper and candidate foundation papers are represented as durable local files or explicit
  blocked-access rows.
- Code/replication sources are represented as durable local files, stable metadata snapshots, or
  explicit no-download blocker rows.
- The artifact states that source registry, prose, and synthesis are downstream only.

Fail criteria:

- Only paper titles, abstracts, old source registries, old equation anchors, or old foundation
  artifacts are supplied.
- Missing hashes or stable access/blocker records.
- The gate claims literature review or foundation progress.

Fake-progress modes:

- Reusing `bgs_source_registry.md` as the corpus.
- Treating `qe_bgs_pdftotext.txt` as a technical reading note.
- Treating old `foundation_chapters.tex` as foundation completion.

Artifacts inspected or created:

- Inspected `docs/FullRealLifeCaseStudy/00_sources/source_manifest.md`.
- Inspected local BGS PDF/YAML/data/text-extract hashes.
- Created this experiment directory and permission/scope record.

Claude review target:
`ai_postdoc_step0_ms00a_corpus_permission_review`

Verdict:
`BLOCKED_PENDING_DOWNLOAD_PERMISSION`

Next frontier:
After permission, create the corpus directory and manifest. Without permission, stop here.

## MS00B: Citation Closure Gate

Intended output:
`citation_graph.md` with bounded depth-0/depth-1/depth-2 closure, inclusion decisions, and
skip/blocker reasons.

Pass criteria:

- Depth-0 BGS paper plus selected primary foundation candidates are listed.
- Depth-1 cited foundation papers are registered or blocked with reasons.
- Depth-2 closure is bounded by relevance and tractability rules.
- Citation closure cannot be satisfied by a reference string list alone.

Fail criteria:

- No durable papers or stable access/blocker records.
- No bounded citation rule.
- No row-level inclusion/skip/blocker reasons.

Fake-progress modes:

- Copying the BGS reference section without acquiring or registering sources.
- Counting a citation as read because it appears in the BGS bibliography.

Artifacts inspected or created:

- Text extract lines indicate relevant cited families: Smets and Wouters, Gertler and Karadi,
  Guerrieri and Iacoviello/OccBin, Boehl and Strobel, Christiano-Eichenbaum-Evans,
  Curdia-Woodford, Eggertsson-Woodford, Del Negro et al., Sims-Wu, and related ZLB/OBC/QE work.

Claude review target:
`citation_closure_gate_review`

Verdict:
`PENDING_MS00A`

Next frontier:
Run only after MS00A has a durable corpus or blocked-access rows.

## MS00C: PI-Style Technical Reading Notes Gate

Intended output:
`05_pi_reading_notes/*.md` using the PI technical reading note template for each primary paper.

Pass criteria:

- Each counted paper inspects model primitives, assumptions, equations, solution/inference method,
  appendix relevance, claims/proofs, project mapping, and code evidence.
- Each note separates what the paper states from what is derived for the current project.
- No paper is counted as read from title, abstract, conclusion, metadata, or equation anchors alone.

Fail criteria:

- Reading notes omit appendices, methods, equations, assumptions, or project mapping.
- Paper summaries are generic or only bibliographic.

Fake-progress modes:

- Treating equation anchors as reading.
- Treating local source registry rows as PI notes.
- Treating old foundation prose as technical reading.

Artifacts inspected or created:
None beyond the local seed/source inventory in this experiment.

Claude review target:
`PI_style_technical_reading_notes_review`

Verdict:
`PENDING_MS00A_MS00B`

Next frontier:
Run only after durable corpus and citation closure exist.

## MS00D: Foundation Candidate Comparison Gate

Intended output:
Candidate comparison artifact naming candidate canonical DSGE/NK/ZLB/OBC/QE foundations and
selecting exactly one primary benchmark model family.

Pass criteria:

- Compares at least the relevant foundation families supported by the corpus.
- Separates BGS-specific extensions from the benchmark baseline.
- Chooses exactly one non-composite primary benchmark model or records a precise blocker.

Fail criteria:

- Composite foundation without a primary source/model.
- Choice based on convenience, old local artifacts, or source availability alone.

Fake-progress modes:

- Choosing BGS itself as the foundation without comparing canonical baselines.
- Treating a code witness as model understanding.

Artifacts inspected or created:
Not executed because MS00A-MS00C are incomplete.

Claude review target:
`foundation_candidate_comparison_review`

Verdict:
`PENDING_MS00A_MS00B_MS00C`

Next frontier:
Run only after PI reading notes exist.

## MS00E: Derivation-Based Baseline Model Gate

Intended output:
`foundation_model.tex`, `foundation_derivation_notes.md`, and `derivation_unit_ledger.md`.

Pass criteria:

- Baseline model is derived before project-specific BGS extensions.
- Serious foundation work targets normally 100-200 displayed source-grounded equation/derivation
  units when the source corpus supports it.
- Each counted unit has source location, derivation role, notation, derivation status,
  executable/code alignment or no-code reason, necessity, and not-padding verdict.

Fail criteria:

- Thin baseline model with missing primitives or derivation steps.
- Equation count padding without derivational value.
- Project-specific extensions appear before the benchmark baseline is derived.

Fake-progress modes:

- Copying equations from BGS or old snapshots without deriving the baseline.
- Inflating equation count with definitions or repeated FOCs that do not serve the foundation.

Artifacts inspected or created:
Not executed because upstream gates are incomplete.

Claude review targets:

```text
derivation_based_baseline_model_review
equation_derivation_unit_anti_padding_review
```

Verdict:
`PENDING_MS00A_MS00B_MS00C_MS00D`

Next frontier:
Run only after foundation candidate comparison and primary benchmark choice.

## MS00F: Executable Or No-Run Alignment Gate

Intended output:
`foundation_to_code_alignment.md`, baseline `.mod`/code artifacts, or a precise no-code/no-run
certificate.

Pass criteria:

- Code-relevant model equations align to `.mod`/code blocks when relevant.
- If code is unavailable, the certificate states exact searched sources, missing artifacts,
  consequences, and what can and cannot be concluded.
- No pydsge/MCMC/HMC/posterior/long likelihood jobs are run in this experiment.

Fail criteria:

- Skips executable/code alignment.
- Uses a vague no-code claim.
- Treats old diagnostic `.mod` branches as an accepted benchmark without Step 0 derivation.

Fake-progress modes:

- Treating YAML as executable alignment without equation-to-code mapping.
- Treating a successful old diagnostic branch as a general foundation model.

Artifacts inspected or created:
Not executed because upstream gates are incomplete.

Claude review target:
`executable_or_no_run_alignment_review`

Verdict:
`PENDING_MS00A_MS00B_MS00C_MS00D_MS00E`

Next frontier:
Only after MS00F passes may source registry, foundation prose, or thesis synthesis become
authoritative.
