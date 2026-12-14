# MS02 Code Registry Micro-Step Contract

Micro-step ID: MS02

Product-level objective served: preserve inspectable code/model witnesses for the BGS benchmark
path without running pydsge, Dynare, MCMC/HMC, posterior, or likelihood jobs and without treating
BGS code as the canonical foundation.

Benchmark lane: BGS failed-case benchmark

Artifact under construction: `bgs_code_registry.md`

Layer classification:

```text
audit_substrate
```

## Inputs

| input artifact | status | role |
| --- | --- | --- |
| `bgs_source_registry.md` | MS01 accepted | source IDs and benchmark roles |
| `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/executable_code_registry.md` | accepted substrate with no-run caveat | inherited code rows and code-block IDs |
| `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/executable_code_registry_review.md` | `ACCEPT_AS_SUBSTRATE_WITH_NO_RUN_CAVEAT` | prior code substrate review |
| `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/no_mod_foundation_certificate.md` | no-run certificate | explains no local executable baseline claim |
| `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml` | local project witness | BGS YAML witness, not canonical baseline |
| `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod` | local diagnostic witness | diagnostic branch, not corrected BGS model |

## Output Contract

Output artifact: `bgs_code_registry.md`

Intended reader/user: future AI-PostDoc agents and reviewers executing BGS benchmark code-alignment
and model-reconstruction micro-steps.

What new capability, evidence, derivation, explanation, or decision this step must produce:

```text
A benchmark-local code registry that identifies primary external code witnesses, BGS project
witnesses, inspected code blocks, executable statuses, no-run caveats, and the exact boundaries on
what code evidence may be used for in later BGS benchmark micro-steps.
```

What this step does not certify:

- local executable baseline exists;
- OccBin/Dynare code was cloned, installed, or run;
- pydsge was run;
- BGS diagnostic `.mod` is corrected or implementation-ready;
- Snapshot 08 authorization;
- AI-PostDoc product capability.

## Fake-Progress Modes

| mode | why it would be fake progress | blocked? |
| --- | --- | --- |
| file exists but purpose not satisfied | A registry without code-block IDs or executable status cannot support later alignment. | yes |
| review acceptance under wrong target | A code registry review cannot certify prose, benchmark success, or Snapshot 08. | yes |
| audit metadata substituted for exposition | MS02 is code substrate only and cannot authorize reader-facing prose. | yes |
| local BGS repair substituted for reusable AI-PostDoc capability | BGS code witnesses are project variation only and cannot certify product capability. | yes |

## Diagnostic

Diagnostic review target:

```text
bgs_benchmark_micro_step_review
```

Pass criteria:

- code rows have stable `benchmark_code_source_id`, inherited `code_source_id`, and linked
  `benchmark_source_id`;
- inspected code blocks have stable `benchmark_code_block_id`;
- executable status is explicit and honest;
- no pydsge/Dynare/MCMC/HMC/posterior/likelihood run is claimed;
- BGS YAML and diagnostic `.mod` are labeled project variation/local diagnostic witness, not
  canonical baseline or corrected model;
- output points to MS03 primary foundation choice, not Snapshot 08.

Fail criteria:

- `cited_not_run` is promoted to local executable evidence;
- external raw URL code is treated as cloned/installed;
- BGS local code is treated as canonical baseline;
- diagnostic `.mod` is treated as corrected BGS model;
- product capability, benchmark success, or Snapshot 08 authorization is claimed.

Regression fixtures required: not required for MS02.

MCP/tool usage expected: local file inspection only; no pydsge, Dynare, clone/install, or long
compute.

## Result

Verdict:

```text
PASS_PENDING_REVIEW
```

Repeated behavioral failure count: 0

Repair action: run MS02 review; patch if valid rejection identifies missing code rows, block IDs,
or caveats.

Proceed to next step?

```text
no
```
