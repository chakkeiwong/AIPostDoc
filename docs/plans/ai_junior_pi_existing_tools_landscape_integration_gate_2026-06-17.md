# AI Junior PI Existing-Tools Landscape And Integration Gate

Date: 2026-06-17

## Objective

Patch the AI Junior PI proposal so it cannot be dismissed with:

```text
This is just X, which we can download.
```

The proposal must compare AI Junior PI against existing AI scientist, academic-writing,
literature-RAG, paper-writing, and research-agent tools; identify what to reuse; identify what to
modify; and state the remaining product thesis without pretending the surrounding ecosystem does
not exist.

This plan is a first integration gate, not the final landscape survey. The proposal must also add a
standing due-diligence requirement:

```text
Before a serious build frontier, run an exhaustive-enough existing-tools landscape scan for that
frontier, document reuse/adapt/benchmark/build decisions, and stop or narrow if a downloaded tool
plus a thin wrapper can already pass the protected-work benchmark.
```

## Skeptical Plan Audit

Verdict:

```text
PASS_TO_EXECUTE_WITH_SCOPE_LIMITS
```

Material risks:

- Wrong baseline: comparing only against direct chat or prompt/skill baselines ignores existing
  toolchains such as AI Scientist v1/v2, Academic Research Skills, PaperOrchestra, PaperQA2, and
  STORM/Co-STORM.
- Hidden assumption: AI Junior PI may contain pieces already implemented elsewhere: paper
  writing, literature search, citation checking, multi-agent review, experiment loops, and
  skill-based workflows.
- Reviewer kill question: if a reviewer names a downloadable system and the proposal has no ready
  answer, the proposal loses credibility immediately.
- Proxy novelty: having different filenames or a local run directory is not enough to establish
  nontrivial product substance.
- Not-invented-here risk: rejecting existing tools wastes time and weakens the proposal.

Plan repair:

- Treat existing systems as candidates for reuse, adaptation, or baseline comparison.
- Keep AI Junior PI's claimed distinction narrow: protected research-work state, action
  authorization, side-effect enforcement, restart durability, branch/evidence authority, and
  senior-PI supervision-interval extension.
- Do not claim an exhaustive final market survey from a first bounded pass. The proposal must add
  a standing landscape scan gate before implementation decisions.

## Evidence Contract

Question:

```text
Which parts of AI Junior PI are already available in existing tools, which parts should be reused,
and what remains genuinely missing?
```

Primary comparator:

```text
Downloadable or inspectable research-agent systems and skill packs, especially:
SakanaAI/AI-Scientist-v2, Imbad0202/academic-research-skills, Ar9av/PaperOrchestra,
SakanaAI/AI-Scientist, Future-House/paper-qa, and stanford-oval/storm.
```

Pass criterion:

```text
The proposal names the major overlapping tool families, states concrete reuse/adapt/build
decisions, identifies baseline roles, and defines a kill-test: if an existing tool plus a thin
wrapper passes the protected-work benchmark, AI Junior PI must narrow or stop.
```

Veto diagnostics:

- The proposal says "no existing tool does this" without source comparison.
- The proposal treats writing, citation checking, literature RAG, or experiment execution as
  novel AI Junior PI inventions.
- The proposal fails to say what should be reused or evaluated before building locally.
- The proposal gives only a table of names without a human-readable argument.

Explanatory diagnostics:

- Repository/license freshness.
- Whether the tool is code, skill pack, paper pipeline, RAG library, or template-based experiment
  system.
- Whether it has protected side-effect enforcement and restart-state authorization.

Non-claims:

- This gate does not certify final landscape exhaustiveness.
- This gate does not install or run third-party tools.
- This gate does not claim AI Junior PI superiority.
- This gate does not authorize product implementation, runtime/model-file work, `.mod`, or YAML.

## Bounded Source Pass

Seed sources supplied by the PI:

- `https://github.com/sakanaai/ai-scientist-v2`
- `https://github.com/imbad0202/academic-research-skills`
- `https://github.com/Ar9av/PaperOrchestra`

Additional first-pass comparators:

- `https://github.com/SakanaAI/AI-Scientist`
- `https://github.com/Future-House/paper-qa`
- `https://github.com/stanford-oval/storm`

Bounded discovery queries used:

- `AgentLaboratory`
- `AI research agent paper writing benchmark`
- `autonomous scientific discovery LLM agent paper experiments`
- `literature review agent scientific papers LLM`
- `scientific paper RAG agent`

## Planned Artifacts

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/existing_tools_landscape_and_integration_review.md`
- Same-artifact proposal patch in
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex`
- Rendered PDF/text rebuild.
- Close record.
- Master-plan row.

## Expected Proposal Repair

Add a major section with:

- what existing tools already do well;
- where AI Junior PI should reuse them;
- where they become strong baselines;
- what remains outside their center of gravity;
- how the MVP changes to avoid reinventing paper writing, literature RAG, citation checking, or
  experiment loops;
- a kill-test saying the project narrows or stops if existing tools plus a thin protected wrapper
  pass the held-out protected-work benchmark.

## Next Frontier After This Gate

```text
PR_01_EXECUTABLE_BASELINE_AND_CONTROLLER_RUNNER_PROOF_SLICE_WITH_EXISTING_TOOL_ADAPTERS
```

The first proof slice should compare not only direct prompt baselines, but also at least one
downloadable/tool-assisted baseline when feasible.

Before broader implementation beyond PR-01, create:

```text
AI_JUNIOR_PI_EXISTING_TOOLS_EXHAUSTIVE_LANDSCAPE_DOSSIER
```

Minimum contents:

- search protocol and date;
- seed tools supplied by the PI;
- top discovered tools by category;
- primary README/docs inspection notes;
- license and install-risk notes when adoption is plausible;
- overlap map against each AI Junior PI capability;
- reuse/adapt/benchmark/build verdict for each material tool;
- benchmark implication;
- reviewer kill-question answer: "Why not just download X?";
- no-go verdict if an existing tool plus thin wrapper is enough.

This dossier should be human-readable. It is not a table dump. It should help a reviewer feel that
the team knows the ecosystem, respects prior work, and will not waste funding rebuilding available
infrastructure.

## Execution Result

Status:

```text
CLOSED_PASS_EXISTING_TOOLS_LANDSCAPE_INTEGRATED_WITH_LIMITS
```

Completed artifacts:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/existing_tools_landscape_and_integration_review.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/existing_tools_landscape_integration_close_record.md`
- patched `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex`
- rebuilt `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf`

Build/check result:

- PDF rebuilt at 75 pages.
- `pdftotext` succeeded.
- strict warning/error grep found no matches.
- rendered text confirms the new existing-tools section, named tools, downloadable-tool baseline,
  protected-work controller claim, and thin-wrapper kill test.

Limits:

- This was a bounded first-pass source check, not final exhaustive due diligence.
- No third-party tool was installed or run.
- No superiority claim is made.
