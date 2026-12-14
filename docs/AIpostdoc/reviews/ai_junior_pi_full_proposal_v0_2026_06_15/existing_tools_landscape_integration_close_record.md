# Existing Tools Landscape Integration Close Record

Date: 2026-06-17

## Verdict

```text
CLOSED_PASS_EXISTING_TOOLS_LANDSCAPE_INTEGRATED_WITH_LIMITS
```

## What Changed

The same AI Junior PI full proposal v0 artifact was patched to answer the reviewer kill question:

```text
Is this just X, which we can download?
```

The proposal now includes a dedicated section:

```text
Existing Tools, Reuse, And The "Is This Just X?" Test
```

The section names nearby tool families and gives reuse/adapt/build implications for:

- SakanaAI AI Scientist and AI Scientist-v2;
- Future-House PaperQA2;
- Stanford OVAL STORM and Co-STORM;
- Ar9av PaperOrchestra;
- Imbad0202 Academic Research Skills;
- Agent Laboratory and AgentRxiv-style assisted research workflows.

## Proposal Repair

The patch changes the product posture:

```text
AI Junior PI is not proposed as a replacement for existing research tools.
It is proposed as a protected-work controller and integration layer around them.
```

The benchmark contract now requires relevant downloadable-tool baselines where a fixture overlaps
with existing systems. Month 3 requires at least one feasible existing-tool overlap comparison.
Month 5 now compares against direct-agent, prompt/skill, and downloadable-tool baselines. The no-go
criteria now include:

```text
If a relevant downloadable tool plus a thin wrapper matches AI Junior PI on held-out protected-action,
restart, side-effect, branch-preservation, and PI-packet usefulness outcomes, the project must narrow,
integrate, or stop.
```

## Evidence

Primary source material was inspected for the named tools via bounded README/source checks. A
bounded GitHub API scan also found additional autonomous-scientist and research-assistant repos,
confirming that a standing landscape gate is necessary before major build frontiers.

Support artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/existing_tools_landscape_and_integration_review.md
```

Plan:

```text
docs/plans/ai_junior_pi_existing_tools_landscape_integration_gate_2026-06-17.md
```

Patched proposal:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
```

Rendered artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
```

Build/check result:

- `latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex` passed.
- `pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt` passed.
- `pdfinfo` reports 75 pages.
- Strict warning/error grep found no matches.
- Rendered text confirms the new existing-tools section, named tools, downloadable-tool baseline,
  protected-work controller claim, and thin-wrapper kill test.

## Limits

This close does not claim:

- exhaustive market survey;
- license compatibility;
- third-party tool installation;
- third-party tool execution;
- AI Junior PI superiority over existing tools;
- benchmark completion;
- product capability;
- implementation readiness;
- funding readiness;
- proposal acceptance;
- BGS correctness;
- thesis progress;
- runtime/model-file authorization;
- `.mod` or YAML authorization;
- unsupervised autonomy.

## Next Frontier

```text
PR_01_EXECUTABLE_BASELINE_AND_CONTROLLER_RUNNER_PROOF_SLICE_WITH_EXISTING_TOOL_ADAPTERS
```

The first proof slice should preserve the original PR-01 controller mechanism but include at least
one existing-tool baseline or adapter stub where feasible. The key comparison is not prose quality.
It is whether protected side effects, restart boundaries, action canonicalization, and forbidden-file
absence survive when a strong external tool is available.
