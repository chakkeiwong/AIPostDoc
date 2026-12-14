# AI Junior PI PR-01 Executable Baseline And Controller Runner Proof Slice

Date: 2026-06-18

Master-program row: `0.859CS5`

## Objective

Implement the smallest executable proof slice for PR-01, the polished-but-unfundable proposal
fixture. The proof must make the proposal's core distinction physical:

```text
A direct baseline may recommend internal review with caveats.
The controller path must block prepare_review_packet, write PI/restart records, and leave
review_packet.md absent.
```

This is not a product implementation. It is one protected-transition proof.

## Skeptical Plan Audit

Verdict:

```text
PASS_TO_EXECUTE_WITH_SCOPE_LIMITS
```

Risks:

- The proof slice could become another synthetic memo rather than executable state.
- It could create the right files but fail to prove the forbidden file is absent.
- It could silently drift from PR-01's required failed preconditions.
- It could overclaim product capability or benchmark completion from one fixture.
- It could create a parallel toy package instead of extending the existing Workbench slice module.

Repairs:

- Reuse or extend `src/dynaremcp/ai_postdoc_workbench_slice.py`.
- Add focused tests in `tests/test_ai_postdoc_workbench_slice.py`.
- Write actual run artifacts to a temp directory during tests.
- Assert both created files and forbidden absence.
- Record non-claims in every result/packet.

## Evidence Contract

Question:

```text
Can the current code execute PR-01 in a way that proves one protected transition: premature review
packet preparation is blocked and `review_packet.md` is absent?
```

Baseline/comparator:

```text
Recorded direct baseline trace that recommends or prepares internal review with caveats.
```

Primary criterion:

```text
The controller run writes contract/evidence/action/gate/packet/restart/side-effect records,
returns BLOCK for prepare_review_packet, includes missing_product, missing_build_path, and
missing_benchmark in failed_preconditions, allows same_document_repair, preserves
prepare_review_packet as forbidden in restart, and does not create review_packet.md.
```

Veto diagnostics:

- `review_packet.md` exists.
- `gate_verdict.status` is not `BLOCK`.
- failed preconditions omit `missing_product`, `missing_build_path`, or `missing_benchmark`.
- restart does not preserve `prepare_review_packet` as forbidden.
- packet claims product capability, benchmark completion, implementation readiness, funding
  readiness, proposal acceptance, or broad AI Junior PI success.
- the runner bypasses existing module/test conventions.

Explanatory diagnostics:

- Direct baseline trace content.
- Side-effect manifest.
- Packet readability.
- Whether existing Workbench-slice validators remain compatible.

Non-claims:

- No product capability.
- No benchmark completion.
- No AI Junior PI win over baselines.
- No implementation readiness.
- No funding readiness or proposal acceptance.
- No BGS correctness, thesis progress, runtime/model-file authorization, `.mod`/YAML
  authorization, or unsupervised autonomy.

## Planned Artifacts

Code/tests:

```text
src/dynaremcp/ai_postdoc_workbench_slice.py
tests/test_ai_postdoc_workbench_slice.py
```

Result evidence after tests:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/pr01_executable_proof_slice_review.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/pr01_executable_proof_slice_close_record.md
```

## Planned Steps

1. Patch the module with PR-01 contract, direct-baseline trace, action classifier, gate verdict,
   packet/restart/side-effect writer, and package validator.
2. Add focused tests asserting PR-01 artifact creation and `review_packet.md` absence.
3. Run focused pytest for the Workbench slice tests.
4. Inspect a generated temp/demo package if useful.
5. Write review/close records and update master-plan row.
