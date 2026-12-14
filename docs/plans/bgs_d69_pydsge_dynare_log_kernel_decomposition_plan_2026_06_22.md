# BGS D69 Pydsge-Dynare Log-Kernel Decomposition Plan

Date: 2026-06-22

Parent phase: D68 pydsge setup/loglike preflight for D63/D64 finite-family
candidates.

## Objective

Decompose the pydsge and Dynare objective/log-kernel evidence for D63 and D64
at the projected Dynare modes. Classify the remaining cross-implementation gap
as one or more of:

- sign/scale/objective-component accounting;
- data-window/filter/observation-covariance mismatch;
- prior-density translation mismatch;
- parameter-order/name mapping mismatch;
- true implementation-equivalence gap requiring deeper code inspection.

D69 is a bounded no-MCMC diagnostic. It must not claim posterior validity,
convergence, final BGS truth, or pydsge-Dynare equivalence.

## Entry Conditions

| condition | status |
| --- | --- |
| D63/D64 finite Dynare candidate artifacts exist | satisfied by D63/D64 |
| D67 metadata mapping exists | satisfied |
| D68 restricted pydsge surfaces operational | satisfied |
| pydsge-Dynare equivalence exists | not satisfied; D69 may only classify the gap |

## Evidence Contract

| field | contract |
| --- | --- |
| question | What objective-component mismatch remains between pydsge and Dynare at the same projected D63/D64 mode vectors? |
| baseline/comparator | D68 pydsge restricted YAMLs and D63/D64 Dynare mode/MH artifacts |
| primary pass criterion | write a component table that includes pydsge `lprior`, `llike`, `lprob`, Dynare mode `fval`, Dynare MH-mode `fval`, MH chain `logpo2` summary, parameter projection completeness, data-window metadata, and a conservative gap classification |
| veto diagnostics | missing mode files, incomplete parameter projection, nonfinite pydsge components, missing Dynare objective witnesses, source YAML/data/model edits |
| explanatory diagnostics | per-parameter prior log-density, pydsge prior bounds, pydsge/Dynare prior spec comparison, sign/scale differences, data-row differences |
| nonclaims | no posterior validity, no convergence, no pydsge-Dynare equivalence, no final BGS truth, no MCMC, no shock extraction, no counterfactual |
| preserving artifact | D69 package with harness, JSON/TSV diagnostics, phase result, gap ledger/readout, master-program update |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| compare at projected Dynare modes | D68 mode projection passed | removes parameter-vector mismatch as first-order explanation | Dynare and pydsge may still have different objective kernels | preserve projection table and compare components, not equality | reviewed baseline |
| use D68 restricted YAMLs | D68 pass | avoids rebuilding restriction semantics | stale or corrupted D68 artifacts | source hash and YAML path checks | reviewed default |
| use existing Dynare mode/MH artifacts only | D63/D64 bounded mechanics already exist | no need for new Dynare runtime before component triage | Dynare artifacts may mix sign/objective conventions | report positive mode `fval`, MH-mode `fval`, and `logpo2` separately | reviewed default |
| no MCMC/posterior run | user constraints and D69 scope | component decomposition is enough for next decision | cannot prove posterior equivalence | nonclaim boundary | required |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: starts from D68 restricted pydsge surfaces and D63/D64 Dynare witnesses |
| proxy promoted to proof | PASS: D69 classifies mismatch; it does not certify equivalence |
| missing stop conditions | PASS: stop on missing files, nonfinite components, incomplete projection, or source edit risk |
| unfair comparison | PASS_WITH_LIMIT: D63/D64 are restricted 43D surfaces; no full-54 claim |
| hidden assumptions | PASS_WITH_RISK: Dynare `fval`/`logpo2` sign conventions are uncertain, so D69 records them as separate witnesses |
| stale context | PASS: master row 0.859ET-R names this exact frontier |
| artifact would not answer question | PASS: component tables directly answer what mismatch remains |

Verdict:

```text
PASS_TO_EXECUTE_D69_BOUNDED_LOG_KERNEL_DECOMPOSITION
```

## Execution Steps

| step | action | pass/block evidence |
| --- | --- | --- |
| D69-A | read D68 pydsge restricted surfaces and D63/D64 Dynare artifacts | source inventory and file hashes |
| D69-B | run pydsge component evaluation at projected Dynare modes | pydsge component JSON/TSV |
| D69-C | read Dynare objective witnesses | Dynare objective witness TSV |
| D69-D | compare parameter/prior specs and classify gaps | comparison table and phase result |
| D69-E | update master program | D69 closed, next frontier recorded |

## Allowed

- Package-local scripts and output artifacts.
- Bounded pydsge setup/component calls.
- Read-only Dynare artifact inspection.
- Claude read-only review if classification is ambiguous.

## Forbidden

- Source YAML/data/model edits.
- Optimizer branching.
- Posterior/MCMC.
- Shock extraction or counterfactuals.
- Final BGS truth.
- pydsge-Dynare equivalence claims unless a later strict gate passes.
