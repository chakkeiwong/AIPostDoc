# MS08 Human-Readable Foundation Exposition Contract

Date: 2026-06-01
Micro-step ID: `MS08_HUMAN_READABLE_FOUNDATION_EXPOSITION_FROM_ACCEPTED_RECONSTRUCTION`

Artifact under construction:

```text
08_foundation_model/foundation_chapters.tex
08_foundation_model/human_readable_foundation_exposition.md
```

Layer classification:

```text
reader_facing_exposition
```

Certification scope:

```text
local_MS08_reader_facing_foundation_exposition_only
```

## Required Inputs

| input artifact | status | role |
| --- | --- | --- |
| `09_reviews/ms07_model_reconstruction_close.md` | `MS07_MODEL_RECONSTRUCTION_ACCEPTED_LOCAL_MICRO_STEP_ONLY` | accepted reconstruction input |
| `08_foundation_model/model_reconstruction.md` | accepted by MS07 | mechanism source |
| `08_foundation_model/gold_standard_foundation_chapter_comparator.md` | accepted pre-prose substrate | quality comparator |
| `09_reviews/gold_standard_comparator_round_02_accept.md` | `ACCEPT` | comparator review |
| `foundation_substrate_block_gate.md` | accepted for next micro-step only | substrate authority |
| MS01-MS06 close records plus explanatory delta review | accepted local prerequisites/substrate | traceability substrate |

## Output Contract

The output must be a readable foundation exposition for an academic reader. The TeX artifact is
the formal reader-facing source; the Markdown artifact is a readable companion draft. The output
must:

- explain why a constrained-bank QE model is needed before presenting equations;
- introduce agents, timing, notation, and mechanisms in the dependency order selected by the
  comparator;
- use normal visible citations such as "Gertler and Karadi (2013, eq. 10)" rather than raw audit
  metadata in the main prose;
- include enough displayed equations to teach the model spine, with each equation explained in
  prose;
- keep GK2013 as the primary foundation, SW as macro backbone, BGS as target extension, and OBC,
  EnKF, pydsge, posterior, MCMC, HMC, and likelihood as method/no-run boundaries;
- provide a sidecar linkage table for displayed equations.

What this step does not certify:

```text
literature_review_complete
thesis_progress
Snapshot_08_authorized
executable_validation_passed
posterior_likelihood_MCMC_HMC_authorized
benchmark_completion_claim
product_capability_acceptance
```

## Fake-Progress Modes

| mode | why it would be fake progress | blocked by |
| --- | --- | --- |
| generic textbook prose | readable but not source-grounded | comparator and review |
| raw audit metadata in main prose | traceable but unreadable | reader-facing exposition gate |
| source registry substituted for exposition | registry rows do not teach model | MS08 review |
| MS07 reconstruction copied as prose | reconstruction is not reader-facing exposition | comparator scoring |
| SW/BGS/method displacement | composite blur hides primary benchmark | extension-hygiene check |
| static code treated as execution | no run was authorized | no-run boundary |
| Snapshot/thesis progress claimed | wrong target class | non-claims |

## Diagnostic

Review target:

```text
bgs_ms08_foundation_exposition_review
```

Pass criteria:

- first line of Claude response is `ACCEPT`;
- artifact is readable to an academic reader without reading sidecar ledgers;
- raw audit metadata is absent from main prose;
- every displayed equation has a normal label and visible source reference;
- sidecar resolves displayed equations to accepted source, derivation, notation, and alignment/no-run records;
- comparator scoring passes;
- no thesis/Snapshot/executable/product claims are made.

Fail criteria:

- generic DSGE primer detached from GK2013;
- source registry, equation anchors, or audit tables substitute for exposition;
- raw metadata appears in main prose;
- displayed equations lack visible citation or sidecar linkage;
- BGS/SW/method sources displace GK2013 as the primary foundation;
- prose claims thesis, Snapshot, executable, benchmark-completion, or product progress.

## Result

```text
MS08_HUMAN_READABLE_FOUNDATION_EXPOSITION_ACCEPTED_LOCAL_ONLY
```

Review record:

```text
09_reviews/ms08_claude_review_rounds/round_01_accept.md
```
