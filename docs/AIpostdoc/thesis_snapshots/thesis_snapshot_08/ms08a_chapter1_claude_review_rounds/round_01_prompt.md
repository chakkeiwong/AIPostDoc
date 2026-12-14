Your first line must be exactly ACCEPT or REJECT.
No preamble before the first-line verdict.

Review target:

```text
chapter1_source_accuracy_and_derivation_polish_review
```

Question:

Does the current existing Snapshot 08 Chapter 1 pass a bounded source-accuracy
and derivation-polish review against GK2013 and the accepted study-copy layer?
Reject if the patch invents equations, introduces source drift, worsens
readability, reintroduces audit/governance/status prose, expands BGS instead of
polishing the GK2013 foundation, or overclaims thesis/executable progress.

Artifacts to inspect:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08_rendered_text.txt
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/build_log.txt
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/ms08a_chapter1_source_accuracy_derivation_polish_delta.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/ms08_chapter1_polished_annotated_gk2013_reconstruction_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms08a_chapter1_source_accuracy_derivation_polish_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/04_text_extracts/gertler_karadi_2013_qe_1_2_3_pdftotext.txt
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/canonical_study_copy/canonical_equation_sequence.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/canonical_study_copy/annotated_source_equations.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/canonical_study_copy/typo_and_inconsistency_log.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/model_reconstruction.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/ms04_ms06_explanatory_delta_derivation_notes.md
```

Build context:

```text
latexmk exit code: 0
PDF: thesis_snapshot_08.pdf, 13 pages
rendered text: thesis_snapshot_08_rendered_text.txt, 825 lines
only duplicate frontmatter/mainmatter page-anchor warning observed
```

Reject unless the live Chapter 1:

- remains reader-facing prose, not an audit/governance report;
- keeps raw source IDs, code IDs, typo logs, and audit metadata out of the body;
- preserves GK2013 order and notation by default;
- uses source-facing citations around nontrivial displayed equations;
- handles `X`/entering-banker transfer notation honestly against GK2013;
- explains the source-specific meaning of "excess return";
- keeps the relative spread relation source-faithful and placed after the purchase-effect logic;
- includes fiscal/central-bank budget closure without making it the main mechanism;
- includes LSAP cost/resource and source-style labor-market closure;
- keeps distinct private-security and bond LSAP shares with an ambiguity note;
- does not expand BGS extension material beyond a bounded handoff;
- does not claim executable validation, posterior/likelihood/MCMC/HMC work, thesis finality,
  Snapshot final readiness, empirical replication, or product capability.

Your review must include:

1. concise verdict rationale;
2. checklist table for the reject-unless bullets;
3. exact source-fidelity weaknesses if any;
4. if REJECT, exact files/sections to patch;
5. if ACCEPT, exact non-claims that remain.

ACCEPT may certify only local Chapter 1 source-accuracy and derivation polish for this micro-step.
It must not certify final thesis progress, Snapshot 08 final readiness, executable validation, BGS
empirical replication, posterior/likelihood work, or AI-PostDoc product capability.
