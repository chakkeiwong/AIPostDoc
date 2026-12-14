# D340 Phase Result: Committee D338-D339 OBC Integration

Verdict: `D340_COMMITTEE_D338_D339_OBC_INTEGRATION_ACCEPTED`

D340 integrated the D338-D339 OBC boundary into the committee monograph and
rebuilt the PDF. The report now says that the same-object input contract is
accepted: the nonzero D286 pydsge initial state maps into Dynare declaration
order, the Dynare vector has the right length and is injected before
`occbin.solver`, and the pydsge residual shocks match the generated Dynare
surprise-shock values. It also says that this does not rescue the full path:
D339 rejects full-path approximation promotion because the h185 periodic-cycle
diagnostic differs materially from pydsge and fails the declared five-percent
headline path-scale rule.

Updated PDF:
`docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.pdf`

Rendered PDF status: 282 pages, built successfully on 2026-07-02.

Rendered-text checks:

- Found new D338/D339 wording in the extracted text.
- Found no stale "next step must map the D286 initial state" wording.
- Found no stale "not yet been mapped into the Dynare OccBin path" wording.

Nonclaims: no final BGS replication, no exact full-path OBC validation, no
accepted full-path approximation, no structural QE/CBL effect-size validation,
and no published-paper error accusation.
