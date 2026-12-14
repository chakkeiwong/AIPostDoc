# D445 Phase 02 Result: PDF Build And No-Overclaim Audit

Date: 2026-07-06 HKT

Verdict:

```text
D445_PHASE_02_PASS_PDF_AUDIT
```

Build result:

```text
pdf = docs/AIpostdoc/thesis_snapshots/bgs_d445_final_committee_closure_2026_07_06/bgs_human_derivation_monograph_d445.pdf
pages = 308
created = 2026-07-06 22:31:15 HKT
pdf_sha256 = 75dc2a728f44a9acfff56d042c6964f3fcd3864b229165f43304403d7bd441b5
tex_sha256 = 3eff94caed6e9a17af94a40f5e4d533af350471d0ba19dc3fd7a8d6fd26b72e5
text_extract_sha256 = 8390e0df678da2353f6d7bd4acbc99c4fcd5a93f29e0d9e7fa48d13ccfc4f70c
```

Rendered text checks found:

- `D445 Final Committee-Submission Closure`;
- `Closure Matrix In Words`;
- `Seven Closure Decisions`;
- `Evidence Exhaustion Standard`;
- Appendix I--L closure qualified by current public/package-local evidence and
  best-available reconstruction.

No-overclaim audit:

- Targeted forbidden positive claims were not found.
- Hits involving final full-BGS, exact OBC, posterior convergence, paper error,
  and Appendix I--L were negative/nonclaim sentences.

Build caveat:

The PDF has inherited overfull warnings from older sections. The D445-specific
dense table overfull was removed by converting the in-PDF closure matrix into
enumerated prose.
