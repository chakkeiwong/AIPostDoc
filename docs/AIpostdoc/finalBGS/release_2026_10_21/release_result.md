# BGS release result

Date: 2026-10-22. Status:
`release_candidate_agent_reviewed_human_acceptance_pending`.

The reviewed master program produced a corrected 549-page candidate, a
verified source/build archive and the consolidated evidence linked below.
The original August PDF and its recorded source files remain unchanged.
All identified manuscript findings have current dispositions; no known
named mathematical, source or essential-explanation blocker remains open.
This is a candidate deliverable. Not every stronger formal obligation in the
original master program was completed.

## The reported defects

| Original problem | Reader-facing correction | Final PDF location |
| --- | --- | --- |
| Equation 7.5 multiplies production by the log innovation | Uses `exp(epsilon_t^a)`, defines the positive productivity level and its log deviation, and connects the labor derivative to the subsequent log relation | PDF 125, printed 110, equation 7.5 |
| Unexplained hats beneath the resource constraint | Defines the local log deviations and the output-scaled spending deviation, then gives the first-order resource expansion and utilization coefficient | PDF 134–135, printed 119–120, section 7.5 |
| Equation 1.24 asserted from 1.23 without the argument | Shows CES demand differentiation, the profit product rule, insertion into the discounted objective and the nonzero rescaling that produces the first-order condition; expands the later Phillips-curve substitution | PDF 28–30, printed 13–15 |

The wider repairs address nominal versus real costs; feasible bank examples;
conditional expectations and news; inherited capital timing; investment-shock
normalization in both receiving equations; bank-held entrant assets; long-bond
payoff differentiation; additive liquidity at a zero reference; observation
units; filtering covariance; regime ties; and scientific interpretations of
historical computation. Definitions and conclusions were reconciled at their
repeated occurrences. Historical numbers retain the identity of the equations
and programs that actually produced them.

The issue register contains 299 named records: 208 initial entries and 91 later
findings, repetitions or completion requirements. That is not a count of 299
distinct defects. False alarms and superseded interpretations remain visible,
including the withdrawn household-clearing allegation RF04 and the corrected
C.25/C.77 source adjudication.

## Verification and its limits

| Ledger | Checked result | Remaining limit |
| --- | --- | --- |
| Mathematical integrity | Material repairs have source/derivation checks, selected exact algebra diagnostics and scoped independent witnesses. The three original defects are repaired in the actual PDF. | Not every equation was independently rederived; the full original per-equation rubric and imported-expression/substitution record are incomplete. |
| Source fidelity | Source equations, local deductions and historical code/results remain distinct. Official and working C.25/C.77 agree on bank-held lagged assets without a deposit-return factor. | The complete corrected economic system was not assembled or executed by this document task. |
| Reader comprehension | A complete continuous rendered v9 reading covered 548 pages; later reviews opened 93 unique v10 pages and 15 unique v11 pages. All changed pages and relevant dependencies have current evidence. A separate low-context reviewer read 138 pages and answered six comprehension questions; its findings were repaired. | Carries are explicitly recorded, not called new reads. No literal 549-page v11 reread or human comprehension/pleasure verdict is claimed. Repetition and long historical lists remain a pacing concern. |
| Typography and build | Final build has no overfull boxes or unresolved references/citations. Sixteen underfull layout diagnostics were retained after page inspection. The independent extracted-source build matches all 549 page texts, all 549 full-page RGB rasters at 72 dpi, bookmarks, page labels and links. | This proves manuscript build agreement in the recorded environment and resolution, not byte-identical PDFs across platforms or scientific-result replication. |

The final page index accounts for all 549 pages. It links 810 heading records,
1,449 display records and 3,826 prose records to the actual review chain, with all
37 ambiguous display locators resolved. These are navigation and coverage
records, not invented unit-level verdicts. Of the v9-to-v10 unchanged-body
carries, 105 had shifted folios; an explicit comparison verified that only the
correctly incremented page numbers differed. Tail segment entries paraphrased
prior exit states at 19 boundaries; their meanings were reconciled while the
original records remain intact.

Preservation review accounts for 1,327 normalized baseline-to-v5 spans plus two
include relocations, then 97 unique v5-to-v11 spans across 16 files. Each change has
a substantive disposition; no unexplained removed scientific content was
identified. These stage counts are not counts of distinct defects.

## Deliverables and reproducibility

- [Candidate PDF](bgs_release_candidate_2026_10_21.pdf), SHA256
  `dfd10087ef7dd7aced5763678ce002520173c16f9dd19a08a944975b7e0a8ce5`.
- [Source/build archive](bgs_release_source_2026_10_21.tar.gz), SHA256
  `084ee4fa7fe6b9177ad0d1f22bdd4fdf337af1067a8ca49f9060632befaf4890`.
- [Build manifest](build_manifest.json), [clean-build verification](build_evidence/integrated_v11_package_verification_attempt2/verification.json), and [independent package review](reviews/final_v11_packaging_review.md).
- [Issue dispositions](reviews/consolidated_issue_dispositions.md), [coverage and ordered Part/prefix synthesis](reviews/final_review_index.md), and [preservation reconciliation](reviews/final_preservation_reconciliation.md).

The archive includes 73 hashed inputs, of which 59 are actual project build
dependencies: 39 TeX files, 19 PNG figures and one PDF figure. It uses frozen source
and a repository-relative layout. The clean build ran `sh build.sh` after fresh
extraction outside the repository with no old auxiliaries. Its dependency log
contains only bundled project inputs, generated outputs and declared installed
TeX dependencies. It finished in 30.28 seconds with exit 0. The integrated build
finished in 28.67 seconds. Python 3.11.15, PyMuPDF 1.27.2.2 and TeX Live 2026 are
recorded in the verification manifest. PDF byte hashes differ because of build
metadata; page content and navigation match as stated.

The first package-verification attempt exposed a verifier environment
assumption: the actual TeX installation was under `.TinyTeX`, outside its
initial system-path allowlist. That attempt is retained. Declaring the actual
installation using `kpsewhich` fixed the verifier; the manuscript did not
require a repair or a new economic run.

Review reports, frozen versions, source evidence and hash-verified review
images remain in this release directory; the source archive is intentionally
a manuscript build package. Existing primary literature and scientific
witnesses remain under `docs/AIpostdoc/literature/`, with additional source
adjudication under `source_evidence/`. The delivery does not publish externally,
commit changes, install packages or execute new models, likelihoods or samplers.

## Decision and red-team assessment

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Deliver the agent-reviewed candidate | Same-manuscript repairs, full rendered coverage chain and reproducible source package are evidenced | No known named substantive manuscript defect remains; original exhaustive formal-record requirements are explicitly unfulfilled | Undetected errors remain possible; human comprehension and pacing have not been accepted | Read the candidate and provide the final human release verdict; reopen concrete findings in the same manuscript | Error-free mathematics, a completed universal equation audit, exact BGS replication, posterior convergence or human acceptance |

The strongest remaining alternative explanation is a shared interpretation
error missed by author and model reviewers. An exact source contradiction,
failed derivation, dependency mismatch or reproducible reader confusion would
reopen the affected passage and its dependents. The weakest evidence is human
readability and universal equation-level verification. The successful clean
build does not address those questions. The original program requirements are
retained, with this execution scope stated explicitly rather than silently
marked as passed.
