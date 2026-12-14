# Industry-DSGE Dossier Readability And MathDev Skill Result

Date: 2026-07-18

Status: `BOUNDED_READER_INTERFACE_REPAIR_ACCEPTED_WITH_LIMITS_NO_BUILD`

## Outcome

The program produced and validated a reusable Codex skill,
`repair-scholarly-readability`, and used it to repair the canonical
industry-DSGE dossier's entry path and first mechanism slice. The repaired PDF
now presents the concrete fiscal sign puzzle on its first page, offers
decision-oriented reading routes, distinguishes accounting connection from
behavioral propagation, states the Leontief dimension and convergence contract,
and explains BCRM as a mechanism witness rather than a selected benchmark.

The repair is reader-facing body work, not metadata or governance work. Relative
to the frozen TeX baseline, it contains 169 inserted and 147 deleted lines in a
316-line delta. The underlying L4 ranking, PI decision, source set, and no-build
gate did not change.

## Governing Plan And Scope

- Plan:
  `docs/plans/industry_dsge_dossier_readability_mathdev_skill_program_2026_07_18.md`
- Canonical TeX:
  `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_literature_dossier.tex`
- Canonical PDF:
  `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_literature_dossier.pdf`
- Skill development path:
  `/home/chakwong/python/MathDevMCP/skills/repair-scholarly-readability/`
- Installed skill path:
  `/home/chakwong/.codex/skills/repair-scholarly-readability/`

The edited dossier scope was limited to the title/frontier/abstract interface,
printed contents and electronic navigation, reader guide, broad-problem
motivation, production-network common language, and BCRM opening exposition.
No later source disposition, candidate ranking, or decision text was rewritten.

## Run Manifest

| Field | Value |
| --- | --- |
| DynareMCP git commit | `8501da0fa1e233101f547ceffeade82705e2c7dd` |
| DynareMCP branch | `main` |
| MathDevMCP inspected commit | `97e0e73ec388eaea8ff8467aea58034c1707f19e` at plan time; concurrent unrelated work remained untouched |
| Environment | active Python `/home/chakwong/miniconda3/envs/tfgpu/bin/python`, Python 3.11.15 |
| MathDev backend | SymPy 1.14.0; post-repair audit resolved `mathdevmcp-backends` for auxiliary backend provenance |
| LaTeX | `latexmk` 4.88, pdfTeX 1.40.29, TeX Live 2026 |
| GPU status | N/A; no GPU action |
| Data version | N/A; no data or source execution |
| Random seeds | N/A; deterministic document/tool checks only |
| Wall time | N/A as one aggregate; focused commands completed locally, with the post-repair MathDev audit taking about 25 seconds |
| Baseline artifacts | `/tmp/industry_dsge_literature_dossier_before_readability.tex`, `/tmp/industry_dsge_literature_dossier_before_readability.pdf` |
| Baseline surface audit | `/tmp/industry_dsge_surface_before.json`, `/tmp/industry_dsge_surface_before.md` |
| Final surface audit | `/tmp/industry_dsge_surface_after_final.json`, `/tmp/industry_dsge_surface_after_final.md` |
| Focused MathDev audit | `/tmp/industry_dsge_readability_mathdev_after.json`, `/tmp/industry_dsge_readability_mathdev_after.md` |
| Rendered inspection | `/tmp/industry_dsge_skill_render_after_final/` and `/tmp/industry_dsge_key_pages_after.jpg` |
| Result file | this file |

## Commands Actually Run

The main verification routes were:

```bash
python3 /home/chakwong/.codex/skills/.system/skill-creator/scripts/quick_validate.py \
  /home/chakwong/python/MathDevMCP/skills/repair-scholarly-readability

PYTHONDONTWRITEBYTECODE=1 python3 \
  /home/chakwong/python/MathDevMCP/skills/repair-scholarly-readability/scripts/scholarly_surface_audit.py \
  docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_literature_dossier.tex \
  --pdf docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_literature_dossier.pdf \
  --output-json /tmp/industry_dsge_surface_after_final.json \
  --output-md /tmp/industry_dsge_surface_after_final.md

bash /home/chakwong/python/MathDevMCP/skills/repair-scholarly-readability/scripts/render_review_pages.sh \
  docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_literature_dossier.pdf \
  /tmp/industry_dsge_skill_render_after_final 1 12

PYTHONPATH=src python -m mathdevmcp.cli audit-math-document-rigor \
  /home/chakwong/python/DynareMCP/docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_literature_dossier.tex \
  --focus-label eq:leontief \
  --focus-label eq:domar \
  --focus-label eq:bcrm-production \
  --focus-label eq:bcrm-material \
  --validation-backend sympy \
  --response-mode detailed \
  --output-md /tmp/industry_dsge_readability_mathdev_after.md \
  --output-json /tmp/industry_dsge_readability_mathdev_after.json

latexmk -pdf -interaction=nonstopmode -halt-on-error \
  industry_dsge_literature_dossier.tex
```

## Reader-Facing Delta

### Front Door

- Replaced an 868-word, two-page audit-style abstract with a 233-word abstract
  organized around puzzle, evidence, recommendation, alternative, and nonclaims.
- Recast the frontier box as “the decision before the detail.”
- Reduced the printed contents from approximately six pages of sections and
  subsections to two pages of sections.
- Preserved 130 subsection PDF bookmarks through `bookmarksdepth=2` while the
  printed contents remains at `tocdepth=1`.
- Added explicit reading routes for the PI decision, economic mechanism,
  treatment timing, uncertainty alternative, and provenance.

### Motivation And Narrative

- Introduced the concrete recipient--supplier--customer procurement puzzle
  before enumerating abstract research-question components.
- Explained why a network maps relationships but cannot alone determine whether
  adjustment appears in quantities, relative prices, wages, or crowding out.
- Connected the opening mechanism discussion directly to the L4 fiscal decision
  without claiming the PI has selected it.

### Equation Exposition

- Declared `Omega` as a nonnegative `J x J` user-by-supplier matrix and `beta`
  as a `J`-vector.
- Stated `rho(Omega) < 1` as the sufficient condition under which `I-Omega` is
  invertible and the displayed Neumann series converges.
- Explained `I`, `Omega`, and `Omega^n` as own, direct, and length-`n` path
  exposure, respectively.
- Distinguished the Leontief inverse and Domar weights as accounting objects,
  not welfare measures or impulse responses.
- Marked gross-output/value-added equations as identities rather than causal
  models.
- Defined the principal symbols around the first BCRM consumption, production,
  materials, investment, and Rotemberg-cost displays.
- Added a direct transition explaining why BCRM is informative for mechanism
  comparison but cannot answer the fiscal treatment question.

## Descriptive Before/After Diagnostics

| Diagnostic | Before | After | Interpretation |
| --- | ---: | ---: | --- |
| PDF pages | 106 | 102 | Four front-matter pages removed; not by itself evidence of readability |
| Abstract words | 868 | 233 | Audit inventory replaced by a decision-oriented synthesis |
| TeX lines | 6,235 | 6,257 | Body explanation increased despite shorter front matter |
| Equation environments | 116 | 116 | No equation padding or deletion |
| Labels / unique labels | 115 / 115 | 115 / 115 | Label identity preserved |
| Ref-like commands | 19 | 23 | Important opening equations receive more explicit reuse |
| Missing reference targets | 0 | 0 | No reference regression |
| Duplicate labels | 0 | 0 | No label regression |
| Figures | 0 | 0 | No decorative figure added in the bounded pilot |
| Unlabeled equation environments | 8 | 8 | Existing later-slice audit candidates remain outside this pilot |
| Subsection PDF bookmarks | not separately frozen | 130 | Electronic detail navigation verified after a repair cycle |

The surface auditor's rough TeX word count remained essentially unchanged
because it is macro-sensitive and the repair moved explanation from the abstract
into the body. It is explanatory only.

## MathDevMCP Disposition

The focused post-repair audit covered 4 of 114 labeled equation rows. It reported
9 gaps, 9 proposals, 0 concrete repairs, and 9 diagnostic abstentions.

The useful initial signal was the Leontief inverse/shape/assumption problem. The
TeX repair addressed it through an explicit dimension contract and the standard
spectral-radius condition for the Neumann expansion. The post-repair label-local
audit nevertheless repeated the invertibility abstention because it did not
turn the preceding prose into a concrete obligation attached to the display.
This residual tool output is classified as a localization/formalization limit,
not evidence that the prose condition is absent.

The BCRM findings remained generic human-review requests and supplied no exact
replacement or certifying derivation. They were not applied as mathematical
edits. SymPy could not encode the matrix/LaTeX obligations under the conservative
router. No backend result certified the dossier, and none was claimed to do so.

This is the intended division of labor: MathDevMCP nominated a high-value
integrity question; human mathematical review supplied the precise statement;
the rendered-document workflow judged whether that statement was teachable.

## Cold-Reader Test

The following answers can be recovered from rendered pages 1 and 4--8 without
opening source papers or sidecars:

1. **Motivating puzzle:** a granular procurement treatment expands recipient
   and upstream-supplier activity but can contract downstream-customer activity
   after supplier prices and wages rise.
2. **Why a network is insufficient:** an IO matrix identifies direct and
   higher-order connections, while the response sign and incidence depend on
   information, prices, wages, mobility, market structure, and measurement.
3. **Leontief interpretation:** `I` is own exposure, `Omega` direct exposure,
   and `Omega^n` length-`n` paths; `rho(Omega) < 1` makes the Neumann series
   converge and implies invertibility of `I-Omega`.
4. **BCRM role and limit:** BCRM adds materials, investment inputs, sectoral
   prices, and factor reallocation to a quantitative monetary experiment, but
   changes the shock, timing, industry detail, and target relative to the fiscal
   response vector.
5. **Decision and prohibition:** the PI must select, revise, reject, or defer the
   integrated fiscal question versus the uncertainty alternative; no benchmark,
   DSGE/Dynare authoring, calibration, simulation, or estimation is authorized.

Verdict: `PASS_FOR_BOUNDED_OPENING_SLICE`.

## Four-Ledger Decision Table

| Ledger | Decision | Primary criterion status | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- | --- |
| Reader comprehension | Pass for the bounded opening | Five cold-reader questions are answerable from the repaired pages | No motivation, memo-only, or reader-route veto fired | Later source-by-source chapters remain dry and were not audited as one reader surface | Use the skill on one later mechanism chapter only if the PI wants continued editorial repair | Whole dossier readable |
| Mathematical integrity | Pass with limits | Leontief types, path meaning, convergence condition, and first BCRM symbol roles are explicit | No wrong-equation or reference veto found | Only 4/114 labeled equations received focused MathDev review; backend did not certify them | Prioritize equations by decision/mechanism importance in later passes | Document proof or complete equation audit |
| Source fidelity | Pass | No new source, ranking, result, or treatment claim was introduced | No source-result/local-inference boundary was silently changed | The repair relies on already-inspected L4 synthesis; it did not reread all sources | Preserve existing source sidecars and use exact anchors for later mathematical changes | Scientific correctness, novelty, or causal validity |
| Typography and rendering | Pass for pages 1--12 | Rebuilt PDF and key pages were visually inspected; navigation is layered | No clipping, warning, error, undefined reference, or box diagnostic found | No accessibility/tagging or print-user study was conducted | Test a later dense table/equation chapter separately if requested | Full publication interface readiness |

## Decision

| Decision field | Status |
| --- | --- |
| Reusable skill | Accepted for local use with bounded-pilot evidence |
| Canonical TeX repair | Accepted for the opening slice |
| Canonical PDF | Rebuilt and visually inspected |
| MathDevMCP integration | Useful as a focused integrity diagnostic; insufficient as readability or repair certification |
| Whole-dossier readability | Not checked and not claimed |
| L4 scientific decision | Unchanged; PI decision still required |
| L5 / build authorization | Blocked by the existing no-build gate |

## Post-Run Red Team

The strongest alternative explanation is that the document feels better only
because four front-matter pages disappeared. That explanation is incomplete:
the TeX body gained motivation, a reader map, equation roles, dimensions,
assumptions, path intuition, and an explicit BCRM-to-fiscal transition. However,
the improvement was assessed by agent readback rather than an independent human
reader study. A human reader failing the five questions would overturn the
bounded comprehension verdict and trigger another repair.

The weakest evidence is generalization. The pilot does not show that the skill
can reliably repair later long tables, highly compressed derivations, or a
different scholarly genre. The eight unlabeled displays, 97 labels not reused
through ref-like commands, no figures, and later long-sentence candidates are a
future triage queue, not defects automatically requiring edits.

## Nonclaims And Next Boundary

This result does not establish whole-document readability, mathematical proof,
source correctness, exhaustive typo coverage, accessibility compliance,
publication readiness, novelty, causal identification, benchmark readiness, or
model readiness. It does not select the recommended fiscal question.

The next scientific action remains the PI research-question decision. Further
readability work may proceed one mechanism slice at a time, but it must not be
used to evade that decision or open L5/model construction.
