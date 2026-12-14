# Typed Notation, Timing, And Measurement Dictionary Seed

Date: 2026-05-16T22:11:09+05:00
Status: branch-conditioned dictionary seed, not a global convention.

This file answers Claude's request for a typed notation/timing dictionary. It deliberately keeps
surviving conventions as branch nodes. A future implementation may promote one row only after page,
primitive, runtime, and diagnostic evidence justify promotion.

| Key | Economic object | Candidate worlds | Current witnesses/tests | Current status |
| --- | --- | --- | --- | --- |
| `beta_gamma_growth_normalization` | discounting/growth normalization | paper beta-bar literal; YAML betabar times gamma; growth-normalized residual scaling | Phase 3d residual tests; branch reports; Smets-Wouters-style growth-normalized DSGE templates | No global convention yet; branch-labeled only |
| `effective_capital` | capital services versus physical capital | paper k physical; YAML k effective/utilization-adjusted; dual-symbol physical/effective branch | real-side branches iter06/iter07; C62-C66 residual mapping; CEE variable-utilization templates | Needs primitive utilization derivation |
| `habit_growth_c57` | habit/growth timing | h*gamma; h/gamma; OCR/page artifact; growth-normalized habit convention | C.57 non-equivalence proof; future page crop; household FOC target | Ambiguity is a tree node, not a stop |
| `c75_sdf_sign` | banker SDF deposit-return sign | paper-plus; YAML-minus; deposit-return identity; transcription artifact | C.75 proposition packet; YAML line 64; banker SDF identity | YAML-minus is dominant primitive candidate; paper-plus remains review debt |
| `c77_asset_scope` | new-banker entry asset base | bank-held assets; aggregate assets; alias/special case; source-generation artifact; code bug candidate | C.77 proposition packet; market-clearing decompositions; branch iter02/iter03 | Paper bank-held is dominant primitive candidate; YAML aggregate survives as explainable branch |
| `c80_obc_semantics` | lower-bound policy semantics | literal max; complementarity; product-zero-only; source placeholder r=rn; inactive constraint | OBC proposition packet; pydsge docs snapshot; iter09 fixtures | Math semantics admitted; runtime semantics blocked |
| `data_measurement_semantics` | data/output/likelihood semantics | final CSV witness; static load script; raw-source parity; production likelihood contract | CSV hash and row contract; static MATLAB script; no raw-source run | Final data observed; production readiness blocked |

## Literature-Supported Template Caveat

The literature entries are template support only. Smets and Wouters (2007), Christiano, Eichenbaum
and Evans (2005), and Gertler and Karadi (2011) support that habit, investment adjustment,
variable utilization, Calvo frictions, and financial intermediary net-worth primitives are standard
DSGE derivation targets. They do not prove the BGS equations. In the monograph they should appear
as cited candidate templates, not as authority for a paper correction.
