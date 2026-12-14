# DATA-DEEP-06 Packet: Diagnostic Measurement-Covariance Candidate

Date: 2026-05-19
Primary node: `DATA-OBC-DEEP-01`
Child node: `CH-DATA-MEASUREMENT-COV-MATERIALIZE-01`
Target chapter: Data, measurement, and likelihood diagnostics
Target class: `chapter_package`

## Operation Summary

This operation materializes a diagnostic measurement-error covariance candidate from the local final
CSV using the paper's stated measurement-error policy. It is not a production likelihood object. It
is a chapter diagnostic that converts a policy witness into numeric candidate entries and preserves
the remaining state-space blockers.

## Source Witnesses And Command

- Policy witness:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DATA_DEEP_04_measurement_error_policy_packet.md`.
- Final CSV:
  `docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv`.
- Command:

```bash
awk -F';' 'NR==1 {for(i=1;i<=NF;i++){idx[$i]=i}; split("GDP Cons Inv Lab Infl Wage FFR CB_Bonds_10Y CBL CB_Loans GZSpread", vars, " "); next} NR>1 {n++; for(j=1;j<=11;j++){v=vars[j]; x=$(idx[v])+0; sum[v]+=x; sumsq[v]+=x*x}} END {print "observable,n,mean,sample_variance,measurement_variance_policy"; for(j=1;j<=11;j++){v=vars[j]; mean=sum[v]/n; var=(sumsq[v]-sum[v]*sum[v]/n)/(n-1); scale=(v=="FFR"?0.0001:0.01); printf "%s,%d,%.10g,%.10g,%.10g\n", v,n,mean,var,var*scale}}' docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv
```

## Candidate Diagonal Entries

| Observable | n | sample variance | policy measurement variance |
| --- | ---: | ---: | ---: |
| GDP | 187 | 0.5747231515 | 0.005747231515 |
| Cons | 187 | 0.2360227534 | 0.002360227534 |
| Inv | 187 | 7.989459346 | 0.07989459346 |
| Lab | 187 | 12.14529943 | 0.1214529943 |
| Infl | 187 | 0.3708033975 | 0.003708033975 |
| Wage | 187 | 0.5428135157 | 0.005428135157 |
| FFR | 187 | 1.006221402 | 0.0001006221402 |
| CB_Bonds_10Y | 187 | 12.93421455 | 0.1293421455 |
| CBL | 187 | 0.8013024501 | 0.008013024501 |
| CB_Loans | 187 | 11.79565846 | 0.1179565846 |
| GZSpread | 187 | 0.05480026619 | 0.0005480026619 |

## Claim Status

| Claim | Status |
| --- | --- |
| diagnostic diagonal measurement covariance from final CSV | `materialized_candidate` |
| production measurement covariance | `blocked` |
| likelihood/filter readiness | `rejected_current_evidence` |
| exact estimation sample/vintage parity | `blocked` |

## Remaining Blockers

- no solved-state order;
- no observation matrix;
- no runtime likelihood target;
- no raw-source/vintage parity;
- no missingness/drop-row audit beyond the existing final CSV.

## Chapter Readiness Delta

Data readiness improves from:

```text
measurement_error_policy_admitted_numeric_covariance_blocked
```

to:

```text
diagnostic_measurement_covariance_candidate_materialized_likelihood_blocked
```

This is thesis-useful because a reader can inspect the policy-implied scale while seeing exactly why
this is not likelihood readiness.
