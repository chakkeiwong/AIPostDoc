# D274 Run Manifest

Date: 2026-07-01

| field | value |
| --- | --- |
| git commit | `8d48e7d375d0f8c2a5a7fd434b14ad9f12407dc7` |
| plan | `docs/plans/bgs_d274_appendix_i_l_robustness_source_route_audit_plan_2026_07_01.md` |
| package | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d274_appendix_i_l_robustness_source_route_audit_2026_07_01/` |
| runtime | source/code inspection only; no model runtime |
| network | bounded public GitHub contents API capture for `qe_bgs/code` and `qe_bgs/output` |
| code listing snapshot | `public_source_snapshots/github_qe_bgs_code_listing_2026_07_01.json` |
| code listing SHA256 | `f251343489195f64455ca26b5ab5249985ae143f3f114949cf6b490ca90c0e20` |
| output listing snapshot | `public_source_snapshots/github_qe_bgs_output_listing_2026_07_01.json` |
| output listing SHA256 | `0f74c8b9c1f03a2b9d2da1ebe4f7c027ecb616202d539401c259562157c5a216` |
| author readme SHA256 | `d70430fa8e35559869c27eedc5d3a41d2ced761caf277345f27d5e6eac98c8e3` |
| baseline YAML SHA256 | `23219ecb3171a812bd38d0430184cc10ed44dec357153e9dce13bbc2cfa8f9d7` |
| main output | `appendix_i_l_route_matrix.tsv` |
| certificate | `d274_source_route_certificate.md` |

## Command Notes

The public source captures used:

```text
curl -L https://api.github.com/repos/gboehl/projectlib/contents/qe_bgs/code?ref=master
curl -L https://api.github.com/repos/gboehl/projectlib/contents/qe_bgs/output?ref=master
```

No pydsge, Dynare, sampler, optimizer, or MCMC command was run in D274.

