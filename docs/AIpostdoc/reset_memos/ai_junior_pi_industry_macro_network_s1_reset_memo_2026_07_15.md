# AI Junior PI Industry DSGE Literature-First Reset

Date: 2026-07-15

Status: `LITERATURE_FIRST_NO_BUILD_GATE_ACTIVE`

## Mission

Understand industrial responses in DSGE-type frameworks, integrate the theory
and empirical evidence, and only then choose a research question and canonical
benchmark.

The active plan is:

`docs/plans/industry_dsge_problem_understanding_and_literature_program_2026_07_15.md`

The active corpus is:

`docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/`

## Why The Lane Was Reset

The previous lane correctly implemented a narrow three-industry production-
network toy model, but it began building after technically reading only three
real-network sources. That was insufficient for an industry-DSGE research
program. The error cost is architectural lock-in: a convenient equation can
silently choose the shock, mechanism, data, benchmark, and claimed contribution
before the field's alternatives are understood.

The BGS foundation workflow provides the right scholarly ordering: durable
sources, citation closure, technical reading, integrated synthesis, research-
gap decision, then benchmark reconstruction. This lane adopts that ordering but
uses one live plan and one integrated corpus rather than reproducing BGS's later
administrative artifact proliferation.

## Historical S1 Disposition

The prior corpus is preserved at:

`docs/AIpostdoc/literature/industry_macro_network_foundation_corpus_2026_07_15/`

Its code, tests, matrix convention, and deterministic results remain valid at
toy real-network scope. Its status is:

`historical_exploratory_real_network_mechanism_evidence`

It is not a DSGE foundation. FSW is not selected as the broader DSGE benchmark.
Immediate BEA calibration is revoked as the next frontier.

## Audit Finding

Missing before any build:

- DSGE-specific durable corpus and bounded citation closure;
- technical notes for multisector nominal-rigidity and network-NK models;
- real-adjustment, capital, labor, fiscal, energy, financial, and trade triage;
- empirical industry-response and shock-identification survey;
- model-family, assumption, equation, data, and code comparisons;
- reader-facing integrated literature survey;
- research-gap and candidate-question map;
- PI choice of research question;
- downstream canonical benchmark choice.

The detailed audit is:

`docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/09_reviews/preliterature_gap_audit.md`

## Active Sequence

```text
L0 problem formulation
-> L1 durable corpus and citation closure
-> L2 PI-style technical reading
-> L3 integrated literature survey
-> L4 research-gap map and PI question decision
-> L5 benchmark selection
-> only then a separate derivation/build program
```

## Current Frontier

Execute L0 and L1. The initial problem map exists as a draft. Retrieve the
anchor papers, appendices, and official/author code; build row-level citation
closure; and determine the active technical reading set.

## Hard Stop

Until L0-L4 pass and the PI chooses the question, do not create or modify a
DSGE/Dynare model, calibrate industry data, simulate, estimate, select a primary
benchmark, or claim novelty. Source retrieval, static code inspection,
technical reading, and synthesis are authorized.

No product-security or Phase 5 work belongs in this lane.
