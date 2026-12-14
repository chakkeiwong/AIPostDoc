# Full Real-Life Case Study: BGS Three-MCP Research-Salvage Pilot

This directory is the durable, auditable fixture for the BGS real-life case study. It exists so a
future agent can repeat the reasoning audit without relying on `/tmp` artifacts.

The purpose of the case study is not to repair the BGS paper or debug `pydsge`. The purpose is to
learn how ResearchAssistant, MathDevMCP, DynareMCP, and future research-agent tooling should support
forensic reconstruction of unreliable macro-finance research artifacts.

## Contents

- `00_sources/`: primary evidence fixtures, including the BGS PDF, YAML/model witnesses, final CSV,
  static data script, pydsge documentation snapshots, and GitHub metadata snapshots.
- `02_phase_plans/`: governing plans and standards for the real-life pilot.
- `03_research_dossiers/`: Phase 10a research dossiers.
- `04_proposition_packets/`: curated local proposition packets admitted as subclaims.
- `05_candidate_mods/`: diagnostic Dynare `.mod` branch portfolio and scorecards.
- `06_tool_design_lessons/`: MCP gap notes.
- `07_research_agent_templates/`: anti-drift, forensic tree-search, and post-doc research-agent
  behavior notes.
- `08_reports/`: pilot reports and validation summaries.
- `09_review_loops/`: Claude/Codex review loop outputs.
- `10_final_latex/`: current blocked thesis-dossier LaTeX/PDF draft.
- `11_process_logs/`: core machine-readable ledgers and trace logs.

## Read Order For Reconstructing Trial 1

1. Start with `08_reports/trial1_ai_postdoc_experiment_record_2026-05-17.md`. This is the canonical
   experimental record and includes the success criteria, vetoes, pilot-level decision table,
   per-failure execution matrix, Trial-2 protocol, and tool requirements.
2. Read `08_reports/final_pilot_report.md` for the narrative final status. Treat it as a status
   report, not as a thesis-grade result.
3. Read `00_sources/source_manifest.md` and inspect `00_sources/` to verify the durable evidence
   fixture.
4. Read `07_research_agent_templates/ai_postdoc_process_failure_ledger_2026-05-17.md` for the
   failure taxonomy and governing lessons.
5. Read `07_research_agent_templates/ai_postdoc_remedy_outcome_ledger_2026-05-17.md` for the
   original-failure/remedy/outcome record.
6. Inspect `05_candidate_mods/` only as diagnostic branch evidence. Do not treat any candidate
   `.mod` file as a corrected model.
7. Inspect `03_research_dossiers/`, `04_proposition_packets/`, and `09_review_loops/` to see why
   the thesis-grade chapter gate remained blocked.
8. Treat `10_final_latex/` as a blocked evidence dossier. It is useful for audit, but it is not a
   thesis-grade monograph.

## Claim Discipline

Current status:

- useful BGS economic idea: plausibly salvageable;
- corrected full BGS model: not established;
- implementation-ready Dynare `.mod`: not established;
- production data contract: not established;
- TFP/likelihood readiness: not established;
- thesis-grade final report: not established.

The most important methodological update is that Phase 10a is now research-first. Blocked is not a
first response; blocked is a conclusion after attempted evidence collection, derivation, hypothesis
testing, and proposition writing.

The Trial-1 failures and attempted repairs are recorded in two companion ledgers:

- `07_research_agent_templates/ai_postdoc_process_failure_ledger_2026-05-17.md` records the
  failure taxonomy and governing lessons.
- `07_research_agent_templates/ai_postdoc_remedy_outcome_ledger_2026-05-17.md` records original
  failures, proposed remedies, remedy outcomes, success parts, and still-failed parts.

## Primary Source Fixture

The BGS PDF is intentionally included because without the primary paper future agents cannot audit
equation extraction, page references, transcription errors, or proposition packets.

See `00_sources/source_manifest.md` for hashes, provenance, and reuse caveats.
