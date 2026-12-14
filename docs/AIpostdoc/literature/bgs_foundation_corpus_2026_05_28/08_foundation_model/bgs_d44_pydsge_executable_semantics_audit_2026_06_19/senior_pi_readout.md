# D44 Senior-PI Readout

Date: 2026-06-19

D44 found the key semantic issue after the successful pydsge 10-step run.

D43 did run the official BGS pydsge author-code lane, but that lane is not the
same branch world as our planning-leading Dynare candidate. The pydsge YAML
encodes:

```text
L64-A / L68-B / EQ8-A
```

The planning-leading Dynare candidate is:

```text
L64-A / L68-A / EQ8-A
```

So the mismatch is **L68**. The official pydsge YAML uses total `k,b` in the
new-bankers net-worth row; the source-static planning-leading candidate uses
bank-held `kb,bb`.

This means D43 is useful, but it should be interpreted correctly: it proves that
the official pydsge YAML lane can run a short stored sampler pilot. It does not
validate `cand_l64a_l68a_eq8a` as written and does not settle the final BGS
model.

Next major debugging decision: D45A should decide whether we continue on the
author-code replication lane (`L64-A/L68-B/EQ8-A`) or build a branch-preserving
pydsge L68-A variant/alignment plan before comparing pydsge evidence to the
planning-leading Dynare candidate.
