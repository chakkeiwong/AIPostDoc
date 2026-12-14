# D55 Supervised Timed Worker Work Order

Date: 2026-06-20

Work order ID: `BGS-D55-PYDSGE-DYNARE-ALIGNMENT-CERTIFICATE-OR-NONCERTIFICATE`

Supervisor: Codex

Worker: Codex local bounded worker

Time box: up to 8 hours authorized in spirit for D55-style debugging/alignment;
this work order should close earlier only if the objective reaches a verdict or
a true boundary is hit.

## Objective

Produce a D55 pydsge-Dynare alignment certificate or non-certificate for the BGS
planning-leading reconstruction evidence stream.

## Endpoint And Winning Line

| field | value |
| --- | --- |
| endpoint advanced | `final_debugged_candidate_model` or honest finite-family/non-identifiability final report |
| current board state | D54-A pydsge benchmark mechanics passed with limits for L68-A and L68-B; D5 Dynare planning-leading candidate passed steady/check/model_diagnostics with limits. |
| winning line | If alignment passes, D57 can put pydsge and Dynare evidence in one component-certified table; if alignment fails, D57 must separate the evidence streams and state the non-certificate boundary. |
| current move value | Prevents a false final report that mixes pydsge posterior mechanics and Dynare candidate diagnostics as if they were automatically the same executable model. |

## Allowed Work

- Inspect D54-A pydsge YAML copies, result JSON/TSV files, and close records.
- Inspect D5 Dynare `.mod`, logs, and result notes.
- Extract variable, shock, equation, branch, observable, and parameter metadata.
- Write mapping tables, mismatch ledgers, certificate/non-certificate verdict,
  supervisor review, close record, and senior-PI readout.
- Create node cards for any new ambiguity and classify them under the supervisor
  protocol.

## Forbidden Work

- No source YAML/data/model edits.
- No branch deletion, demotion, or branch-truth claim.
- No new posterior, MCMC, simulation, shock extraction, counterfactual, or QE
  headline runtime.
- No external disclosure.
- No final BGS model, posterior-validity, convergence, parameter-estimate, or
  pydsge-Dynare equivalence claim unless the evidence contract passes all gates.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Which pydsge and Dynare evidence components are the same structural candidate object, and which must remain separated in the final report? |
| baseline/comparator | D54-A L68-A benchmark YAML, D54-A L68-B official comparator YAML, and D5 `cand_l64a_l68a_eq8a_d5.mod`. |
| primary criterion | Component alignment requires matched variable/shock/branch/equation/observable/parameter semantics or an explicitly stated semantics-preserving transform. |
| veto diagnostics | Missing L64/L68/EQ8 branch match, missing measurement bridge, mismatch in shocks/observables, different solver/constraint semantics, or absent data/likelihood bridge blocks full certificate. |
| explanatory diagnostics | D54-A sampler shape/finite log-probs, D5 residual/steady/check pass, equation counts, and line labels. |
| not concluded | No final BGS model, branch truth, posterior validity, convergence, shock/counterfactual, QE headline, or full pydsge-Dynare equivalence. |
| preserving artifact | `pydsge_dynare_alignment_certificate.md` or `pydsge_dynare_non_certificate.md`. |

## Node Discovery Protocol

The worker may create node proposal cards only. The worker may expand a new node
only after supervisor review classifies it as `EXPAND_NOW`.

| class | definition |
| --- | --- |
| `EXPAND_NOW` | directly blocks or materially repairs the work-order objective inside the same evidence contract |
| `RECORD_AND_DEFER` | relevant but not needed for the current objective |
| `STOP_AND_ESCALATE` | crosses correctness, source/model edit, external disclosure, cost, irreversible-state, publication, project-direction, or PI judgment boundary |

## Checkpoint Cadence

| checkpoint | worker artifact |
| --- | --- |
| start | this work order |
| extraction | `run/d55_alignment_extractor.py` and generated TSV/MD tables |
| inspection | `d55_mismatch_ledger.md` |
| close | certificate/non-certificate, supervisor review, close record, senior-PI readout |

## Supervisor Review Requirements

The supervisor must review mapping tables, mismatch ledger, node cards, boundary
checks, and the certificate/non-certificate verdict before closing D55 or
continuing to D56.

## Close Requirements

The final close must include: artifact manifest, decision table, node-card
disposition, evidence-contract status, non-claims, next frontier, and senior-PI
readout.
