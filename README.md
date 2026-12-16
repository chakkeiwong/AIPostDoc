# AIPostDoc

A postdoctoral assistant for research. This repository contains AI Junior PI, the paper replication controller, scholarly authoring tools and the research records used to develop them.

## Start from the checkout

Use Python 3.10 or later. Run these commands at the repository root so the controllers can read the versioned research material.

```bash
python3 -m pip install -e '.[test]'
aipostdoc ai-junior-pi mission-control
aipostdoc audit-replicate --help
python3 -m aipostdoc.scholarly_harness.cli --help
```

With dependencies already available, use `PYTHONPATH=src python3 -m aipostdoc.cli` in place of `aipostdoc`. The research corpus lives in the checkout. Use the root of a matching checkout for document-backed commands from an installed wheel.

## Try a small research task

The [reuse program](docs/plans/aipostdoc_reuse_master_2026-12-15.md) brings
together the survey and small tests. Start with [four paper claims](tests/project_benchmark/README.md#separate-finding-evidence-from-using-it)
to see what happens when an answer has only a search result, the output of
three research tools, or the relevant passage from the paper.

The [seven-pair test bank](tests/reuse/README.md) compares existing retrieval and scoring tools on the same questions. The [extended survey](docs/AIpostdoc/literature/ai_research_evaluation_2026_12_14/extension/README.md) explains which other tools to try when a comparison fails and which papers remain unread.

The [real-project benchmark program](docs/plans/aipostdoc_real_project_benchmark_2026-12-16.md) starts a source-pinned development bank across AIPostDoc, BayesFilter, DynareMCP, and ResearchAssistant. Its tasks are not held out and do not measure overall product readiness.

Start with the [ten-page guide to research judgment tests](docs/AIpostdoc/proposal/ai_junior_pi_reuse_guide.pdf). Pages 6–7 show how to run a small case and what the combined tools missed. The [revised working proposal](docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v1.pdf) and [survey notes](docs/AIpostdoc/literature/ai_research_evaluation_2026_12_14/technical_notes.md) give the evidence behind the reuse recommendations.

Run the [six short questions and one editing regression](tests/small/README.md) offline from this checkout.

```bash
CUDA_VISIBLE_DEVICES=-1 python3 -B -m pytest -q tests/small
```

The default run replays example answers. To check a fresh response, give an assistant only [questions.json](tests/small/questions.json) and follow the guide. The tests check decisions and numbers. Read the submitted paragraphs separately to judge their reasoning.

## Workflows

The [product diagnosis](docs/AIpostdoc/results/aipostdoc_product_diagnosis_2026-12-14.md) records the earlier proposal repair failure, the survey decision and the limits of the replication workflow. The current proposal summary shows each applied edit and leaves resolution of the objection unverified.

- [AI Junior PI mission](docs/AIpostdoc/mission_control.md) and [live state](docs/AIpostdoc/mission_control_state.json)
- [Paper replication and audit](docs/AIpostdoc/audit_replicate_controller/final_product_usage.md)
- [Scholarly authoring](docs/AIpostdoc/scholarly_readability_mission_control.md)
- [Literature](docs/AIpostdoc/literature/), [BGS case study](docs/FullRealLifeCaseStudy/README.md) and [BGS monograph](docs/AIpostdoc/finalBGS/README.md)

Run the maintained tests with `CUDA_VISIBLE_DEVICES=-1 python3 -B -m pytest -q`. MathDevMCP integration tests use the sibling checkout or `DYNAREMCP_MATHDEV_ROOT`. The optional surface audit uses `DYNAREMCP_SURFACE_AUDIT_SCRIPT`.

## Repository history

The maintained Python package is `aipostdoc`. The source-only files and relative links under `src/dynaremcp` support historical replays with frozen source paths. The AIPostDoc wheel installs only `aipostdoc`. For old command examples use `aipostdoc audit-replicate` or `aipostdoc ai-junior-pi`.

Dynare model construction, execution and MCP tools live in [DynareMCP](https://github.com/chakkeiwong/DynareMCP). The [separation program](docs/plans/repository_separation_master_program_2026-12-13.md) identifies the source commit and per-file inventory.
