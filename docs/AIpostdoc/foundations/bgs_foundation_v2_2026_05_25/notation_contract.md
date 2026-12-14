# BGS Foundation v2 Notation Contract

Date: 2026-05-25

This file is a reader-facing alias of `source_grounded_notation_contract.md`. The substrate file is
the authoritative notation provenance ledger.

## Core Rules

1. Use `R_t` for gross policy-rate equations and `r_t` for log/net code equations.
2. Use `Z_t` for the Guerrieri-Iacoviello notional gross rate and `rnot_t` for the companion code
   variable.
3. Use `r^n_t` only when mapping to BGS notional/shadow-rate notation.
4. Use `\Pi_t` for gross inflation and `\pi_t` for log-linear inflation.
5. Do not conflate BGS `h/gamma` habit scaling with another normalization without a derivation.
6. Treat BGS banking symbols as project-specific extension symbols until their derivations close.

## Source-Grounded IDs

All foundation prose must cite notation IDs from `source_grounded_notation_contract.md`. In the
current baseline chapters, displayed equations use only notation IDs whose derivation rows are
complete for the primary foundation.
