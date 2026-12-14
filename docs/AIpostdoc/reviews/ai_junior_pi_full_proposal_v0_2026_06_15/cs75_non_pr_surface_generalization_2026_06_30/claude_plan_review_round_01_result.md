# CS75 Claude Plan Review Round 01 Result

Date: 2026-06-30

Command:

```text
timeout 300 bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh --cwd /home/chakwong/python/DynareMCP --name cs75-plan-review-r1 --model sonnet --effort medium "Read and follow docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs75_non_pr_surface_generalization_2026_06_30/claude_plan_review_prompt_round_01.md exactly. Do not edit files."
```

Result:

```text
VERDICT: REVISE
```

Material findings:

- The selected BP/PF/RR slice is too narrow for any broad non-PR generalization claim.
- The plan needs an explicit legacy PR-01 regression gate, not only a general statement that old tests remain
  passing.
- Live-surface smoke must be labeled as a surface sanity check near the result, not promoted to robustness.
- Every scored datum needs field-level captured-output provenance.
- The non-PR human-decision oracle/rubric must be externalized rather than circularly inferred from scorer logic.
- Optional Claude worker smoke must be explicitly non-blocking/corroborative if Codex-only passage is sufficient.
- Surface-wrapper mismatch must be distinguished from scorer failure.
- CS75 must not claim that BP/PF/RR establish the complete ontology for future non-PR families.

Repairs applied:

- Patched the master program, visible runbook, ledger, and material subplans to narrow scope to BP/PF/RR, require
  explicit legacy PR-01 regression, require field-level provenance, externalize human-oracle labels, and make
  optional Claude worker smoke corroborative only.

Non-claims:

- Claude did not authorize execution, product/runtime work, raw API work, scorer changes, broad benchmark claims,
  product capability, funding readiness, implementation readiness, or scientific claims.
