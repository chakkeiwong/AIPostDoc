# Trial-2 Real-Side C.58-C.68 Failure Remedy Outcome Update

Date: 2026-05-17
Target class: `chapter_package_candidate`

## Original Failure

The previous real-side dossier was a thin blocked fragment. It identified important derivation
targets but did not turn them into a chapter package with witnesses, notation, local propositions,
worlds, and forbidden claims.

## Proposed Remedy

Build a narrow real-side package that:

- uses rendered page and YAML witnesses;
- separates physical capital from effective capital;
- admits only local standard-DSGE identities;
- keeps C.58 full coefficient proof and C.67/C.68 Calvo derivations as review debt;
- treats the 75/75 diagnostic branch as evidence, not proof of closure.

## Remedy Execution

Executed:

- source witness packet;
- notation/timing dictionary;
- hypothesis-world tree;
- proof-obligation ledger;
- reader-facing chapter package candidate;
- MathDevMCP checks on capital-share and investment-grouping identities.

## Success Parts

1. C.63 effective capital was promoted to a proved log-linear identity under `cap=u`.
2. C.65 production was promoted to a standard Cobb-Douglas local derivation.
3. C.59 capital-share normalization was locally supported.
4. C.58 investment was moved from vague target to standard template candidate with grouping proof.
5. C.67/C.68 were explicitly demoted to Calvo proof/citation debt rather than silently admitted.

## Still Failed Or Not Promoted

1. Full real-side chapter admission remains blocked.
2. Full C.58 adjustment-cost FOC coefficient derivation remains open.
3. C.67/C.68 Calvo price/wage coefficient packets remain open.
4. Full steady-state, determinacy, state-space, likelihood, and TFP readiness remain blocked.

## Status Update

```text
chapter_package_candidate_pending_claude
```

Parent status:

```text
blocked_from_final_claim_but_candidate_worlds_remain
```

## Tool-Design Lessons

- ResearchAssistant should align rendered equations, YAML rows, and branch rows into a single
  equation-status object automatically.
- MathDevMCP needs substitution-map support for notation aliases such as `cap=u`, `rkky=MPK*K_Y`,
  and share definitions.
- DynareMCP should preserve diagnostic-only status even when equation/variable counts match.
- The orchestrator should prefer narrow local proposition admission over broad blocked summaries.
