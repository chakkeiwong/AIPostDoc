# D326 Phase Result: Lambda-K Shock Propagation Isolation

Verdict: `D326_LAMBDAK_PROPAGATION_MATERIAL_BLOCKER`

D326 isolates the dominant D325 mismatch to material `e_lk` propagation differences in the `mu`, `nu_b`, and `nu_k` financial block rows. The source YAML and generated Dynare file both contain the same visible `lamb_k = rho_lk*lamb_k(-1) + 10*e_lk` equation, so the next node must inspect solver/linearization semantics rather than look for another surface-level equation typo.

Propagation table: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d326_lambdak_shock_propagation_isolation_2026_07_02/run/d326_lambdak_propagation_table.tsv`.
Source anchors: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d326_lambdak_shock_propagation_isolation_2026_07_02/run/d326_source_anchor_ledger.tsv`.

Nonclaims: no final BGS replication, no exact OBC validation, no paper-error claim, no source-code edit, and no structural effect-size validation.
