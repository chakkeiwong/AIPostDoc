# Final v11 source-package execution review

The manuscript build package passes the inspected reproducibility checks. This is an independent review of root’s executed build and verifier, plus direct archive/input/record checks; no model or sampler was run.

Archive SHA256: `084ee4fa7fe6b9177ad0d1f22bdd4fdf337af1067a8ca49f9060632befaf4890`.
Frozen PDF: `dfd10087ef7dd7aced5763678ce002520173c16f9dd19a08a944975b7e0a8ce5`.
Rebuilt PDF: `b86d155692d60c4a04d7280d09ee9029d90fbdf0b458e10b910d05ef8603d194`.

All 73 archived file hashes were independently checked: 53 frozen source/wrapper files and 20 image inputs. The build uses 59 of them; the other 14 are identified inactive TeX. The archive contains no build outputs, auxiliary files or symlinks. Independently parsing the saved `.fls` recovers exactly the 59 expected project inputs inside the extracted bundle, 231 installed TeX inputs, and no missing inputs or original-repository leakage. The script starts from a new extraction/output directory and executes the bundled `sh build.sh`.

The clean build exits 0. Both retained PDFs have 549 pages; every extracted page text and the normalized bookmarks, page labels and links compare exactly. The full-page 72 dpi raster comparison code was read; its 549 complete passing rows were inspected, and hashes for pages 1, 195, 230, 426 and 549 were independently reproduced. This review does not claim a second full549-page raster run. The byte hashes differ; reproducibility here concerns the recorded text, navigation and rendering in TeX Live2026/PyMuPDF1.27.2.2. The log has zero overfull boxes, no warnings and16 underfull diagnostics.

Attempt1 remains recorded as a verifier environment assumption failure: its allowlist omitted the actual TinyTeX installation. Attempt2 obtains that specific installed root from `kpsewhich`; it does not relax project-input containment or expected-hash matching. The successful clean rebuild supports the manuscript package, not the corrected economic model’s execution.

| Item | Disposition |
|---|---|
| PK02 | Closed: archived dependency closure and frozen-source identity directly checked. |
| PK03 | Closed: clean build and no original project leakage checked. |
| PK04 | Closed for the recorded environment and72dpi comparison. |
| PK07 | Closed: README explicitly describes a manuscript source/build bundle, historical figures, separate repository review/corpus records and no scientific rerun. |
| PK01 | Disclosure resolved; stronger original program obligations remain incomplete. |
| PK05 | Closed: final changed-page union and all105folio-only carries directly checked. |
| PK06 | Closed: durable PDF/archive/images, current delivery records, links and hashes verified. |

The corresponding JSON preserves file checks, proof inputs, direct comparison scope and hashes. A clean package cannot certify mathematical or source truth, whole-document human comprehension, scientific-result replication, or release approval.

## Final navigation and changed-page supplement

The v10 actual inspection union contains93unique pages and covers all67changed body pages. The105other full-page differences arise solely from the shifted printed folio. Every one was independently compared after whitening only its recorded folio rectangle: all remaining72dpi pixels match, and every new printed label is the old label plus1. The v11 actual inspection union covers all15changed full pages; the other534are exact full-page carries. This supplements the full distributed v9continuous reading and closes PK05. It does not create new substantive reading or equation reconstruction.

## Coverage disclosure and durable evidence supplement

The final coverage index’s93segments concatenate exactly to v9pages1–548, with at most6pages each; all549final-page rows are present. The record explicitly says the original exhaustive equation/source-substitution obligations and a new literal549-page v11read remain incomplete. PK01’s disclosure is resolved, but its stronger program-completion obligation is not passed.

The release directory now contains the exact verified archive and frozen PDF. All1141durable image file hashes, mapping1196original temporary paths, were independently verified. The current final manifest, execution record, README and result note have now been inspected. Their local links resolve; archived/frozen identities and all53live candidate and54protected baseline hashes agree. PK06 is closed.

## Final disposition

All manuscript-package and final-page-accounting checks are complete. PK01 is explicitly `disclosure_resolved_original_program_obligations_incomplete`: exhaustive per-equation/source-substitution records and a new literal final-v11read remain unperformed. The reviewed delivery language preserves that distinction and does not claim complete execution of every original master-program requirement. Human comprehension and final release acceptance remain open. This review is now frozen.
