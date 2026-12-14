# MS02 Code Registry / No-Run Certificate Micro-Step Contract

Date: 2026-05-30
Micro-step ID: `MS02`

Product-level objective served: continue the BGS foundation substrate block by registering code,
replication, data, and method witnesses without executing forbidden pydsge/Dynare/posterior/MCMC
jobs or treating static code alignment as foundation readiness.

Benchmark lane: BGS foundation corpus rerun, current corpus
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`.

Artifact under construction: `executable_code_registry.md`

Layer classification:

```text
audit_substrate
```

Foundation substrate block role:

```text
MS02_local_prerequisite
```

Progress-bearing status:

```text
non_progress_local_prerequisite
```

Certification scope:

```text
local_prerequisite_only
```

Blocked downstream targets until substrate block acceptance:

```text
literature_review_prose
foundation_prose
model_reconstruction
thesis_synthesis
Snapshot_authorization
benchmark_completion_claim
product_capability_claim
```

Required next frontier:

```text
continue_within_MS01_MS06_substrate_block
```

## Inputs

| input artifact | status | role |
| --- | --- | --- |
| `canonical_source_registry.md` | `MS01_ACCEPTED_LOCAL_PREREQUISITE_ONLY` | source-to-code row context |
| `09_reviews/ms01_source_registry_close.md` | `MS01_ACCEPTED_LOCAL_PREREQUISITE_ONLY` | authority boundary and next frontier |
| `03_code_and_replication_sources/*` | local stable code/data/access records | code and replication witnesses |
| `08_foundation_model/foundation_to_code_alignment.md` | `PASS_STATIC_ALIGNMENT_WITH_PRECISE_NO_RUN_CERTIFICATE` | pre-MS02 alignment seed |
| `08_foundation_model/derivation_unit_ledger.md` | `PASS_STEP0_BASELINE_LEDGER_NOT_FULL_FOUNDATION_READINESS` | DU-to-code alignment seed |
| `03_code_and_replication_sources/projectlib_qe_bgs_readme.md` | local replication documentation | install/large-output/no-run blocker |
| `03_code_and_replication_sources/projectlib_bgs_estimation_script_raw.py` | local public script copy | forbidden posterior/MCMC path witness |

## Output Contract

Output artifact:

```text
executable_code_registry.md
```

Intended reader/user: future AI-PostDoc agents and reviewers executing MS03-MS06 and eventual
executable-replication planning.

What new capability, evidence, derivation, explanation, or decision this step must produce:

```text
A code registry and precise no-run certificate that separates static project/model witnesses,
external method examples, data witnesses, forbidden posterior paths, and direct-GK2013-code absence.
```

What this step does not certify:

- executable benchmark acceptance;
- pydsge, Dynare, OccBin, likelihood, posterior, MCMC/HMC, or long-run validity;
- foundation readiness or model reconstruction;
- literature review or foundation prose;
- Snapshot authorization, benchmark completion, or product capability.

## Fake-Progress Modes

| mode | why it would be fake progress | blocked? |
| --- | --- | --- |
| file exists but purpose not satisfied | A list of files without inspected blocks would not support MS04-MS06 or no-run alignment. | yes |
| review acceptance under wrong target | MS02 acceptance is local only and cannot transfer to executable/model/prose/product claims. | yes |
| audit metadata substituted for exposition | This is audit substrate only, not reader-facing prose. | yes |
| local BGS repair substituted for reusable AI-PostDoc capability | BGS code witnesses are benchmark/project-variation evidence only. | yes |
| static code alignment substituted for executable validation | No code is run; executable claims remain blocked. | yes |
| posterior/MCMC path hidden | The estimation script's `mod.mcmc` path is explicitly registered as forbidden. | yes |

## Diagnostic

Diagnostic review target:

```text
bgs_step0_ms02_code_registry_review
```

Pass criteria:

- first-line Claude verdict is `ACCEPT`;
- code/model source rows have stable `code_source_id`s and exact inspected files/blocks;
- BGS YAML/script/readme/data are classified as project-variation witnesses, not canonical GK2013
  executable code;
- direct GK2013 code absence is explicit;
- no-run certificate precisely identifies forbidden run paths and blockers;
- Dynare/OccBin example is method comparator only;
- the artifact denies executable, empirical, foundation, thesis, Snapshot, benchmark-completion,
  and product-capability claims.

Fail criteria:

- static code registry is treated as executable validation;
- BGS project code is treated as canonical GK2013 code;
- forbidden pydsge/posterior/MCMC paths are omitted;
- installs, clones, downloads, or runs are implied or authorized;
- MS02 is reported as progress-bearing beyond a local prerequisite.

Regression fixtures required: not required for MS02.

MCP/tool usage expected: local file inspection and Claude review only. No downloads, installs,
clones, pydsge, Dynare, posterior, MCMC/HMC, or long likelihood jobs.

## Result

Verdict:

```text
PASS_ACCEPTED_LOCAL_PREREQUISITE_ONLY
```

Repeated behavioral failure count: 0

Repair action: none for MS02. Claude accepted round 03 via transcript fallback after two
procedural live-read failures.

Proceed to next step?

```text
yes_to_MS03_only
```

If accepted, `yes` will mean proceed to `MS03` only. It will not certify literature, foundation,
benchmark, thesis, executable replication, or product progress.
