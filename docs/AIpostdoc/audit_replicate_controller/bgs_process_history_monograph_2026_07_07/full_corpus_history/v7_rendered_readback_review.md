# V7 Rendered Readback Review

Date: 2026-07-08

Document reviewed:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v7.pdf
```

Text extract:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v7_pdf_text.txt
```

## Verdict

```text
V7_RENDERED_READBACK_PASS_WITH_LIMITS
```

V7 is a material worked-example expansion over V6. It is still a checkpoint,
not the eventual 100--200 page memoir and not the final BGS scientific report.

## Rendered Artifact Checks

| Check | Result |
| --- | --- |
| PDF build | Pass. `latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_replication_bumpy_ride_monograph_v7.tex` built a 63-page PDF. |
| Text extract | Pass. `pdftotext` created `bgs_replication_bumpy_ride_monograph_v7_pdf_text.txt`. |
| V6-to-V7 source delta | Pass. V6 TeX: 2,161 lines. V7 TeX: 2,386 lines. |
| V6-to-V7 rendered-word delta | Pass. V6 text: 18,370 words. V7 text: 20,075 words. |
| V7 framing | Pass. Rendered title and candid note identify V7. |
| Worked-example headings | Pass. All five required worked examples appear in the rendered text. |
| Overclaim scan | Pass with boundary language. Hits for final BGS truth, exact Appendix I--L, posterior convergence, exact OBC, and product readiness occur as explicit nonclaims or boundaries. |
| Build warnings | Pass with limits. Overfull boxes from long displays were repaired. Remaining warnings are underfull boxes in a long section heading and compact cross-reference appendix table. |

## Worked Examples Present

1. `Worked example: a stop that looked polite and was still wrong`
2. `Worked example: comparing active-CBL candidates`
3. `Worked example: from matching columns to matching likelihoods`
4. `Worked example: why the OBC arrows are not automatic`
5. `Worked example: Appendix K as a best-reconstruction case`

## Persona Readback

### Senior PI

Can retell the practical governance lesson more clearly than in V6: a clean
local close record is not a valid stop when the declared endpoint is larger,
safe source-backed frontier nodes remain, no decision boundary has appeared,
and the budget frontier has not been reached.

Remaining senior-PI gap: V7 is still a process-history checkpoint, not a full
memoir-scale reconstruction of the whole BGS project.

### First-Year PhD Student

Can follow the active-CBL and OBC examples more concretely. The CBL example
distinguishes current-code zero, total-incentive zero, full bank-dynamics
zero, and low-active restricted liquidity. The OBC example distinguishes
finite path, accepted approximation, and exact structural validation.

Remaining student gap: more diagrams would help. The text examples are clearer
than V6, but a final memoir version should include simple visual schemas for
candidate trees, bridge contracts, and OBC regime validation.

### Future Tool Developer

Can translate the worked examples into controller checks:

- invalid-stop check with endpoint/frontier/boundary/budget fields;
- active-CBL candidate comparison protocol;
- pydsge-Dynare bridge object chain from columns to likelihood;
- OBC claim-class ladder;
- Appendix K best-reconstruction schema with target, route, candidate,
  discrepancy, blocker, and falsifier.

Remaining tool-developer gap: V7 is prose. It does not yet define JSON schemas,
CLI commands, or automated validators for those checks.

### Skeptical Reviewer

Can see that V7 did not use worked examples to promote forbidden claims. The
examples state limits: lead restricted surface is defensible but not full CBL
authority; pydsge-Dynare same-surface agreement is strong but narrow; OBC is
accepted approximation, not exact validation; Appendix K is best
reconstruction, not exact replication.

Remaining skeptical-reviewer gap: detailed provenance remains in sidecars, by
design. V7 improves explanation but does not replace the scientific report or
artifact-level audit trail.

## Decision Table

| Decision | Status |
| --- | --- |
| Accept Phase 19 as a material V7 checkpoint | Accepted with limits. |
| Claim the 100--200 page memoir is complete | Not accepted. |
| Claim final BGS scientific truth | Forbidden and not claimed. |
| Next justified action | Decide Phase 20 architecture: continue one monograph toward 100--200 pages, or split into process-history memoir plus tool-design manual. |
