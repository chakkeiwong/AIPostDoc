# WP1 Result: Durable Literature And Foundation Corpus

Date: 2026-07-29

Status: `SOURCE_SUPPORTED_WITH_PROVIDER_COVERAGE_GAP`

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next action | Non-claim |
| --- | --- | --- | --- | --- | --- |
| Accept the local primary foundation and official companion for WP2 | Passed: DOI/Crossref identity, supplied PDF, recovered companion notebook, and local source audits are present | Clear for source identity; broad provider closure remains blocked | Citation closure and technical inspection of competitors are incomplete | Run WP2 source-led equation reconstruction and WP3 local code alignment | No literature completeness, solver quality, convergence, HMC, publication, or product claim |
| Treat automated provider discovery as an access limitation | Not a promotion criterion | No scientific veto fired; provider routes are unavailable | Whether additional public sources would change candidate ranking | Preserve exact blocked reports and use bounded manual/source-grounded continuation | Provider absence does not mean the literature is absent |

## Evidence Completed

- `00_seed_papers/maliar2021_crossref.json`: trusted public Crossref identity
  record; DOI, title, authors, journal, volume, pages, and reference metadata.
- `03_code_and_replication_sources/pablo_winant-dl_notebook.ipynb`: public
  companion notebook recovered from the replacement QuantEcon gallery; hash
  recorded; not executed.
- `03_code_and_replication_sources/quantecon_notebook_gallery_readme.md`:
  durable access history showing the old Notes URL was retired and the gallery
  replacement.
- `04_text_extracts/maliar_pdf_audit/`: MathDevMCP PDF audit with explicit
  non-certifying parser boundary.
- `04_text_extracts/risky_debt_lecture_audit/`: MathDevMCP source-text audit of
  the local extension note.
- `05_pi_reading_notes/maliar2021deep_technical_reading_note.md`: PI-style
  technical reading note for the primary source.
- `corpus_manifest.jsonl`: six source/provenance rows with hashes, roles, and
  non-claims.
- `00_seed_papers/public_source_mission/`: ResearchAssistant explicit-seed
  mission and offline skeleton.
- `00_seed_papers/public_source_mission/public_metadata/`: capped arXiv-only
  metadata attempt, correctly blocked because arXiv was unavailable.
- `00_seed_papers/seed_campaign/`: broader provider attempt, correctly blocked
  because Crossref, OpenAlex, and Semantic Scholar were unavailable in the
  ResearchAssistant environment.

## Inference Status

| Evidence class | Status |
| --- | --- |
| Hard source-access screen | Passed for supplied PDF, DOI identity, and recovered notebook; provider coverage blocked |
| Mathematically supported ranking | Not evaluated |
| Descriptive source differences | Primary paper uses stochastic-gradient residual learning, AiO integration, and ergodic simulation; companion notebook demonstrates Euler/FB implementation |
| Foundation readiness | Ready for bounded source-led reconstruction, not ready for a complete literature survey |
| Next evidence needed | Equation inventory, estimator assumptions, source-to-code alignment, and competitor/source closure |

## Post-Run Red Team

Strongest alternative explanation: the local source and recovered notebook may
be sufficient for the specific baseline but omit a technically important
supplement or competitor method. The result would be overturned by a relevant
source showing that the proposed target or baseline is materially different.

Weakest evidence: broad citation closure is currently provider-blocked and the
official notebook has not been executed. The next smallest discriminating
artifact is the source-led equation/algorithm inventory plus local code audit.

