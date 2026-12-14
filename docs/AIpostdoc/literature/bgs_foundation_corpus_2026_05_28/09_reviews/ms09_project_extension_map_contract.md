# MS09 Project Extension Map Contract

Date: 2026-06-01
Micro-step ID: `MS09_PROJECT_EXTENSION_MAP_FROM_ACCEPTED_FOUNDATION_EXPOSITION`

Artifact under construction:

```text
08_foundation_model/project_extension_map.md
```

Layer classification:

```text
project_extension_mapping
```

Certification scope:

```text
local_MS09_project_extension_map_only
```

## Required Inputs

| input artifact | status | role |
| --- | --- | --- |
| `09_reviews/ms08_foundation_exposition_close.md` | `MS08_HUMAN_READABLE_FOUNDATION_EXPOSITION_ACCEPTED_LOCAL_ONLY` | accepted GK2013 reader-facing foundation input |
| `08_foundation_model/foundation_chapters.tex` | accepted by MS08 | readable foundation anchors |
| `08_foundation_model/model_reconstruction.md` | accepted by MS07 | mechanism reconstruction input |
| `selected_primary_foundation.md` | accepted local prerequisite | unique primary foundation and extension-family boundaries |
| `source_equation_inventory.md` plus accepted delta | accepted substrate | source-equation IDs and locations |
| `source_grounded_notation_contract.md` plus accepted delta | accepted substrate | notation IDs and extension tags |
| `derivation_obligation_ledger.md` plus accepted delta | accepted substrate | derivation obligations and extension-map statuses |
| `08_foundation_model/foundation_to_code_alignment.md` | accepted static/no-run alignment input | code-alignment and no-run boundaries |
| `05_pi_reading_notes/bgs_primary_paper_pi_reading_note.md` | accepted technical reading note | BGS target model and appendix evidence |

## Output Contract

The output must be a source-grounded map from BGS project claims and implementation blocks to the
accepted GK2013 foundation exposition. It must:

- state, in ordinary prose, what BGS adds to the GK2013 constrained-bank QE foundation;
- map each major BGS extension family to at least one accepted foundation anchor or explicit gap;
- separate GK2013 primary foundation, SW macro backbone, BGS target extensions, OBC/ZLB solution
  methods, observables, liquidity injections, shock processes, and posterior/estimation paths;
- cite source-equation IDs, derivation obligations, notation records, and static code-alignment
  records for each mapping row;
- preserve the no-run boundary for pydsge, Dynare, posterior, likelihood, MCMC, HMC, and long
  compute;
- identify which rows are ready for later synthesis and which remain method/no-run or empirical
  gaps.

What this step does not certify:

```text
literature_review_complete
thesis_progress
Snapshot_08_authorized
executable_validation_passed
posterior_likelihood_MCMC_HMC_authorized
benchmark_completion_claim
product_capability_acceptance
empirical_validity_of_BGS_claims
```

## Fake-Progress Modes

| mode | why it would be fake progress | blocked by |
| --- | --- | --- |
| source registry substituted for extension map | registry rows do not explain how BGS extends GK2013 | MS09 review |
| BGS treated as primary foundation | would undo the accepted primary-foundation choice | primary-foundation discipline |
| SW/OBC/method rows displace economics | method/macro blocks cannot replace constrained-bank QE mechanism | extension-family separation |
| static YAML treated as executable validation | no pydsge/Dynare/posterior run was authorized | no-run certificate |
| generic future-work list | does not map claims to source/equation/code evidence | mapping table |
| Snapshot/thesis progress claimed | wrong target class | non-claim boundary |

## Diagnostic

Review target:

```text
bgs_ms09_project_extension_map_review
```

Pass criteria:

- first line of Claude response is `ACCEPT`;
- `project_extension_map.md` is understandable as a BGS-to-GK2013 bridge without consulting
  governance history;
- each major BGS extension family has foundation anchor, source-equation evidence, derivation
  obligation, and static code/no-run evidence or an explicit gap;
- GK2013 remains primary and BGS/SW/method material remains extension or boundary;
- no executable, posterior, likelihood, benchmark-completion, thesis, Snapshot, or product claim is
  made.

Fail criteria:

- the artifact is just a source registry, equation-anchor list, or future-work table;
- BGS, SW, OBC, EnKF, pydsge, or posterior methods displace GK2013 as foundation;
- static alignment is overclaimed as an executable run;
- extension gaps are hidden or replaced by vague prose;
- thesis/Snapshot/product progress is claimed.

## Result

```text
MS09_PROJECT_EXTENSION_MAP_ACCEPTED_LOCAL_ONLY
```

Review record:

```text
09_reviews/ms09_claude_review_rounds/round_01_accept.md
```
