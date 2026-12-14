# Typo And Inconsistency Log: GK2013 Study-Copy Layer

Date: 2026-06-03

Micro-step:

```text
MS00D2_BGS_CANONICAL_GK2013_STUDY_COPY
```

## Authority Boundary

This log separates source/extraction/code ambiguities from adopted downstream notation choices. It
does not accuse the source casually, does not rewrite the model by fiat, and does not certify
executable correctness. It records what Chapter 1 must handle carefully.

## Issue Rows

| issue_id | source_id | source_location | suspected_issue | code_or_text_witness | correction_hypothesis | adopted_downstream | uncertainty_note |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `TYPO-GK2013-001` | `SRC-BGS-001` | GK2013 eq. (41), text extract lines 1460-1475 | The text/extract prints the same-looking purchase-share symbol for private securities and long-term bonds. | Source inventory distinguishes `phi_s` and `phi_b`; model logic requires separate `S^g_t` and `B^g_t` purchase fractions. | Use distinct private-security and bond purchase shares, written as `\varphi^s_t` and `\varphi^b_t` or equivalent clearly separated notation. | Adopt distinct shares in Chapter 1 and mention that asset-type policy shares must be separated. | This may be a source typo, extraction ambiguity, or glyph issue; do not overstate without inspecting original PDF rendering. |
| `TYPO-GK2013-002` | `SRC-BGS-001` | eq. (11), text extract lines 578-590 | The augmented Lambda glyph is garbled in `pdftotext`. | Extract shows a replacement/control character before `t,t+1`; accepted notation contract maps to `\widetilde{\Lambda}_{t,t+1}`. | Use `\widetilde{\Lambda}_{t,t+1}=\Lambda_{t,t+1}\Omega_{t+1}`. | Adopt clean TeX notation. | Extraction issue, not a substantive source inconsistency. |
| `TYPO-GK2013-003` | `SRC-BGS-001` | eq. (18), text extract lines 729-744 | Text extraction makes the aggregate net-worth equation visually awkward and may obscure bracket placement. | Model reconstruction and derivation notes write `N_t = sigma[(R^k_t-R_t)Q_{t-1}S^p_{t-1}/N_{t-1} +(R^b_t-R_t)q_{t-1}B^p_{t-1}/N_{t-1}+R_t]N_{t-1}+X_t`. | Use the accepted reconstructed expression and cite GK2013 eq. (18). | Adopt reconstructed bracketed expression in prose/TeX. | Verify against original PDF when finalizing TeX if precise typography matters. |
| `TYPO-GK2013-004` | `SRC-BGS-001` | eq. (23), text extract lines 930-1001 | The household transaction-cost budget is compact and easy to misread; costs are percentages/portfolio costs in text but displayed budget uses quadratic terms inside asset values. | Accepted delta row `SEQ-GK2013-D093` records transaction-cost budget terms; source text explains cost structure before eq. (23). | In Chapter 1, split budget terms and demands for readability, with clear statement that this is a source-grounded rewrite. | Adopt split explanatory presentation, not a new model. | Not necessarily a typo; main risk is reader misunderstanding. |
| `TYPO-GK2013-005` | `SRC-BGS-001` | eqs. (12)-(13) and footnote 9 | "Excess return" in GK2013 is not exactly the standard frictionless finance risk-premium term. | Source footnote 9 says their term refers to the difference between discounted return and frictionless-market value. | Chapter 1 should define the paper's usage before interpreting spreads. | Adopt source-specific definition in prose. | Conceptual ambiguity, not typo. |
| `TYPO-GK2013-006` | `CODE-BGS-*` | `foundation_to_code_alignment.md`; `03_code_and_replication_sources/bgs_rnk_exo.yaml` | Local code witness is BGS extension/YAML, not direct GK2013 replication code. | `foundation_to_code_alignment.md` records static mappings and no-run certificate. | Treat code alignment as extension/static/no-run only. | Do not write "the GK2013 model file implements..." unless direct code is later obtained. | This is a corpus limitation, not source inconsistency. |
| `TYPO-GK2013-007` | `SRC-BGS-001`; `SRC-BGS-004` | GK2013 level model vs BGS Appendix/YAML linearized empirical model | BGS notation and timing can differ from GK2013 canonical notation. | BGS Appendix C and YAML use project-specific variables, ZLB/OBC, QE observables, and empirical shocks. | Keep GK2013 notation in the foundation; introduce BGS notation only in an extension map. | Adopt GK2013 notation through the main foundation. | Avoid forced one-to-one equation matches where BGS is a linearized extension. |

## Downstream Handling Rules

| rule | verdict |
| --- | --- |
| suspected issues are logged separately from adopted corrections | `PASS` |
| source typo suspicion is not used to invent a different model | `PASS` |
| extraction artifacts are not treated as economics | `PASS` |
| no-direct-code limitation is explicit | `PASS` |
| Chapter 1 can use corrected clean TeX notation with attribution | `PASS` |

## Log Verdict

```text
typo_and_inconsistency_log_ready_for_canonical_model_study_copy_review
```
