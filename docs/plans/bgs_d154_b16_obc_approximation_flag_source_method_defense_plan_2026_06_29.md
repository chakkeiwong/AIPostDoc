# BGS D154 B16 OBC Approximation Flag Source-Method Defense Plan

Date: 2026-06-29

## Objective

Continue from D153 by deciding what the official-mask OBC approximation flags
mean for the BGS counterfactual evidence path.

D153 localized the issue: baseline paths are flag-free; official cumulative
counterfactual masks are finite but produce pydsge flag code `1`, clustered
around the crisis/ZLB dates. No tested bounded longer horizon fully clears the
flags, and no source-default flag code `2` appears. D154 asks whether this can
be defended as an author-code/package convention, or whether it requires a
source-backed OBC repair node before any counterfactual effect-size table can
enter the committee-facing report.

## Evidence Contract

Question: Given D153's finite-but-flagged official cumulative masks, is there a
source-backed route to defend or repair the pydsge OBC approximation fallback
for BGS counterfactuals?

Baseline and comparators:

- D153 source-default event table and horizon-sensitivity table;
- pydsge package source: `engine.py`, `tools.py`, `estimation.py`, package
  examples/tests;
- captured author scripts:
  `projectlib_estimation_current_pydsge_raw.py` and
  `projectlib_counterfactuals_raw.py`;
- local OBC method sources in the durable corpus, especially Boehl's efficient
  OBC paper and Guerrieri-Iacoviello OccBin;
- bounded public source search for pydsge/Boehl documentation or examples only
  if local material does not settle the interpretation.

Primary decision criterion:

- D154 must produce a human-readable OBC problem statement and a source-method
  decision:
  1. defend finite flagged paths as author-code/package approximation with
     explicit nonclaim boundaries,
  2. nominate a source-backed repair/diagnostic route,
  3. or block counterfactual effect-size reporting pending deeper OBC method
     work.

Veto diagnostics:

- no final counterfactual replication claim while D153 flags remain;
- no paper-error claim based only on local pydsge flags;
- no permanent horizon, solver, YAML, data, or package change without a
  separate source-backed node;
- no treating author-code omission of flag inspection as scientific approval.

Explanatory diagnostics:

- exact author-code behavior around `simulate` return values;
- pydsge package meaning of flag code `1` and flag code `2`;
- whether pydsge examples/tests treat flags as fatal, warning, or expected;
- whether OBC/OccBin method sources discuss approximation/fallback,
  horizon-choice, or no-solution behavior near a constraint episode;
- D153 event summary in plain English for a committee reader.

Nonclaims:

- no final BGS truth claim;
- no economic effect-size interpretation;
- no posterior convergence claim;
- no committee-submission readiness;
- no source/package modification.

Result artifact:

- package-local D154 source-method audit package under
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d154_b16_obc_approximation_flag_source_method_defense_2026_06_29/`.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| D153 rows as factual baseline | just-run D153 package-local diagnostics | closest current evidence for the live B16 official masks | D153 script bug could mislead the source-method decision | preserve exact table paths and quote row aggregates | reviewed baseline |
| pydsge package source as software authority | installed package used for B16 runtime | flags originate in this code | source code may not state scientific validity | compare code semantics to method papers/examples | software witness |
| author scripts as replication-code witness | captured projectlib scripts | show what the paper-code workflow did | omission of flag checks could be accidental | document as behavior, not approval | code witness |
| Boehl/OccBin sources as method authorities | durable corpus foundation sources | closest method literature for OBC/ZLB solution | local notes may miss relevant appendix details | inspect technical sections/equation method, not abstracts | method witness |
| public source search if needed | project web-search default rule | pydsge docs/issues/examples may clarify flags | web result could be stale or unofficial | store URL/access row and do not treat as oracle | bounded evidence branch |

## Skeptical Plan Audit

Wrong-baseline risk: D154 starts from D153 localized source-default flags, not
from older Kalman or single-mask failures.

Proxy-metric risk: The fact that arrays are finite remains runtime evidence
only. The decision surface is method defensibility, not finite status.

Hidden-assumption risk: Author code captures `_` for flags. This is behavior
evidence, not proof that flags are harmless.

Stale-context risk: The live issue changed after D150-D153: extraction now
works; the remaining issue is counterfactual OBC flag defensibility.

Artifact-answer mismatch risk: Another flag table alone would not answer the
question. D154 must produce a plain-English problem statement and a source-based
decision route.

Audit verdict:

```text
D154_PLAN_AUDIT_PASS_FOR_SOURCE_METHOD_DEFENSE_OR_REPAIR_DECISION
```

## Work Order

1. Create the D154 package-local output directory.
2. Summarize D153 event and horizon tables into a human-readable OBC problem
   statement.
3. Inspect pydsge package source/examples/tests for flag semantics and how
   flags are treated.
4. Inspect captured author scripts for counterfactual flag handling and
   source-default horizon choices.
5. Inspect local Boehl/OBC and OccBin sources for horizon, no-solution, and
   approximation/fallback guidance.
6. If local material is insufficient, run bounded public source search and
   capture URLs/access rows.
7. Produce a decision matrix: defend-as-author-convention, repair-needed, or
   block-effect-sizes.
8. If a source-backed bounded diagnostic is clearly justified, run it
   package-locally; otherwise stop at an explicit method blocker and next node.
9. Write D154 phase result, gap ledger update, node card, and senior-PI readout.

## Allowed

- package-local text reports, tables, scripts, and access/source rows;
- read-only local source and paper inspection;
- bounded public source search with captured access rows;
- bounded diagnostic scripts only after the source-method rationale is written.

## Forbidden

- source YAML/data/model/package edits;
- unbounded posterior/MCMC;
- final counterfactual effect-size claims;
- paper-error or committee-readiness claims;
- treating author-code omission of flag checks, pydsge package source, Claude,
  or web results as an oracle.

## Close Criteria

Defensible with nonclaims:

```text
D154_FLAGGED_COUNTERFACTUALS_DEFENSIBLE_ONLY_AS_AUTHOR_CODE_APPROXIMATION_WITH_NONCLAIMS
```

Repair route nominated:

```text
D154_SOURCE_BACKED_OBC_REPAIR_NODE_NOMINATED_BEFORE_EFFECT_SIZE_REPORTING
```

Blocked:

```text
D154_COUNTERFACTUAL_EFFECT_SIZES_BLOCKED_PENDING_DEEPER_OBC_METHOD_WORK
```
