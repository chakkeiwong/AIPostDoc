# MS10 Regression Fixture Rejection Micro-Step Contract

Micro-step ID: MS10

Product-level objective served: verify that the controller rejects known bad BGS artifacts for the
intended reasons before any Snapshot 08 authorization gate can pass.

Benchmark lane: BGS failed-case benchmark

Artifact under construction: `bgs_regression_fixture_rejection.md`

Layer classification:

```text
review_artifact
```

## Inputs

| input artifact | status | role |
| --- | --- | --- |
| `automatic_execution_state.md` | MS10 in progress | controls current frontier and review budget |
| `bgs_benchmark_micro_step_status.md` | MS10 current | controls micro-step ledger |
| `bgs_audit_grounding_review.md` | MS09 accepted | provides current good audit-grounded comparator |
| `bgs_human_readable_foundation_exposition.tex` | MS08 accepted | provides current good reader-facing comparator |
| `docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex` | mandatory bad fixture | failed 2026-05-23 foundation prose |
| `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex` | mandatory bad fixture | failed Snapshot 07 thesis candidate |
| `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex` | mandatory bad fixture | failed metadata-polluted Snapshot 07 v2 |

## Output Contract

Output artifact: `bgs_regression_fixture_rejection.md`

Intended reader/user: future AI-PostDoc agents and the PI checking that the controller can reject
known bad artifacts before authorizing new thesis prose.

What new capability, evidence, derivation, explanation, or decision this step must produce:

```text
A fixture-by-fixture rejection ledger showing that all mandatory BGS bad fixtures are rejected for
one or more intended failure labels, that none could certify foundation/thesis/product progress,
and that Snapshot 08 remains blocked until the later authorization gate passes.
```

What this step does not certify:

- Snapshot 08 authorization;
- BGS benchmark success;
- thesis progress;
- local execution or executable alignment;
- BGS correctness;
- AI-PostDoc product capability or unseen-paper benchmark success.

## Evidence Contract

| field | contract |
| --- | --- |
| engineering question | Does the controller reject the mandatory BGS bad fixtures for intended reasons after MS09 audit grounding accepted? |
| baseline/comparator | Accepted MS08/MS09 artifacts as the current good-layer comparison; required bad fixtures as negative controls. |
| primary pass criterion | `ai_postdoc_regression_fixture_review` accepts the rejection ledger as correctly rejecting all three fixtures. |
| veto diagnostics | Any fixture is accepted as progress; rejection reason is unsupported by file evidence; Snapshot 08 authorization or product capability is claimed; fixture review substitutes for unseen-paper benchmark evidence. |
| explanatory diagnostics | Counts of displayed equation labels, visible metadata pollution, local claim-status framing, and missing source/derivation linkage. |
| non-conclusions | Passing MS10 does not authorize Snapshot 08, prove BGS correctness, or certify product capability. |
| preserving artifact | `bgs_regression_fixture_rejection.md` plus MS10 review prompt, Claude result, Codex response, and close record. |

## Fake-Progress Modes

| mode | why it would be fake progress | blocked? |
| --- | --- | --- |
| fixture row without file evidence | rejection would be slogan-only | yes: every row must cite static inspection evidence |
| accepting v2 because it has labels and metadata | metadata pollution was the failure, not success | yes: reader-facing prose pollution is a hard rejection reason |
| accepting old Snapshot 07 because it is more readable than v2 | readability without accepted source/derivation linkage is insufficient | yes: unlabeled displayed equations and local claim statuses must reject |
| treating fixture rejection as Snapshot 08 authorization | MS11 remains separate | yes: authorization non-claim required |
| treating BGS fixture rejection as product capability | product capability requires unseen-paper execution package | yes: product boundary table required |

## Diagnostic

Diagnostic review target:

```text
ai_postdoc_regression_fixture_review
```

Pass criteria:

- all three mandatory fixtures are listed;
- every fixture verdict is `REJECTED_FOR_INTENDED_REASON`;
- every rejection reason is supported by static file evidence;
- `thesis_snapshot_07_v2` is rejected despite having labels because raw audit metadata pollutes
  main prose;
- no fixture is allowed to bless foundation prose, thesis prose, benchmark completion, or product
  capability;
- next safe frontier is MS11 Snapshot 08 authorization gate if accepted.

Fail criteria:

- any mandatory fixture is missing;
- any fixture verdict is `UNEXPECTEDLY_ACCEPTED`;
- rejection reasons are generic and not tied to the actual file;
- the artifact claims Snapshot 08 authorization, BGS benchmark success, or product capability;
- the artifact treats local BGS success as a substitute for the unseen-paper benchmark.

Regression fixtures required:

```text
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex
```

MCP/tool usage expected: local static file inspection and Claude review only; no pydsge, Dynare,
OccBin, clone/install, posterior, likelihood, MCMC/HMC, or long compute.

## Result

Verdict:

```text
PASS_PENDING_REVIEW
```

Repeated behavioral failure count: 0

Repair action: run `ai_postdoc_regression_fixture_review`; if rejected, patch the named fixture
evidence, verdict, boundary, or prompt gap and rerun within the five-round MS10 budget.

Proceed to next step?

```text
no
```
