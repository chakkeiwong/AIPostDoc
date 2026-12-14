# D441 Phase Result: Appendix I--L Reopened Route And Certificate Closure

Date: 2026-07-05 HKT

Verdict:

```text
D441_APPENDIX_I_L_NO_NEW_SAME_OBJECT_ROUTE_ALL_LANES_CERTIFIED_UNDER_CURRENT_EVIDENCE
```

D441 reopened Appendices I--L after D440. It found no new same-object route
witness. It therefore converts the four lanes into explicit committee-readable
certificates under current public/package-local evidence:

| Lane | D441 status | What would overturn it |
| --- | --- | --- |
| Appendix I | `true_blocked_under_current_public_package_evidence` | Same-variant endogenous-QE posterior/output object, or official extraction route explaining why the printed `sig_qe_k` interval should bind despite the recovered local profile. |
| Appendix J | `partial_diagnostic_true_blocked_pending_posterior_output_and_endpoint_authority` | Official endpoint decision plus same-endpoint posterior/draw and extraction route for Tables J.4--J.5 and Figures J.11--J.12. |
| Appendix K | `true_blocked_geometry_nonidentification_under_current_evidence` | Same-object extended-sample posterior/output object, or reviewed ridge-aware posterior-functional protocol tied to Tables K.6--K.7 and Figures K.13--K.15. |
| Appendix L | `true_blocked_public_contract_omission_under_current_evidence` | Author/source evidence pinning down the four public-source contracts plus a finite posterior/output route for Table L.8 and Figures L.16--L.17. |

## Source Integrity And Public Freshness

The official RES appendix PDF supplied by the PI was re-extracted in D441. It
confirms the Appendix I--L target objects used by the report:

- Appendix I: Tables I.2--I.3 and Figures I.9--I.10.
- Appendix J: Tables J.4--J.5 and Figures J.11--J.12.
- Appendix K: Tables K.6--K.7 and Figures K.13--K.15.
- Appendix L: Table L.8 and Figures L.16--L.17.

The refreshed public GitHub route matches D440:

```text
f251343489195f64455ca26b5ab5249985ae143f3f114949cf6b490ca90c0e20  github_qe_bgs_code_listing_2026_07_05_d441.json
0f74c8b9c1f03a2b9d2da1ebe4f7c027ecb616202d539401c259562157c5a216  github_qe_bgs_output_listing_2026_07_05_d441.json
```

The public code listing still contains only nine baseline files, and the public
output route still returns a 404 object. This is public-route evidence only. It
does not prove private author artifacts do not exist.

## Artifacts

- Plan:
  `docs/plans/bgs_d441_appendix_i_l_reopened_route_and_certificate_closure_plan_2026_07_05.md`
- Route/certificate matrix:
  `run/d441_appendix_i_l_route_and_certificate_matrix.tsv`
- Route witness inventory:
  `run/d441_route_witness_inventory.json`
- Certificates:
  `d441_appendix_i_l_true_blocker_certificates.md`
- Official PDF text extracts:
  `run/res_appendix_boehl24_pdftotext_d441.txt`
  and `run/res_main_boehl24_pdftotext_d441.txt`
- Report PDF:
  `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.pdf`

## Report Patch

The committee report was patched in Chapter 13 to add the D441 official-PDF
source-integrity check, public-route freshness check, and one overturning
condition for each Appendix I--L lane. The patch does not claim Appendix I--L
same-object replication; it states why each lane remains a route/certificate
under current evidence.

## Verification

- Matrix/certificate local check: PASS.
- Official-object stale-number scan: no `I.4`, `I.5`, `J.6`, `J.7`, `K.8`,
  `K.9`, or `L.10` targets remain in the report.
- PDF build:
  `latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_human_derivation_monograph_d176.tex`
  succeeded.
- PDF pages: `297`.
- PDF sha256:
  `d4d20f06548398ea1c848bf6b3992507937a82d253cc6e1e51744391905333a1`.
- Refreshed PDF text contains the D441 source-integrity paragraph and the
  Appendix I--L certificate/overturning-evidence language.

## Review

Claude review gate was attempted with a compact project-local bundle. The
approval reviewer rejected the call as external-disclosure risk. No workaround
was used.

Local Codex fallback review:

```text
VERDICT: AGREE
```

The fallback reviewer found the lane classification scientifically consistent
with D434/D439/D377/D419/D440, found no stale official object-number errors,
found no local diagnostic proxy-promotion errors, and found that the report
patch improves committee readability without claiming same-object Appendix
I--L replication, paper error, posterior convergence, absence of private
artifacts, or whole-BGS completion.

## Nonclaims

D441 does not claim Appendix I--L same-object replication, publication-grade
posterior convergence, final BGS truth, paper error, absence of private author
artifacts, or overall BGS project completion.

## Next Frontier

Appendix I--L is closed for the current public/package-local evidence frontier.
Reopening is justified only if a new same-object appendix artifact, official
extraction route, endpoint authority, ridge-aware posterior-functional
protocol, or Appendix L source-contract witness appears.
