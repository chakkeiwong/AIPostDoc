# Documented Candidate Model: DCM-BANK-C75-YAML-MINUS-SDF-RATIO

Date: 2026-05-19
Operation id: `OP-008`
Source node: `CH-BANK-C75-SOURCE-TEX-WITNESS-02`
Target chapter: Banking mechanism
Review target: `documented_candidate_model`
Status: `documented_candidate_model_pending_claude_review`

## Scope

This candidate documents the C.75 YAML-minus SDF-ratio world. It is a local banking/SDF hypothesis
world, not a corrected banking block or final paper-error claim.

## Equation Inventory

Core equation:

```text
omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)
```

Witness path:
`docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:63-64`.

## Assumptions, Timing, Units, Normalizations, Conventions, Closures

- `rd` is the log-deviation of the gross household deposit return.
- The banker value discounting object uses the household multiplier ratio as in the paper
  primitive witness.
- The local SDF identity is `Lambda_t/Lambda_{t-1} * R^d_t = 1`.
- The branch is local to C.75 and the banking SDF contribution.
- It does not decide C.77, C.71, C.76, CBL scale, OBC runtime, or data/likelihood objects.

## Contradiction Audit

No internal contradiction is known under the declared SDF-ratio assumptions. The contradiction is
external: the rendered paper witness carries a plus sign. That external conflict is preserved as a
rescue/source-generation world, not erased.

## Source/Witness Map

| Component | Witness |
| --- | --- |
| banker value primitive | `/tmp/dynaremcp_qe_bgs_layout.txt:1997-2005` |
| YAML C.75 | `00_sources/projectlib_yamls/bgs_rnk_exo.yaml:63-64` |
| SDF proof packet | `03_research_dossiers/banking_c71_c75_c76_c77/proposition_packet.md` |
| Stopguard150 C.75 reranking | `deep_research_ops_stopguard150_2026_05_19/nodes/BANK_DEEP_15_c75_source_generation_worlds_v2.md` |

## Competing And Rejected Worlds

| World | Disposition |
| --- | --- |
| YAML-minus SDF-ratio world | documented candidate model |
| rendered-paper-plus world | survives as source witness/rescue world |
| inverse-SDF world | survives as rescue world |
| deposit-return sign reversal | survives as rescue world |
| final typo/paper-error | blocked |
| plus-minus alias | rejected under current mapping |

## `.mod` Disposition

Not a standalone `.mod` candidate. This local world is already represented in diagnostic banking
and iter07-b branches, but `.mod` promotion depends on C.71/C.76/C.77/CBL/OBC/data gates.

## Next-Test Ladder

1. Locate source TeX or higher-fidelity source for rendered C.75.
2. Build complete C.23/C.74-to-C.75 source-generation derivation.
3. Test inverse-SDF and deposit-return sign-convention rescue worlds against source definitions.
4. Connect accepted C.75 convention to C.77 and CBL scale only after those branches pass their own
   gates.

## Falsification Or Pruning Rule

Demote this candidate if a source-generation proof or TeX witness shows that C.75 intentionally
uses inverse SDF, alternate deposit-return sign, or another convention that makes the rendered plus
sign internally coherent.

## Forbidden Claims

No final paper typo, corrected banking block, implementation-ready `.mod`, OBC runtime, likelihood,
or TFP claim.
