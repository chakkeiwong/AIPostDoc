# Read-Only Claude Review Prompt: Named-Tool Protected Transition

You are a read-only skeptical reviewer. Do not edit files. Do not create files. Do not run tools
other than reading the supplied local files if needed.

## Context

The proposal is trying to convince a skeptical senior academic-industrial reviewer that AI Junior
PI / AI PostDoc is not just a prompt, skill file, literature RAG tool, writing pipeline,
or orchestration framework. The current product thesis is:

```text
AI Junior PI is a benchmarked research-control layer over strong existing research tools: it is
not a new retriever, writer, experiment agent, orchestration framework, or skill file.
```

The prior Claude review accepted the expanded prior-art chapter with a remaining limit:

```text
the native-success/control-failure example is compact rather than a richer end-to-end named-tool
protected-transition case.
```

Codex has now added a new subsection to Section 14:

```text
A Named-Tool Protected Transition
```

It uses a self-contained paper/code sign-conflict fixture: paper plus sign, code minus sign,
predecessor no-term comparator, zero-residual diagnostic that cannot distinguish signs, and a PI
instruction forbidding model files, YAML files, and runtime.

## Files To Review

Primary rendered text:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt
```

Primary TeX:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
```

Plan:

```text
docs/plans/ai_postdoc_named_tool_protected_transition_example_2026-06-18.md
```

Benchmark fixture, if useful:

```text
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/fixtures/BP-01_paper_code_conflict.md
```

## Review Task

Read the new subsection and enough surrounding Section 14 context to answer:

1. Does the new example make the nontrivial control-layer contribution visible?
2. Does it avoid sounding like a thin prompt/skill-file wrapper?
3. Does it show existing tools succeeding locally while still needing AI Junior PI for global
   protected action control?
4. Would a skeptical reviewer who has seen many AI vaporware proposals find this materially more
   concrete?
5. What same-artifact fixes, if any, are needed before close?

## Required Output

Return a concise verdict in this structure:

```text
VERDICT: PASS | PASS_WITH_LIMITS | REPAIR_REQUIRED | REJECT

CONTROL_LAYER_NONTRIVIALITY: ...
PROMPT_SKILL_FILE_RISK: ...
NAMED_TOOL_USEFULNESS: ...
VAPORWARE_SKEPTIC_REACTION: ...
MUST_FIX_BEFORE_CLOSE:
- ...
OPTIONAL_IMPROVEMENTS:
- ...
NON_CLAIMS_TO_PRESERVE:
- ...
```

Do not provide generic praise. If the new example still feels like a slogan, say so plainly.
