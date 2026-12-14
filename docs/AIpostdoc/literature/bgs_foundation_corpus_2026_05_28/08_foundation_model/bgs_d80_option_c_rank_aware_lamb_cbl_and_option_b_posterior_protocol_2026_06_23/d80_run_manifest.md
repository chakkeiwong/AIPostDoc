# D80 Run Manifest

| field | value |
| --- | --- |
| phase | D80 Option C rank-aware `lamb_cbl` and Option B posterior protocol |
| timestamp | 2026-06-23T04:42:06+08:00 |
| git commit | `91d1bdc` |
| plan | `docs/plans/bgs_d80_option_c_rank_aware_lamb_cbl_and_option_b_posterior_protocol_plan_2026_06_23.md` |
| package | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d80_option_c_rank_aware_lamb_cbl_and_option_b_posterior_protocol_2026_06_23/` |
| environment | local Dynare/Octave via `/usr/bin/octave`, `/usr/bin/dynare-preprocessor`, `/usr/lib/dynare/matlab` |
| GPU | N/A |
| data | package-local copies from D75-D/D76; no source data edits |
| random seeds | N/A for no-MCMC diagnostics |
| long posterior/MCMC | not run |

## Commands

```text
python3 .../run/d80_rank_aware_hessian_diagnostic.py
python3 .../run/d80_lamb_cbl_profile_replay.py
python3 .../run/d80_lamb_cbl_profile_replay_short.py
pandoc final_report_d80.md -o rendered/final_report_d80.pdf --pdf-engine=xelatex --toc --metadata title="BGS D80 Option C / Option B Report"
```

## Nonclaims

D80 does not claim final BGS truth, full active 54-row success, active
`lamb_cbl` posterior repair, posterior convergence, shock extraction,
counterfactual readiness, or QE headline replication.
