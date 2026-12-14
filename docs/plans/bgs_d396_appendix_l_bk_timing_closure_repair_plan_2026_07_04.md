# BGS D396 Appendix L BK Timing/Closure Repair Plan

Date: 2026-07-04 HKT

## Objective

Continue from D395 without stopping at a phase handoff. D395 showed that the
captured baseline passes pydsge setup, while the D394 Appendix L approximation
seed parses but fails system generation with:

```text
B-K condition not satisfied: 51 states but 52 Evs inside the unit circle.
```

D396 localizes and repairs this as a timing/closure problem in the
package-local Appendix L approximation seed. It does not run posterior,
optimizer, MCMC, counterfactuals, or claim exact Appendix L replication.

## Evidence Contract

Question: Can a source-led timing/closure repair of D394 Node 001 make the
Appendix L approximation seed pass bounded pydsge setup, or can the BK mismatch
be localized to a precise unresolved equation/timing choice?

Baseline/comparator: D394 baseline YAML and D395 baseline setup pass; D394 Node
001 BK failure; official Appendix L equations L.1--L.6 and private-loan return
relation.

Primary criterion: at least one package-local repair variant must either pass
pydsge parse/setup or write a localized blocker table identifying which
source-led timing/closure rows still fail.

Veto diagnostics:

- baseline comparator no longer passes;
- repair variants edit source YAML/data instead of local copies;
- repair changes are parameter fiddles without equation/timing rationale;
- a setup pass is described as likelihood validity, posterior evidence,
  Appendix L exactness, or paper-error evidence.

Explanatory diagnostics: variant matrix, changed-equation table, bounded
parse/setup table, traceback tails, and next repair frontier.

Nonclaims: D396 cannot establish exact author code, posterior convergence,
Table L, Figure L.21, structural QE effect size, paper error, or final BGS
completion.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Treat `bm = bm(-1)+...` as suspect | D394 invented crude debt stock law; Appendix L L.1 is a period budget constraint | A spurious predetermined state can create BK imbalance | Removing lag may under-close borrower debt dynamics | static-budget repair variant | hypothesis to test |
| Keep BAA replacement as measurement hypothesis | D392/D393 | isolates timing/closure before changing observable dimension | BAA measurement may later need a different spread expression | parser/setup only, no likelihood comparison | reviewed approximation |
| Test private-loan price timing | Appendix L return relation uses `Q_{t-1}^p`; D394 linearization may be mistimed | Timing affects state count/eigenvalues | repair may parse but distort source timing | compare current, forward-price, and static-price variants | source-led hypothesis |
| Use historical pydsge shims | D39/D47/D306/D395 | known local runtime lane | shim failure could masquerade as model failure | baseline comparator must pass in same run | reviewed runtime default |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: baseline comparator must rerun first under the same D396 script. |
| proxy promotion | PASS: setup pass only nominates a mechanics seed; it is not a scientific result. |
| hidden assumptions | PASS: variants are explicitly tied to debt budget closure and price timing. |
| stale context | PASS: starts from D395 exact BK mismatch and D394 local seed. |
| artifact irrelevance | PASS: generated variants are parser/setup targets that answer the BK failure. |

Audit verdict:

```text
D396_PLAN_AUDIT_PASS_APPENDIX_L_BK_REPAIR
```

## Work Order

1. Copy D394 baseline and Node 001 seed into D396 local inputs.
2. Generate source-led repair variants:
   - V1: static borrower budget row replacing the crude `bm(-1)` stock law;
   - V2: V1 plus contemporaneous private-loan price in the return row;
   - V3: V1 plus borrower debt law with stabilizer, if needed;
   - V4: no private-loan bank shadow variable `nu_p` if it is the extra jump row.
3. Rerun bounded pydsge parse/setup with historical shims.
4. Write a localized result and next frontier.

## Allowed

- Package-local YAML/data copies and variants.
- Historical pydsge import/setup shims.
- Bounded parse/setup diagnostics under timeout.
- Localized blocker or next-node certificates.

## Forbidden

- Source YAML/data edits.
- Blind optimizer, posterior, MCMC, counterfactuals, or unbounded runtime.
- Exact Appendix L, Table L, Figure L.21, paper-error, or final BGS completion
  claims.
