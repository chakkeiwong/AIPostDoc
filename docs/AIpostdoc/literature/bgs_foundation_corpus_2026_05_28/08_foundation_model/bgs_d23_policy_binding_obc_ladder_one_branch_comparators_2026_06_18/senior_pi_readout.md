# Senior PI Readout: D23

Date: 2026-06-18

D23 finally ran the constrained-rate/OBC ladder we needed after the branch-map
work. It used the planning-leading candidate plus one isolated comparator for
L64, L68, and EQ8.

The binding path is clean and branch-invariant in this selected set:

```text
m130, m140: nonbinding
m145, m150: one-period binding
m175, m200: three-period binding
```

All parser/runtime/extraction checks passed. The main branch difference is not
the OBC binding count; it is the financial path. L64-B still produces a much
larger financial response under the policy-binding ladder. L68-B is modest but
visible. EQ8-B is silent here, matching the earlier result that EQ8 needs direct
investment shocks to show up.

The next efficient move is a small combined-corner obligation check on the four
reserved candidates. If the combined corners preserve the same binding
transition, we will have a much stronger finite-family runtime map for a
readable debug report.
