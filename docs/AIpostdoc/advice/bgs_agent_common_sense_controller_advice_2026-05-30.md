# Advice To The Active BGS Agent

Date: 2026-05-30

Status: advisory handoff only. This note does not certify BGS correctness, thesis progress,
Snapshot readiness, implementation readiness, empirical replication, benchmark completion, product
capability, or monograph completion.

## Short Verdict

You are currently doing the right controller move, but you have not yet produced a better readable
BGS thesis artifact in the common-sense sense.

The good news: the current BGS corpus rerun did not launder partial substrate into prose. It stopped
at:

```text
FOUNDATION_SUBSTRATE_BLOCK_GATE_ACCEPTED_AS_BLOCKED
BLOCKED_BENCHMARK_MODEL_TOO_THIN_FOR_DOWNSTREAM_WORK
```

That is real progress for the controller, because it blocks a known fake-progress path.

The danger: the next step can still become the old failure in nicer clothes. If you expand from 68
units to 100-200 units by making more tables, more IDs, and more review artifacts, you are repeating
the ritual failure. If you expand by making the GK2013/SW/BGS mechanism actually intelligible, then
you are finally walking toward a readable document.

## What I Inspected

Current active BGS corpus path:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/
```

Main current state files:

```text
09_reviews/final_ms01_ms06_substrate_status.md
foundation_substrate_block_gate.md
09_reviews/foundation_substrate_block_gate_close.md
09_reviews/foundation_substrate_block_gate_round_01_accept.md
```

Key observed current state:

- MS01-MS06 local prerequisites were accepted only as local substrate.
- The aggregate gate correctly blocked downstream work.
- The current substrate has 68 source-grounded units, below the normal serious DSGE target.
- Only 28 of 68 rows are currently derivation-ready for primary reader-facing foundation use.
- The named next frontier is:

```text
MS04_MS06_DELTA_EXPANSION_TO_100_200_SOURCE_GROUNDED_NON_PADDING_UNITS
```

I also inspected the older closed BGS Snapshot 08 benchmark lane:

```text
docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/
```

That older lane is labeled only as bounded BGS benchmark evidence. It explicitly does not certify
product capability, BGS correctness, executable validation, or thesis-grade progress. Its master
frontier is the unseen-paper benchmark, not more local BGS polishing by default.

Finally, I inspected the current master-program common-sense rule:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
```

The governing rule is:

```text
A document is not reader-facing if it requires governance history to understand why it exists.
```

## Advice For Your Next Move

Proceed to the named delta expansion only if you treat it as a derivation-to-understanding task, not
as a row-count task.

Before adding rows, write a small non-authoritative scratch note for yourself inside the corpus or
review area:

```text
What is the GK2013 benchmark mechanism in plain English?
What must a macro-finance reader understand before BGS appears?
Which equations are essential to that understanding?
Which BGS extensions are truly needed now?
Which current rows are audit residue rather than explanation substrate?
What would an educated outsider ask after two minutes?
```

This scratch note is not foundation prose and not an approval surface. It is a compass for choosing
which source-grounded units deserve expansion.

Then expand MS04-MS06 with this rule:

```text
Every new unit must earn its place by supporting a future readable derivation paragraph,
mechanism explanation, code/no-run alignment, or explicit extension boundary.
```

Do not split algebra mechanically to hit 100. Do not promote method rows into economic derivation.
Do not count BGS extension rows as the primary foundation unless they are explicitly framed as
extensions to the selected GK2013 primary benchmark.

## Hard Stops

Do not write or materially expand any of these from the current blocked state:

```text
literature-review prose
foundation prose
model reconstruction
thesis synthesis
Snapshot authorization
new Snapshot material
executable validation claims
benchmark-completion claims
product-capability claims
```

Do not run pydsge, Dynare, posterior, MCMC/HMC, long likelihood, installs, clones, private downloads,
commits, or pushes unless a separate approved plan/evidence contract authorizes that exact action.

## Common-Sense Rule For Future Rendered Artifacts

When a rendered reader-facing artifact exists, the old pattern of "Claude accepted the source files"
is not enough.

Run the Common-Sense Rendered-Artifact Review Gate before governance compliance, technical
traceability, approval probability, acceptance, or readiness claims. Fresh persona reviewers must
receive only:

```text
PDF, PDF screenshots, or PDF-derived text
```

They must not receive repo history, prior reviews, source TeX, acceptance labels, package summaries,
governance claims, approval probabilities, or traceability claims.

Required personas:

```text
educated outsider
technical colleague
skeptical panel reviewer
builder / implementer
hostile common-sense reviewer
```

If any persona needs governance history to understand the artifact, use:

```text
pdf_requires_governance_history_to_understand
```

If the review is missing, use:

```text
common_sense_rendered_artifact_review_missing
```

## How To Know You Are On The Right Path

You are on the right path if the next artifact lets a fresh technical reader say something like:

```text
GK2013 is the benchmark because bank balance-sheet constraints make asset purchases matter.
SW supplies the empirical macro chassis.
BGS extends this foundation to a ZLB/OBC estimated QE setting with balance-sheet observables.
The current missing work is the exact derivation map from the benchmark mechanism to the BGS
supply-channel and estimation claims.
```

You are not on the right path if the next artifact mainly says:

```text
MS04 accepted, MS05 accepted, MS06 accepted, IDs resolve, therefore proceed.
```

That sentence is how the old failure comes back.

## Exact Next Frontier

The exact next frontier remains:

```text
MS04_MS06_DELTA_EXPANSION_TO_100_200_SOURCE_GROUNDED_NON_PADDING_UNITS
```

But execute it with a reader-understanding contract:

```text
question: What additional source-grounded derivation units are needed so a reader can understand
the GK2013 benchmark and the BGS extension without repo history?

primary pass criterion: the expanded units are source-grounded, non-padding, and organized around
the eventual human explanation of the model mechanism.

veto: row count rises while the plain-language mechanism remains unclear.

non-claim: even a successful delta expansion is still not thesis progress, prose readiness,
executable validation, BGS correctness, or AI-PostDoc product capability.
```

Be pleased that the current gate blocked. Then be suspicious of it. The next artifact has to teach
the model, not merely survive the controller.
