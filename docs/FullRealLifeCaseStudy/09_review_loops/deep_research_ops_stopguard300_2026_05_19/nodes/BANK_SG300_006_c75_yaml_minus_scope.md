# BANK-SG300-006: C.75 YAML-Minus SDF Candidate Scope

Date: 2026-05-19
Operation id: `OP-006`
Selected node: `CH-BANK-C75-SOURCE-TEX-WITNESS-02`
Primary node: `BANK-SG300-C75`
Target chapter: Banking mechanism
Review target: `documented_candidate_model`

## Research Question

Can the YAML-minus C.75 world be committed as a documented candidate model without claiming a final
paper typo?

## Evidence

- Banker value primitive uses the household multiplier ratio:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1997-2005`.
- YAML C.75 has negative lagged deposit-return contribution:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:63-64`.
- Banking proposition packet proves the SDF identity contribution:
  `docs/FullRealLifeCaseStudy/03_research_dossiers/banking_c71_c75_c76_c77/proposition_packet.md`.
- Stopguard150 reranking:
  `nodes/BANK_DEEP_15_c75_source_generation_worlds_v2.md`.

## Candidate Scope

The candidate world states:

```text
If C.75 uses the household SDF ratio implied by Lambda_t/Lambda_{t-1} * R^d_t = 1,
then the lagged deposit-return contribution is -OM*rd(-1), matching YAML.
```

## Claim Delta

The YAML-minus C.75 branch is documentable as a coherent SDF-ratio candidate world. The rendered
paper plus sign remains a surviving source witness, so final typo/paper-error claims remain blocked.
