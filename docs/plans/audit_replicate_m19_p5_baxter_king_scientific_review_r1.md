# Baxter-King P5 Scientific Review R1

Reviewer class: `fresh_codex_read_only_scientific_reviewer`  
Date: 2026-07-17  
Verdict: `REVISE`

Material findings:

1. Candidate scores compared output formula error with raw-weight sum, which
   are not commensurate and improperly promoted an explanatory discrepancy.
2. The mixed deterministic signal did not identify all 25 finite weights;
   impulse/basis response through the public comparator was required.
3. The source mapping omitted equation (9), the paper's explicit constrained
   band-pass adjustment, and conflated printed/PDF ordinal pages.
4. The declared linearity check tested homogeneity only; additivity was absent.

Repair: all four findings were accepted as material and patched under the
unchanged operator question, application defaults, and `1e-12` tolerance.
Runtime remained stopped pending focused rereview.

Focused rereview R2 accepted the impulse/operator and additivity repairs but
found two stale documentation lines: the opening page range still omitted PDF
ordinal page 10, and the plan still called the now-commensurate candidate
weight-error ranking explanatory. Both were patched without changing code,
question, candidates, tolerance, or runtime.

Focused rereview R3 found one remaining stale phrase that still called the
unconstrained candidate discrepancy explanatory. The plan now classifies the
commensurate full-weight errors only as candidate-selection evidence and keeps
symmetry as explanatory.

Terminal focused readback accepted the repaired source mapping, impulse/basis
identification, commensurate candidate scores, additivity and homogeneity
checks, and scientific nonclaims. Verdict: `AGREE`.

External Claude status: the configured gate was denied before review by the
environment's external-disclosure policy. No workaround or retry was used.

Post-run result review accepted the final runtime receipt, validation result,
candidate ranking, `partial_replication` outcome, byte-identical package replay,
and nonclaims in `/tmp/audit_m19_p5_baxter_king_run_v1`. Verdict: `AGREE`.
