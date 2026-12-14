# Literature Evidence Notes For AI-PostDoc Design

Date: 2026-05-20

These notes support the AI-PostDoc design document. They are design citations, not evidence for
any BGS economic claim.

## Agentic Tool Use And Multi-Agent Workflows

- ReAct, arXiv:2210.03629, accessed 2026-05-20:
  `https://arxiv.org/abs/2210.03629`.
  Use: motivates interleaved reasoning, action, observation, and exception handling.
- Toolformer, arXiv:2302.04761, accessed 2026-05-20:
  `https://arxiv.org/abs/2302.04761`.
  Use: motivates explicit tool-call selection and API-use policies.
- AutoGen, arXiv:2308.08155, accessed 2026-05-20:
  `https://arxiv.org/abs/2308.08155`.
  Use: motivates role-separated multi-agent conversations and human-in-loop options.
- Tree of Thoughts, arXiv:2305.10601, accessed 2026-05-20:
  `https://arxiv.org/abs/2305.10601`.
  Use: motivates explicit branching and evaluation of candidate reasoning paths.
- Anthropic Model Context Protocol announcement/specification, accessed 2026-05-20:
  `https://www.anthropic.com/news/model-context-protocol`.
  Use: motivates a standardized tool context layer for MCP-based scientific assistants.

## Search And Scoring

- Auer, Cesa-Bianchi, and Fischer (2002), "Finite-time Analysis of the Multiarmed Bandit Problem."
  Use: motivates exploration bonuses and uncertainty-aware selection.
- Kocsis and Szepesvari (2006), "Bandit Based Monte-Carlo Planning."
  Use: motivates UCT-style scoring for tree search.
- Browne et al. (2012), "A Survey of Monte Carlo Tree Search Methods."
  Use: motivates MCTS terminology, selection/expansion/simulation/backpropagation discipline.

## Reproducible Scientific Workflows

- Knuth (1984), "Literate Programming."
  Use: motivates combining explanation and executable/provenance structure.
- Goecks, Nekrutenko, Taylor, and The Galaxy Team (2010), Genome Biology.
  Use: motivates accessible, reproducible, transparent computational research workflows.
- Koster and Rahmann (2012), Snakemake.
  Use: motivates workflow engines with explicit dependencies and reproducible outputs.
- Sandve et al. (2013), "Ten Simple Rules for Reproducible Computational Research."
  Use: motivates durable provenance, command records, and reproducible claims.

## Formal Methods And Proof Assistants

- de Moura et al. (2015), Lean theorem prover.
  Use: motivates machine-checkable proof artifacts where feasible.
- Nipkow, Paulson, and Wenzel (2002), Isabelle/HOL.
  Use: motivates structured proof assistants for higher-order logic.
- Bertot and Casteran (2004), Coq'Art.
  Use: motivates proof development and proof-carrying mathematical artifacts.

## AI For Science And Review

- Wang et al. (2023), "Scientific discovery in the age of artificial intelligence."
  Use: motivates AI as an accelerator for hypothesis generation, experiment design, and scientific
  infrastructure, while preserving rigorous validation.
- Guo et al. (2024), "A Survey on LLM-as-a-Judge."
  Use: motivates LLM review as a useful but fallible reviewer layer requiring target classes,
  rubric specificity, and non-transferability of acceptance.

## Design Implication

The AI-PostDoc should combine:

- agentic tool use;
- explicit frontier search;
- reproducible artifact ledgers;
- formal or semi-formal proof obligations;
- human and model critic review;
- periodic thesis-trajectory checkpoints that test the actual reader-facing objective.
