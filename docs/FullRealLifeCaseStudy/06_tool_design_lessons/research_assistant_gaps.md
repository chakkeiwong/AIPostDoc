# ResearchAssistant Gaps From BGS Pilot

Evidence source: Phase 1 logs and artifacts.

## Blockers

- Python compatibility mismatch: `pyproject.toml` says Python `>=3.10`, but the CLI imports `tomllib`, which is only in the standard library from Python 3.11. On system Python 3.10, `ra doctor --matrix` failed before diagnostics. Hypothesis: add `tomli` fallback for Python 3.10 or raise `requires-python` to `>=3.11`.
- PDF metadata consensus overclaimed a title/author candidate from body text. Hypothesis: the PDF parser should prefer first-page title geometry/line position and expose a `metadata_confidence=low` payload without misleading `consensus_title`.

## High-Value Improvements

- Equation extraction needs a formal `equation_candidate_index` output with page/line provenance and explicit `needs_review` status. The current parser reports equation capability as unreliable, but users still need a structured locator.
- ResearchAssistant should expose a public-source hint extractor for URLs split across PDF line breaks, such as `https://github.com/gboehl/pydsge` appearing as `https://github.` plus the next line.
- Add a "manual transcription worklist" export for low-confidence mathematical PDFs: core appendix sections, equation labels, nearby text, and reviewer status fields.

## Documentation/User-Education Gaps

- The parser matrix correctly says it does not certify parser accuracy; the workflow docs should explain what to do next when only `pdftotext` is available.



## Phase 3b Observations - 2026-05-15T01:22:38+08:00

- Blocker/high value: PDF text extraction is sufficient for section and equation location, but not enough for review-grade macro-finance math transcription. A page-image-assisted equation review workflow is needed. Evidence: Phase 3b used page snippets plus rendered images for C.52-C.77 and Appendix A.
- High value: equation candidates should preserve PDF page, visual crop/page-image reference, and confidence fields directly, so downstream tools do not need to recreate page anchors.

## Phase 4-10 Research-Salvage Observations - 2026-05-15T08:47:52+08:00

- Blocker/high value: ResearchAssistant should support a "witness packet" export for bad-paper cases:
  paper text, page crop, equation candidate, confidence, nearby prose, and related-source hints in
  one machine-readable object.
- High value: ResearchAssistant should tag evidence as `witness_recorded`, `parsed_candidate`,
  `transcribed_candidate`, or `blocked_by_parser_quality` so downstream tools do not treat text
  extraction as mathematical truth.
- High value: the tool should make equation-crop review cheap enough that long equations such as
  C.76 can be reconstructed without hand-building page-image workflows.
- Guidebook need: users must be taught that paper extraction is a triage witness, not a correction
  engine.

## Phase 4 C.76 Page-Image Lesson (2026-05-15T14:12:00+08:00)

- High-value gap: ResearchAssistant needs an equation page/crop rendering workflow that can compare PDF visual layout against text extraction for long multi-line equations. In this pilot, rendering page 57 reclassified the apparent C.76 `gamma*theta` mismatch as a text-extraction artifact.
