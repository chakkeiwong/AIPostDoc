# Round 01 Claude Plan Review

Date: 2026-05-19
Target class: `revision_plan_governance`
Reviewed file: `docs/plans/dynaremcp_bgs_substantive_work_budget_revision_plan_2026-05-19.md`
Reviewer command: `claude -p --model claude-opus-4-7 --effort max '<review prompt>'`

## Verdict

REJECT

## Findings

Claude found that the plan's core direction was correct but still left certification loopholes:

1. The plan did not require an explicit anti-substitution clause saying elapsed wall-clock time
   alone cannot certify serious-run budget expenditure.
2. Stop-certificate demotion language named the labels but did not require deterministic demotion
   when operation evidence is thin or atomized.
3. Phase 10 patch instructions needed a hard gate against unsupported thesis-useful chapter claims.
4. Ledger/manifest conformance needed to be necessary but insufficient; failure on
   `research_depth_and_duration` or `postdoc_substance` must reject serious-run completion.
5. Honest artifact labeling or honest stop labeling needed to be explicitly barred from certifying
   sustained research depth.

## Required Patch

Patch the plan so every positive signal has a paired "insufficient on its own" clause:

- tick rows are insufficient alone;
- elapsed wall-clock time is insufficient alone;
- ledger/manifest conformance is insufficient alone;
- honest labels are insufficient alone;
- thin or atomized operation evidence forces demotion to `atomized_packet_batch`,
  `substance_shortfall`, or `budget_not_honestly_spent`.
