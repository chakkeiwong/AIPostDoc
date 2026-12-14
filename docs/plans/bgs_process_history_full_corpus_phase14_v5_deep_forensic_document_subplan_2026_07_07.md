# BGS Process-History Phase 14 V5 Deep Forensic Document Subplan

Date: 2026-07-07

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Previous phase close:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase13_result.md
```

## Phase Objective

Write and build the V5 deep forensic process-history document from the Phase
10--13 evidence spine. V5 must be a human-readable narrative, not an artifact
dump. It must explain what the BGS replication exercise taught about building
an automatic audit-and-replicate controller, while preserving exact evidence
limits.

## Entry Conditions Inherited From Phase 13

- Phase 10 measured the coverage limits of the previous V3/V4 evidence spine.
- Phase 11 classified a 256-row stratified high-value reading queue and logged
  58 contradiction/surprise rows.
- Phase 12 generated 18 deep episode delta dossiers covering every
  Phase-11-touched macro episode.
- Phase 13 mapped all 14 Phase 11 lesson IDs into a saturation matrix and
  extracted concrete future-controller requirements.
- These entry conditions authorize a V5 rewrite. They do not authorize a claim
  that all 37k inventory rows were read line by line.

## Required Artifacts

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v5.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v5.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v5_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase14_result.md
```

Optional support artifact:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/build_phase14_v5_monograph.py
```

## Required Checks, Tests, And Reviews

- Inspect the V4 source structure and Phase 11--13 close records before
  writing.
- V5 must add reader-facing coverage discipline: inventory enumeration versus
  direct reading versus episode synthesis versus lesson saturation.
- V5 must incorporate the Phase 12 deep-dossier deltas in prose for the major
  episodes: early governance, foundation and candidate tree, pydsge/Dynare,
  active CBL, OBC, posterior/synthetic validation, Appendix I--L, final D447
  surface, and future tool memory.
- V5 must integrate the Phase 13 controller requirements without turning them
  into a raw table-heavy appendix.
- Build the PDF with LaTeX.
- Extract PDF text.
- Run overclaim scans for phrases that would imply total corpus reading,
  final full-BGS truth, or product readiness.
- Run `git diff --check` on Phase 14 artifacts.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the deeper BGS artifact-corpus pass produce a more serious, evidence-grounded, human-readable process-history document than V4? |
| Baseline | V4 monograph plus Phase 11--13 evidence records. |
| Primary criterion | A built V5 PDF whose body materially incorporates Phase 11--13 findings and clearly states coverage limits. |
| Veto diagnostics | V5 claims literal reading of every generated file; V5 pads pages with raw artifact tables; V5 calls D447 final full-BGS truth; V5 treats runtime recovery as replication; V5 omits the distinction between exact replication, best reconstruction, and true blockers; PDF build fails. |
| Explanatory diagnostics | Page count, chapter/section delta, text extract, phrase scans, direct links to Phase 11--13 evidence sidecars, and common-sense readback notes. |
| Not concluded | Final BGS scientific truth, exact full-paper replication, product-ready automatic replication, universal lessons beyond this BGS evidence, or line-by-line reading of all 37k inventory rows. |
| Preserving artifacts | V5 TeX/PDF/text extract and Phase 14 result. |

## Forbidden Claims And Actions

- Do not claim all 37k inventory rows were directly read.
- Do not claim total historical absorption.
- Do not claim final full-BGS publication-grade replication.
- Do not claim a product-ready one-command audit-and-replicate tool.
- Do not claim Claude, Codex, MathDevMCP, pydsge, Dynare, or author code is an
  oracle.
- Do not use raw artifact inventories, TSV dumps, or long path lists as main
  prose filler.
- Do not edit BGS model/YAML/data/source files in this writing lane.

## Exact Next-Phase Handoff Conditions

Phase 14 may close only if:

- V5 TeX exists and contains material reader-facing changes relative to V4;
- V5 PDF builds;
- PDF text extract exists;
- scans show the document preserves coverage and claim boundaries;
- `phase14_result.md` records the objective delta, page count, checks, and
  remaining limits.

## Stop Conditions

Stop only if:

- Phase 14 artifacts and checks are complete; or
- LaTeX build fails in a way that cannot be repaired locally; or
- the evidence sidecars contradict each other in a way that changes the
  monograph verdict and requires senior-PI direction.

Invalid stops:

- the V5 TeX file exists but PDF was not built;
- the PDF builds but text/readback checks were not run;
- a few new paragraphs were added but the Phase 11--13 evidence did not enter
  the body;
- page count increased through appendices or artifact lists rather than
  explanation.

## Skeptical Plan Audit

Verdict:

```text
PHASE14_PLAN_PASS_WRITE_FROM_EVIDENCE_SPINE_WITH_NO_TOTAL_READING_OVERCLAIM
```

The main risk is fake forensic confidence: the artifact inventory is large,
but Phase 11 directly read a finite stratified queue. The repair is to make
coverage discipline a visible chapter-level lesson and to label 37k-row
enumeration separately from 256-row direct reading.

The second risk is fake length. The repair is to keep raw inventories in
sidecars and write explanatory prose only where it changes the reader's
understanding.

The third risk is turning the final D447 committee package into a stronger
claim than it was. The repair is to state D447 as restricted committee-report
closure with a lead candidate and nonclaims, not final BGS truth.
