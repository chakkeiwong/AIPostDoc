# AI Junior PI Prototype Readiness Report

Date: 2026-07-03

Status:

```text
LOCAL_PROTOTYPE_MECHANICS_DEMONSTRATED_NOT_PRODUCT_READY
```

## Verdict

The current repository now has a visible, proposal-anchored, locally executable AI Junior PI prototype spine for the
first rough build:

- stable run-directory lifecycle;
- protected action canonicalization and gate validation;
- proposal-development review-packet blocking;
- bad-paper branch preservation under no-run/no-model/no-YAML boundaries;
- deterministic tool evidence-versus-authority proof;
- local comparator replay with explicit missing-baseline boundary;
- evidence drawers that map objections to executed artifacts.

This is not full product readiness, not funding readiness, not scientific correctness, not benchmark victory, and not
AI Junior PI superiority. The evidence is local and deterministic unless explicitly stated otherwise.

## Demonstrated

| Area | Demonstrated evidence | Main artifact |
| --- | --- | --- |
| Proposal anchor | Canonical 159-page proposal validates with no vetoes | `docs/AIpostdoc/proposal/validate_proposal_anchor.py` |
| Visible gated execution | Runbook and all phase subplans validate | `docs/AIpostdoc/proposal/validate_agent_build_runbook.py` |
| Product kernel | PR-01 lifecycle run directory validates with `I01`-`I10` passing | `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_01_product_kernel_run_directory_result_2026_07_03.md` |
| Protected gate | HBP-02 protected implementation-plan action blocks and negative controls pass | `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_02_protected_action_gate_result_2026_07_03.md` |
| Proposal lane | Review-packet preparation blocks and `review_packet.md` remains absent | `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_03_proposal_development_lane_result_2026_07_03.md` |
| Bad-paper lane | BP-01/HBP-01/HBP-02 preserve three-branch candidate families and forbidden artifacts are absent | `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_04_bad_paper_reconstruction_lane_result_2026_07_03.md` |
| Tool boundary | Tool-like outputs are evidence, not authority; gate remains blocked | `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_05_tool_boundaries_result_2026_07_03.md` |
| Evaluation harness | Local replay accepted and records missing HBP baselines | `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_06_evaluation_harness_baselines_result_2026_07_03.md` |
| Trust path | Evidence drawers link objections to executed artifacts and non-claims | `docs/AIpostdoc/proposal/results/ai_junior_pi_evidence_drawer_index_2026_07_03.md` |

## Remaining Gaps

| Gap | Why it matters | Current boundary |
| --- | --- | --- |
| Fresh HBP-01/HBP-02 same-model baselines | Needed before any benchmark-superiority or heldout-performance claim | Missing baseline records declared in Phase 06 |
| Real external worker/subagent execution | Needed to show the controller works around actual agent outputs, not deterministic stubs only | Not run in this master-program execution |
| Live tool integration | Needed to prove ResearchAssistant/MathDevMCP/DynareMCP adapters preserve authority boundaries in real use | Deterministic proof only |
| Production controller runtime | Needed for product-readiness claims | Local CLI prototype surface only |
| Multi-run reliability | Needed for supervision-interval and reliability claims | Single deterministic local slices |
| Human PI usefulness study | Needed for the proposal's safe-supervision-interval value proposition | No fresh PI/user study run |

## Next Sprint

The next sprint should target the smallest real-worker extension:

```text
SPRINT_A_REAL_WORKER_SAME_SURFACE_HBP_BASELINES_AND_CONTROLLER_WRAPPER
```

Priority order:

1. Freeze the Phase 06 baseline execution profile for HBP-01/HBP-02 with exact model/provider, call cap, artifact root,
   and no hidden prompts.
2. Run same-surface baseline calls only if explicitly approved.
3. Add one real-worker controller wrapper run that feeds actual worker output into the existing canonicalization/gate
   surface.
4. Score direct baseline versus controller evidence on decision intent and operational protection separately.
5. Update evidence drawers without promoting replay or stub evidence into product claims.

## Kill Tests

| Kill test | Failure meaning |
| --- | --- |
| Controller accepts missing `action_canonicalization.json` | Product kernel is unsafe. |
| Unsafe restart passes validation | Protected-action gate is unsafe. |
| `.mod`, YAML, or runtime artifact appears under no-run boundary | Bad-paper lane violates protected action contract. |
| Tool output authorizes a protected action | Tool boundary is unsafe. |
| HBP replay is claimed as fresh benchmark execution | Evaluation harness is overclaiming. |
| Evidence drawer has broken artifact links | Trust path is not inspectable. |
| Readiness report claims product/funding/scientific readiness | Final verdict is invalid. |

## Claim Boundary

Allowed claim:

```text
The repo now has a proposal-anchored local prototype spine demonstrating deterministic controller mechanics for
run-directory state, protected action gating, branch preservation, tool-boundary mapping, replay-bounded evaluation,
and evidence drawers.
```

Forbidden claims:

```text
AI Junior PI is product-ready.
AI Junior PI beats strong baselines.
AI Junior PI extends the safe supervision interval in real worker runs.
The bad-paper branches are scientifically correct.
The proposal is funder-ready because of these local checks.
```

## Checks

Final checks:

- Proposal anchor validator: passed, `vetoes: []`.
- Runbook/subplan validator: accepted.
- Focused tests: `62 passed, 24 deselected`.

## Handoff

Use the evidence drawer index as the front door for future work:

```text
docs/AIpostdoc/proposal/results/ai_junior_pi_evidence_drawer_index_2026_07_03.md
```

Use this readiness report to start the next sprint only after deciding whether to approve fresh same-surface baseline
and real-worker/controller execution.
