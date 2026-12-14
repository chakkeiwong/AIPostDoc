# D402 Node 001: Appendix L Source-Preferred Candidate Selection

Date: 2026-07-04 HKT

Node question: among the two D401 finite-mechanics Appendix L approximation
candidates, which candidate is more defensible as the next package-local
mechanics candidate under the printed Appendix L source?

Candidate A:

```text
d401_v2_forward_rp_qp
```

This candidate retimes the private-loan return-price relation:

```text
RP*rp(+1) = kappa_p*qp(+1) - RP*qp
```

Candidate B:

```text
d401_v5_forward_bbp
```

This candidate retimes the private-loan bank asset clearing row:

```text
bbp(+1) = bm
```

Verdict:

```text
D402_SOURCE_PREFERRED_CANDIDATE_NOMINATED
```

Selected source-preferred mechanics candidate:

```text
d401_v2_forward_rp_qp
```

Reason: Appendix L directly prints a private-loan price-yield relation after
L.1 and directly uses a forward-looking private-loan return/shadow-value object
in L.21. The D402 source comparison therefore prefers repairing the timing of
the private-loan return-price row. By contrast, `bbp(+1)=bm` is a useful pydsge
timing witness, but Appendix L does not print a separate forward
market-clearing law for the bank private-loan stock.

Claim boundary: this node selects a next mechanics candidate only. It does not
claim exact Appendix L author code, posterior convergence, Table L.8
replication, Figure L.16--L.17 replication, paper error, or final BGS
completion.
