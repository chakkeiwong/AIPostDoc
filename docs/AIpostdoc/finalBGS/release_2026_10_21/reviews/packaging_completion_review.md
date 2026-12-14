# Packaging and completion review

Reviewer: `coverage_plan_review`. Date: 2026-10-22. Scope: read-only challenge
of the proposed source bundle, clean rebuild and closing claims. This review
does not execute the package build, alter the manuscript, or supply another
whole-volume reading. Only this review record is edited.

The proposed repository-relative source bundle is suitable for delivering an
**agent-reviewed release candidate with human acceptance pending**, subject to
the concrete checks below. It does not establish completion of every obligation
in the master program as currently written. Packaging is still planned at this
inspection; a proposed clean rebuild is not a completed reproducibility check.

## Evidence checked

The frozen v8 PDF has 548 pages and SHA256
`10f7717d9d73eb1b319227b2a2e181838eb030d141d774c602b0a57e08eb729c`.
I recomputed that hash and all 53 wrapper/source hashes in its manifest; none
mismatched. The frozen sources, PDF and build auxiliaries are ordinary files,
not links into temporary storage. The build log records pdfTeX
3.141592653-2.6-1.40.29, TeX Live 2026 and LaTeX2e 2025-11-01.

Resolving and deduplicating project inputs in the v8 `.fls` gives 59 actual
project dependencies: 39 TeX files including the wrapper, 19 corpus PNG files
and one release-local figure PDF. The proposed package's figure count agrees
with this observed closure. The 53 frozen source hashes also include inactive
files; they are preservation evidence, not 53 separately compiled inputs.

The v5/v8 maps bind both PDF hashes. They report 510 identical body-text pages
and 508 identical full-page rasters at 72 dpi, with 40 differing renderings.
`final_delta_review.md` records root's actual inspection of PDF231 and258–272;
the early and late independent follow-ups were still separate outstanding
records at this inspection. The completed late v5 record now explicitly
accounts for all 83 required changed-page images and 120 exact body-text/raster
carries from the continuous v4 reading. Its cropped equality excludes running
headers and folios; the v5/v8 full-page comparison does not retrospectively
fill that v4/v5 navigation gap.

## Findings and required dispositions

| ID | Finding | Required disposition |
| --- | --- | --- |
| PK01 | The master program's Phase 5 explicitly requires a complete continuous reading of the final candidate. The actual method is a complete distributed continuous v4 reading followed by repairs, dependency checks, later partial continuous readings and exhaustive delta/equivalence checks. The original per-unit ledger also remains incompletely populated. | State the actual method and the remaining agent-verifiable obligations plainly. Do not claim the master program is fully completed as written, a fresh final whole-volume reread occurred, or every equation/prose row passed. The human-acceptance-pending label alone does not disclose these separate gaps. If literal program completion is claimed, perform its outstanding work; do not silently weaken its acceptance test. |
| PK02 | The frozen v8 manifest hashes source files but does not itself record all 20 external image inputs. Their original relative paths depend on the surrounding repository. | Bundle all 59 resolved project build inputs, preserving the proposed relative layout, and hash their bundle locations. Copy frozen v8 sources rather than the mutable live tree. Resolve links when collecting dependencies and record the intended file contents. Including additional inactive frozen TeX is harmless if distinguished from compiled inputs. |
| PK03 | Building after extraction can still succeed while silently reading original repository paths or old auxiliary files. | Start from an empty isolated output directory; run the packaged `build.sh` from the unpacked tree; inspect the resulting `.fls`. Every project input must resolve inside the unpacked bundle, apart from newly generated outputs in its declared build directory. Only declared system TeX/font/package inputs may remain external. Preserve command, tool versions, exit status, warnings, project-input hashes and the rebuilt PDF hash. |
| PK04 | PDF bytes may differ because of metadata, while matching text alone misses layout, graphics and navigation. | Compare the rebuilt PDF against frozen v8 using exact extracted text, page count, bookmarks/page labels and full-page renderings. State render resolution and tool/version. A match at that resolution supports document-build reproducibility, not a claim of platform-independent byte identity or scientific-result replication. |
| PK05 | The final map detects 40 changed renderings; detection itself does not show that all were read or that substantive dependencies were checked. | Reconcile the union of actual root/early/late v8 inspection rows against all 40 pages and attach the final independent repair dispositions. Preserve old review hashes. Separately account for earlier navigation/layout changes carried from cropped v4/v5 comparisons. Do not carry a changed mathematical relation merely because most surrounding pages are identical. |
| PK06 | `build_manifest.json` still says `baseline_rebuild_only_candidate_pending`, and `execution_record.md` ends at integrated_v5. Some historical inspected-image paths remain under `/tmp`, for example the late v5 manifest. | Supply one current final build/completion record pointing to v8 and the package validation, while preserving historical records as history. Keep review reports, page maps, immutable PDFs/source snapshots and required render evidence durable. If images are regenerated instead of stored, supply the exact rendering method/version and demonstrate that the preserved PDF reproduces their recorded hashes. A temporary-path reference alone is insufficient durable evidence. |
| PK07 | A buildable manuscript bundle need not contain historical simulation inputs, author code/data, sampler state or all primary papers. | Describe the archive as a manuscript source/build bundle. Explain whether review records are bundled or repository-local, and identify the separate durable scientific evidence corpus. Do not call this a reproducible experiment package or imply that corrected model branches were executed. |

These are focused completion and packaging checks, not a request for another
controller, schema or review round. Root can complete the ready checks without
new user permission. An unresolved actual mathematical/source defect would
reopen manuscript repair; a bookkeeping omission should be repaired in the
delivery records without inventing review evidence.

## Bounded verdict

**Packaging design passes with the stated checks; package execution and final
review reconciliation remain to be evidenced.** The candidate can be presented
as `release_candidate_agent_reviewed_human_acceptance_pending` after those
checks, accompanied by explicit coverage limits. It cannot honestly be described
as a fully completed execution of every original master-program acceptance
requirement while PK01 remains. This distinction preserves the substantial
manuscript repairs and actual review evidence without turning either a successful
build or a transparent limitation into an error-free-release certificate.
