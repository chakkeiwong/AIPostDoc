# BGS Domain-Reader Rewrite Repository Reset Memo

Date: 2026-07-29

## Restart state

The restart point is the current domain-reader report, not one of the earlier
draft routes:

- Reader-facing TeX: `docs/AIpostdoc/finalBGS/bgs_domain_reader_rewrite_2026_07_28/bgs_domain_reader_rewrite.tex`
- Reader-facing PDF: `docs/AIpostdoc/finalBGS/bgs_domain_reader_rewrite.pdf`
- Baseline source and PDF used for the preservation comparison:
  `docs/AIpostdoc/finalBGS/bgs_domain_reader_rewrite_baseline_2026_07_28/`
- Deletion and suppression decision: `docs/AIpostdoc/finalBGS/bgs_domain_reader_rewrite_2026_07_28/deletion_and_suppression_audit_2026_07_29.md`
- Build and hash record: `docs/AIpostdoc/finalBGS/bgs_domain_reader_rewrite_2026_07_28/final_build_and_hash_manifest_r11.md`

The current source has 15,160 lines and the compiled report has 415 pages.
The recorded SHA-256 values are:

| Object | SHA-256 |
| --- | --- |
| Current TeX | `670d870d2a3718bf0aa64bafa8e54cdf5f4b402321130d76cf67ed591fde61ef` |
| Current PDF | `79ffc6f4f486de12e47e65fee4dc9d8dc62b1f45e832511db9ee48c0ec6c8375` |
| Frozen baseline PDF | `c1b914cc972547332e77cb55de5be83e08992a4109321b2380fa9bc03786de2b` |

The report remains a reader-facing candidate pending an independent human
reader verdict.  The build and structural checks do not establish readability,
mathematical truth of every displayed equation, exact full-BGS recovery,
posterior convergence, or publication readiness.

## What the reset preserves

The current report source, all included TeX source fragments, the frozen
baseline inputs, the final PDF, and the human-readable preservation,
section-closure, language, transformation, rendered-page, and deletion audits
are tracked.  The canonical final machine snapshots are tracked only where
they support the preservation or claim boundary directly.  The durable Maliar
foundation corpus likewise retains source captures, source metadata, reading
notes, equation and derivation records, code-alignment reviews, and scientific
result notes.

## What the reset suppresses

Superseded BGS drafts, duplicate report PDFs, page images, contact sheets,
extracted page text, review-page directories, copied build diagnostics, and
duplicate inventories are ignored.  These files can be regenerated from the
tracked source and do not promote a scientific result or support a reader
claim.  The older provenance chronology is not silently presented as current
evidence: its disposition is documented in the deletion audit.  If a later
reader verdict needs a D379--D446 diagnostic, restore it as a compact,
reader-facing evidence-history appendix or as a named provenance source, not
by reviving an entire draft directory.

For the separate Maliar lane, provider mission state, discovery-campaign
bundles, extracted-audit caches, and orchestration scratch are ignored.  Their
durable source and scientific records remain available for restart.

## Hygiene policy

The `.gitignore` rules are deliberately path-specific.  They do not ignore
all PDFs, TeX, Markdown, JSON, or source code: a file stays visible when it is
the report, a source input, a durable source capture, a review record, or
evidence for a scientific claim.  Before future commits, check representative
paths with `git check-ignore -v` and require that `git status --short
--untracked-files=all` contains no accidental `??` files.

The skeptical preflight for this cleanup was:

1. A broad generated-file rule could hide claim-supporting TeX or audits.
2. Tracking every render and inventory would recreate the artifact wall and
   make the restart surface harder to read.
3. Narrow rules plus canonical final exceptions avoid both failures.

## Next scientific action

Do not start another broad rewrite or summarize the report into a shorter
document.  The next action is an independent human continuous read of the
current 415-page artifact against the teaching standard.  If that read finds a
specific derivation or transition defect, repair that location while keeping
the current source and deletion audit as the baseline.  If it asks for unique
historical diagnostics, add only the targeted evidence-history appendix
described above.
