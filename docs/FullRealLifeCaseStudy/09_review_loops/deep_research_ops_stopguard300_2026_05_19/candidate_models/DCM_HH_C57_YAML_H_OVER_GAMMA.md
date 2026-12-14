# Documented Candidate Model: DCM-HH-C57-YAML-H-OVER-GAMMA

Date: 2026-05-19
Operation id: `OP-013`
Source node: `CH-HH-C57-SOURCE-TEX-WITNESS-02`
Target chapter: Household block
Review target: `documented_candidate_model`
Status: `documented_candidate_model_pending_claude_review`

## Scope

This candidate documents the household C.57 YAML `h/gamma` normalization world. It is a local
household MRS hypothesis world, not a full household derivation or final C.57 paper-error claim.

## Equation Inventory

Core YAML equations:

```text
wh = 1/(1-h/gamma)*(c_r-h/gamma*c_r(-1)) + sig_l*l_r
wh = 1/(1-h/gamma)*(c_h2m-h/gamma*c_h2m(-1)) + sig_l*l_h2m
```

Witness path:
`docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:29-30,95-96`.

## Assumptions, Timing, Units, Normalizations, Conventions, Closures

- Habit stock is growth-normalized with `h/gamma`.
- C.57 uses the same normalization convention as YAML and the C.52 habit coefficients.
- Ricardian and H2M wage-MRS rows share the same normalization convention.
- The branch is local to C.57 and does not complete the full nonlinear household problem.

## Contradiction Audit

No internal contradiction is known under the declared YAML normalization. The contradiction is
external: rendered C.57 shows `h*gamma`. That conflict is preserved as a surviving source-generation
world.

## Source/Witness Map

| Component | Witness |
| --- | --- |
| rendered C.52 `h/gamma` | `/tmp/dynaremcp_qe_bgs_layout.txt:2231-2237` |
| rendered C.57 `h*gamma` | `/tmp/dynaremcp_qe_bgs_layout.txt:2255-2259` |
| YAML C.57 rows | `00_sources/projectlib_yamls/bgs_rnk_exo.yaml:29-30,95-96` |
| household proposition packet | `03_research_dossiers/household_c52_c57/proposition_packet.md` |
| Stopguard150 C.57 world ranking | `deep_research_ops_stopguard150_2026_05_19/nodes/HH_DEEP_17_c57_source_generation_worlds_v2.md` |

## Competing And Rejected Worlds

| World | Disposition |
| --- | --- |
| YAML `h/gamma` normalization | documented candidate model |
| rendered `h*gamma` intentional normalization | survives as source-generation world |
| final typo claim | blocked |
| generic alias | rejected |
| gamma-one special case | rejected as general model |

## `.mod` Disposition

This local world is represented in diagnostic branches that use YAML household equations. It is not a
standalone `.mod` promotion and cannot certify source parity, steady state, or implementation
readiness.

## Next-Test Ladder

1. Locate source TeX or higher-fidelity source for C.57.
2. Derive C.57 from nonlinear household primitives under growth normalization.
3. Compare the resulting normalized consumption object against C.52.
4. Test downstream effect on C.75 SDF bridge only after C.57 source-generation evidence improves.

## Falsification Or Pruning Rule

Demote this candidate if source TeX or primitive derivation proves C.57 intentionally uses a
different normalized consumption variable that maps to rendered `h*gamma`.

## Forbidden Claims

No final C.57 typo, full household derivation, corrected model, implementation-ready `.mod`,
likelihood readiness, TFP readiness, or C.75 final sign claim.
