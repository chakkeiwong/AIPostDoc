# OBC Runtime-Readiness Contract

Date: 2026-05-16T22:11:09+05:00
Dossier: `policy_qe_obc_c80`
Status: `blocked_pending_runtime_evidence_with_admitted_math_subclaims`

## Typed Semantics

| Layer | Object | Admitted status | Missing evidence |
| --- | --- | --- | --- |
| Mathematical max rule | `r_t = max(x_bar, rn_t)` | admitted as complementarity-equivalent | none for scalar mathematical equivalence |
| Complementarity system | `r_t >= x_bar`, `r_t >= rn_t`, product-zero | admitted as max-equivalent | needs typed inequality metadata in model tools |
| Product-zero-only branch | `(r_t-x_bar)(r_t-rn_t)=0` | admitted as insufficient | cannot certify lower-bound behavior |
| Source placeholder | YAML/pydsge-style `r = rn` with constraint metadata | plausible source-semantics world | needs runtime witness |
| Runtime OBC solver | pydsge or equivalent OBC execution | not validated | requires approved runtime execution and trace |

## Required Runtime Tests Before Any Implementation Claim

1. Parse source-level constraint metadata and expose it as typed OBC semantics.
2. Run a tiny local fixture where `rn_t` crosses the bound and record regime switching.
3. Show that inequality metadata survives into any Dynare/TFP diagnostic representation.
4. Prove that linear residual checks cannot silently accept product-zero-only semantics as a max
   rule.

## Current Decision

The C.80 math object is admissible as a proposition. Runtime and implementation readiness are
blocked because the pilot did not run pydsge, did not run a typed OBC solver, and DynareMCP does
not yet preserve inequality metadata through diagnostics.
