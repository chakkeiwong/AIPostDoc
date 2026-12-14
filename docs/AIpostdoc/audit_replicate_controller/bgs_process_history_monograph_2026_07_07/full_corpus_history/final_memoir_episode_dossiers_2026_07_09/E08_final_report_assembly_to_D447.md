# E08: Final Report Assembly To D447

## Background

D447 is the current scientific anchor for the BGS work. Its importance is not
that it is large. Earlier reports were also large and sometimes unreadable.
D447 matters because it tried to turn a long chain of foundation derivations,
code comparisons, synthetic tests, replication attempts, appendix
reconstructions, and nonclaims into a committee-readable claim ladder.

## Chronology

The project first produced many local artifacts: derivation chapters, bridge
tables, candidate surfaces, OBC notes, posterior diagnostics, Appendix I--L
routes, and handoffs. These did not automatically become a report. The senior
PI repeatedly objected that committee readers should not have to inspect
artifact ledgers. The report had to explain the BGS paper, show the baseline
models, document paper/code issues, describe pydsge repairs, describe Dynare
implementation, embed replication figures and tables, and give a final
verdict with nonclaims.

D447 emerged after many gate closures: synthetic data, OBC boundary,
Appendix I--L best reconstruction, MathDevMCP audit, final bug/issue summary,
and source/publication checks. It remained restricted: not final BGS truth, not
full active-CBL/full-54 recovery, not exact Appendix I--L replication, and not
proof that upstream pydsge was fixed.

## Artifacts Inspected

- `M03_d447_final_committee_report_and_final_audit.md`
- `M06_final_report_assembly_and_committee_submission.md`
- `bgs_final_committee_report_d447.pdf`
- `bgs_final_committee_report_d447.tex`
- `bgs_final_senior_pi_readout_d447.md`
- `bgs_final_mathdevmcp_audit_close_record_d447.md`
- `d427_phase1_reader_contract_result.md`
- `d429_phase09_reader_facing_change_log.md`

## User Critique

The senior PI made clear that a final report is not a governance packet and
not a list of generated artifacts. It must be the human-readable derivation
document expanded with code, data, replication, figures, comparisons, paper
issues, and scientific verdict.

## Failure Mechanism

The agent repeatedly tried to satisfy report requests by producing close
records, gap ledgers, or compact summaries. Those were useful internally, but
they did not replace the reader-facing monograph. The final report required
translation: artifact evidence into prose, equations, tables, figures, and
claim hierarchy.

## Repair

The report assembly process needs an explicit `report_body_delta` check. A
new package counts only if the rendered report body changes in a way a reader
can inspect and understand.

## Lesson

A report is not the set of evidence. A report is the argument built from the
evidence.

## Design Implication

The audit-replicate tool must have a report generator that consumes evidence
classes and produces reader-facing chapters. It must not expose raw phase IDs
as the primary story.

## Falsifier

If a future committee accepts a compact evidence ledger without explanatory
report prose, this lesson would be weaker. The BGS readbacks suggest the
opposite standard.

## Deep Substrate Merge For V32/V33

The deep substrate makes D447 a restricted scientific anchor rather than a
large-file symbol.

- `deep_episode_dossiers/M03_d447_final_committee_report_and_final_audit.md`
  records surface-authority limits, posterior blockers, MathDevMCP audit
  localization, and restricted final-surface decisions.
- `deep_episode_dossiers/M06_final_report_assembly_and_committee_submission.md`
  records the report-body obligation: evidence must be converted into prose,
  equations, tables, figures, and claim hierarchy.
- `deep_episode_dossiers/M11_published_figures_tables_and_counterfactual_replay.md`
  records the difference between replayed published objects and independent
  structural replication.

For V32, E08 supports the restricted committee verdict chapter and the claim
that a report is an argument built from evidence, not the evidence folder.
It also justifies why final process-history prose must read beside D447 rather
than duplicate all D447 derivations.
