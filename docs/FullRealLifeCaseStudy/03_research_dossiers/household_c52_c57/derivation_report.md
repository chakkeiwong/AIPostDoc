
        # Derivation Report: Household Block C.52-C.57

        Date: 2026-05-16T14:51:04+08:00
        Dossier ID: `household_c52_c57`

        ## Derivation Targets

        - primitive utility and budget-constraint derivation for C.52-C.57
- page-crop source packet for C.52-C.57
- resolved habit-growth normalization around C.57
- complete mapping from household portfolio FOCs to YAML lines

        ## Propositions, Proofs, Or Explicit Blocks

        - C.56 local residual-zero proof under the portfolio-adjustment-cost mapping is recorded in the claim registry.
- C.57 non-equivalence follows from h*gamma - h/gamma = h(gamma^2-1)/gamma.

        ## Claim Status

        - Dossier admission status: `blocked_pending_derivation`.
        - Subclaims may be proved, cited, diagnostic, conjectural, review debt, or blocked.
        - The dossier itself may not be upgraded beyond `blocked_docket_only` without closing the unmet requirements.

        ## Mathematical Audit Note

        This report intentionally separates local propositions from full-model claims. A proof of a
        subclaim, such as a sign identity or market-clearing residual, does not prove the full BGS
        model, Dynare implementability, or TFP readiness.

## Substantive Phase 10a Loop Addendum

Date: 2026-05-16T15:10:00+08:00

New artifact:

- `proposition_packet.md`

The packet admits two household subclaims:

1. C.56 has a YAML counterpart under the portfolio-adjustment-cost mapping.
2. C.57 `h*gamma` and `h/gamma` readings are not generically equivalent.

The full household chapter remains `blocked_pending_derivation` because the primitive utility,
budget constraint, habit/growth normalization, and complete portfolio-adjustment-cost derivation are
not yet admitted.
