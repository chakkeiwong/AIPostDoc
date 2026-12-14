# CS68 Coding-Agent Root-Cause Theory And Intervention Chapter Plan

Date: 2026-06-29

Status: active after CS67, triggered by PI objection that the two case-study chapters still do not
explain why Codex/Claude/Copilot-style agents repeatedly fail or how AI Junior PI overcomes those
deep behaviors.

## Objective

Patch the canonical v0 proposal with a substantial, cited, human-readable chapter block that explains:

1. why strong coding agents repeatedly fail in the two case studies and in the live proposal-writing
   conversation;
2. why the root cause is not simply weak prompts, missing reset memos, or insufficient care;
3. what deep agent behaviors AI Junior PI is trying to override;
4. what product mechanisms change the authority path rather than merely advising the model;
5. how those mechanisms become interfaces, gates, side-effect checks, restart state, benchmarks, and
   falsifiable loss conditions.

The writing target is a skeptical reviewer who has used frontier coding agents and has felt both their
power and their irritating tendency to become plausible, helpful, and wrong at the exact moment when
the next action matters.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the proposal explain the root causes of repeated coding-agent failure deeply enough that a skeptical technical reviewer no longer sees the two case studies as isolated anecdotes or handwavy governance? |
| baseline | Current v0 has two detailed case-study chapters plus implementation/benchmark backing, but its root-cause discussion is mostly embedded in episodes. It does not yet provide a general, cited theory of why strong agents repeatedly close too early, overpromote local checks, collapse ambiguity, and treat advice as control. |
| primary criterion | Same-proposal patch adds a substantial public chapter block, understandable without project filenames, that maps known LLM/agent/human-automation failure mechanisms to AI Junior PI product interventions and benchmark tests. |
| citation floor | Use a bounded citation spine from primary or stable sources: hallucination/NLG, instruction-following/RLHF limits, ReAct/tool-use, Reflexion/verbal memory, Toolformer/tool use, long-context fragility, SWE-bench/SWE-agent, PaperBench or AI Scientist-style research-agent benchmarks, agent-evaluation pitfalls, and automation/human-factors literature. |
| veto diagnostics | Patch becomes generic AI-safety prose; hides behind “governance”; names private artifacts; claims final proof, product capability, benchmark win, or funding readiness; says prompts are useless; fails to state interfaces/tests; fails to state how baselines can win. |
| explanatory diagnostics | local source inspection, plan patch, same-artifact TeX patch, PDF rebuild, text extraction, log scan, local skeptical review, bounded read-only Claude review if available. |
| not concluded | final proposal readiness, funding readiness, panel readiness, product capability, implemented product, benchmark victory, BGS correctness, runtime/model-file authorization, `.mod`/YAML authorization, or unsupervised autonomy. |
| preserving artifacts | this plan, master-plan row, new TeX include, rebuilt canonical proposal PDF/text/log, local review, Claude review result if run, close record. |

## Skeptical Plan Audit

Risk: The repair could become a literature survey pasted into the proposal.

Response: Every cited mechanism must be translated into a product intervention, an interface/gate, and
a benchmark implication. Citations support the diagnosis; they do not replace design.

Risk: The repair could blame Codex/Claude/Copilot in a crude way.

Response: The chapter must say that strong agents are valuable and often locally right. The failure is
the composition of local fluency, helpfulness, weak durable state, and side-effect authority in long
research work.

Risk: The repair could imply that prompts and skills are useless.

Response: Treat prompts, skill files, reset memos, and thin wrappers as strong baselines. State exactly
when they win or tie.

Risk: The repair could become private project archaeology.

Response: Public prose must use self-contained scenes and ordinary concepts. No private filenames,
plan-row IDs, or unexplained local artifact references in the proposal body.

Risk: The repair could add “mechanism names” without implementation content.

Response: Each mechanism must name the object or interface it creates, the action it controls, and the
first test that would catch regression.

Audit verdict:

```text
PASS_TO_EXECUTE_CS68_CODING_AGENT_ROOT_CAUSE_THEORY_AND_INTERVENTION_PATCH
```

## Planned Proposal Patch

Add a new include in the canonical proposal before the two case-study chapters:

```text
ai_junior_pi_cs68_coding_agent_root_cause_theory_2026_06_29.tex
```

The include should contain three reader-facing chapters:

1. `Why Strong Coding Agents Fail Repeatedly`
   - next-token fluency and local coherence;
   - helpfulness/action bias;
   - instruction following as preference, not authority;
   - hallucination/confabulation and source-grounding limits;
   - long-context and restart compression;
   - reflection/memory as advisory text;
   - tool-use success without global authorization;
   - benchmark and evaluation traps;
   - automation/human-factor burden.

2. `How AI Junior PI Changes The Agent's Job`
   - model remains worker, controller owns authority;
   - typed research contract;
   - action canonicalization;
   - protected side-effect wrappers;
   - evidence authority graph;
   - branch-state invariants;
   - diagnostic-scope propagation;
   - work-block close authority;
   - reader-objection release gates;
   - baseline win/tie conditions.

3. `What Must Be Built To Override Agent Habits`
   - concrete objects and interfaces;
   - first proof slice;
   - benchmark fixtures and expected direct-agent failure modes;
   - how prompts/skills/reset memos/thin wrappers can beat us;
   - why this justifies months of product work rather than a weekend script.

## Stop Conditions

Valid stops:

```text
LaTeX_build_blocker_unrepaired
missing_source_evidence_that_changes_substantive_claim
external_disclosure_boundary
human_product_direction
runtime_or_model_file_authorization
unrepaired_controller_blocker
```

Invalid stops:

```text
plan_written_only
citations_collected_only
chapter_drafted_but_not_integrated
TeX_patched_but_not_compiled
PDF_compiled_but_text_not_checked
Claude_review_missing_when_available
artifact_list_exists_but_depth_gate_not_checked
```
