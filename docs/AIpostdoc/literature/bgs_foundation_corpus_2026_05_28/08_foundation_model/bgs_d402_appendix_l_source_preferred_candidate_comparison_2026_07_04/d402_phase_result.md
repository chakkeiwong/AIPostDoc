# D402 Appendix L Source-Preferred Candidate Comparison Result

Date: 2026-07-04 HKT

Verdict:

```text
D402_SOURCE_PREFERRED_CANDIDATE_NOMINATED
```

D402 compared the two D401 finite-mechanics Appendix L candidates against the
source-led Appendix L contract and changed-equation diffs.

Selected source-preferred mechanics candidate:

```text
d401_v2_forward_rp_qp
```

Retained numerical/timing witness:

```text
d401_v5_forward_bbp
```

The decisive distinction is source timing. `d401_v2_forward_rp_qp` changes the
private-loan return-price row, which is directly anchored by the printed
private-loan return relation after Appendix L.1 and by Appendix L.21's
forward-looking private-loan shadow-value content. `d401_v5_forward_bbp` also
passes finite mechanics, but its changed row, `bbp(+1)=bm`, is a pydsge timing
device for the bank private-loan asset stock; Appendix L does not print that as
a separate forward market-clearing law.

Primary artifact paths:

```text
run/d402_candidate_diff.tsv
run/d402_source_comparison_matrix.tsv
run/d402_candidate_selection_result.json
run/d402_stop_audit.tsv
```

Finite `get_ll` remains explanatory only. D401 recorded finite values for both
candidates, but D402 did not select by likelihood ranking.

Nonclaims: D402 does not establish exact Appendix L author code, posterior
convergence, Table L.8 replication, Figure L.16--L.17 replication, paper error,
or final BGS committee-submission completion.

Stop audit:

```text
D402_STOP_AUDIT_CONTINUE_REQUIRED
```

The overall goal final gates have not passed, no declared time frontier has
been exhausted, no senior-PI permission boundary is crossed, and D403 is a safe
next frontier. Therefore D402 is not a valid conversational stopping point.

Next frontier: D403 bounded source-preferred candidate robustness and
pre-posterior readiness diagnostic for `d401_v2_forward_rp_qp`, retaining
`d401_v5_forward_bbp` only as a timing witness/comparator.
