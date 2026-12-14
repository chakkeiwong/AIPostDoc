# Late results and technical-tail repair record

Date: 2026-10-21. Scope: baseline PDF331–526, assigned to
`coverage_plan_review`. All changes are under `release_2026_10_21/source`;
the protected baseline remains untouched. Source checks are preserved in
`late_source_check_supplement.md`; diagnosis IDs refer to
`late_results_diagnosis.md` and `technical_tail_diagnosis.md`.

## Preflight

The unchanged-copy gate has passed under root's integration review. Repair
only the assigned source slices, preserve numeric historical results and their
generating-model ownership, and distinguish corrected exposition from the
models that generated the results. No sampler or model execution is authorized
or needed. Saved-array replotting may correct misleading figure labels.

Skeptical audit: the wrong baseline, accidental edits to inactive duplicate
bodies, shared-file overwrite, unverified source corrections, and treating a
successful build as mathematical acceptance are the material hazards. Narrow
source-range edits, exact substitution assertions, captured source witnesses,
comparison with the protected baseline, and targeted rendered review address
these risks. Missing source evidence remains explicitly unresolved. This
repair plan passes on that limited basis; it does not promise error-free prose
or final human acceptance.

## Actual changes

| Findings | Candidate source | Actual repair | Check status |
| --- | --- | --- | --- |
| TT21–TT26 | `lower_bound_scalar_duration_concordance.tex`, `lower_bound_occbin_nk_concordance.tex`, `lower_bound_boehl_scalar_concordance.tex` | Conditional-path assumptions, both inversion domains, all-future slackness; replace the incompatible imposed continuation with a coherent solved scalar example. Derive source-consistent Calvo real SDF, dated demand, reset FOC and recursions, negative reset-price dispersion exponent; distinguish actual/notional rates and shifted floors. | Source/code anchors in supplement; exact scalar fractions independently checked; rendered candidate535–544 inspected. |
| LR08–LR10 | `parts_v_vi_scientific_reader_route.tex`, `sme_scene_computation.tex` | Affine transition intercept and spell selector; Gaussian/independence/positive-definite covariance assumptions; log-rate versus code percentage-point mapping; zero-stock percentage units; full transformed-density Hessian chain rule. | Local algebra checked; rendered candidate374–379 inspected. |
| LR12/TT05 | `parts_v_vi_scientific_reader_route.tex`, active part-V mathematical reconstruction, `technical_evidence_archive.tex` | Separate short-run failure to mix from local likelihood ridge evidence and global identification; remove unsupported exclusion of longer sampling; define fractional ridge coordinates. | Historical92-walker/16-step scope retained; D384–386 records and D300 coordinate code inspected; candidate522 inspected. |
| TT20 | `sme_scene_bank.tex` | Declare GK symbol switch and separate ten-unit illustration; interior-holding condition, weak-binding KKT case, corrected final navigation. | Local FOC/KKT and toy arithmetic checked; candidate531–534 inspected. |
| LR01,LR03–LR07,LR11 | `paper_appendix_mathematical_issues_reader_chapter.tex` and later repeated diagnoses | Conditional SDF plus valuation news; primitive investment normalization, installed/services timing, utilization-cost and fixed-cost correction in capital payoff; explicit C.38 versus historical YAML liquidity branches and denominator/stability domains; coherent rate/measurement units; corrected holder-swap noun; label-based navigation. | Source C.3,C.8,C.38 and historical code witnesses inspected. Candidate351–356 inspected; near-empty-page break removed. |
| LR02 | Shared visual macro, root-owned | Root moved comparison text clear of boxes and arrows. | Candidate353–355 inspected; no collision. |
| LR13–LR21 | Later block of `part_iv_candidate_and_evidence_archive.tex` | Correct l/k dates; replace false implication ladder; average across draws before temporal headline extremum; name family4 as exit-to-slack; finite-search scope; covariance factor rather than matrix square root; mode/covariance distinctions; separate exact acceptance and approximation screens; remove unsupported best-approximation/discontinuity assertions. | D140 author counterfactual and D164/165 selector witnesses inspected. Candidate423–430 inspected, including one subsequent sentence repair awaiting integrated render. |
| LR22,TT01–TT06 | Active part-V slice of `bgs_mathematical_economic_teaching_reconstruction.tex` and computational reader route | Name each historical generating model; pointwise parity with matching initial/filter/measurement conventions; absolute tolerance; B16 diagnostics and limitations; label-based current section references; nonexhaustive candidate family; distinct evidence checks. | D139A/D275/D285 and B16 diagnostics inspected; candidate437–449 and464 inspected. |
| TT07–TT12,TT16 | `technical_evidence_archive.tex` | Define actual shortest90%interval; retain summary reproduction without attributing skewness from summaries alone; distinguish finite-sample truth from optimizer; separate nominal90%coverage from chain exploration; flag invalid historical generator before chronology; define holdout leakage; correct author-HDF ownership and mode/Hessian category; typical-set density below a mode is normal; adverse mixing diagnostics remain separate. | Local result identities indexed in `historical_results_index.json`; candidate454–455,474–478,491,495–503 inspected. |
| TT13–TT15 | `technical_evidence_archive.tex` | Theta is banker survival in the affected runs; l is initial slack wait and k binding duration; family4 exit dates; literal code underscores corrected. | Source/candidate checks and rendered inspection. |
| TT17 | `technical_evidence_archive.tex` captions and adjacent text | D288 pointwise median/2.5–97.5%bands, quarterly horizons, units and separate normalization; E/H160draw and per-draw peak scaling; D272 twelve selected reconstructions and conditional decomposition convention. Earlier small comparison sheets link to large figures. | Generating plotting code inspected in supplement. Candidate495–503,506,508–513 inspected. |
| TT18 | `technical_evidence_archive.tex`, new saved-array figure | Returned k is not expected duration; selected high-probability reconstructions are not posterior credible draws. State all capped failure flags and selector-input timing. Replot only saved arrays with accurate labels. | `review_tools/replot_saved_d273.py`, replot manifest and saved NPZ hash preserved. Candidate513–514 inspected. No model/sampler run. |
| TT19,TT27 | Final reference/bibliography region of forensic main | ReferenceA/B/C headings, running heads, equation labels and unique PDF destinations; real-return/primitive-shock notation; distinct BGS2024 published article and2022manuscript, Calvo1983 and Eichenbaum–Fisher2004, literal `DSGE_mod`; historical results provenance subsection linked to exact hashed files. | Candidate525–546 inspected. Bibliography and source anchors checked. Active provenance subsection moved after last local build; integrated render pending. |

## Build and actual rendered inspection

The last local build ran from `docs/AIpostdoc/finalBGS`:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=/tmp/bgs_release_2026_10_21/late_build release_2026_10_21/bgs_release_candidate_2026_10_21.tex
```

It exited0, produced546pages/7644729bytes, SHA256
`f319e15a13ab16398746bce6de44fbbd8e89451928da78543dd419ff0521ca6a`.
The final log contains no overfull boxes, undefined references, multiply-defined
labels, duplicate destinations or empty-hyperref warnings. This is build
evidence only. The pre-repair protected baseline remains526pages with the hash
recorded in the diagnoses.

Rendered candidate images were opened individually at scale1.7, in groups of
at most six except the final appendix group of nine (pages538–546). Actual
opened pages:351–356,374–379,423–425,427,429–430,437–438,449,454–455,464,
474–478,491,495–496,500–503,506,508–514,517,521–522,525–546. These are
targeted author verification, not a claim of continuous candidate coverage;
the independent rotated reviewer is assigned the continuous late-document
regression. Baseline diagnosis was continuous331–526.

After that build, four small source fixes were saved: move the historical
provenance subsection outside an inactive `iffalse`; neutralize the active
profile-introduction sentence about truth; separate failed approximation
screen from exact regime validity; remove a stray closing quote. These require
the root's integrated build. Source edits were declared frozen to root before
starting independent Chapter6–11 review; any later source change requires a
new notification.

## Scope and remaining acceptance work

All LR01–LR22 and TT01–TT27 findings have manuscript dispositions above, with
LR02 implemented by root and shared mathematical conventions coordinated with
the root/math reviewers. Corrected exposition did not regenerate old results;
historical model definitions and numerical records remain unchanged. The
saved-array D273 replot is the only numerical figure regeneration in this
scope, and its manifest states exactly what was reused.

The20-file `source_evidence/historical_results_index.json` supplies paths,
sizes and SHA256hashes for representative parity, author-sampler and ridge
records and their generating code/model files. It does not turn point checks
into a proof of whole likelihood identity or short chains into convergence.

Remaining work is integrated rendering of the last four fixes and independent
continuous review. Final human reader acceptance is separate. No claim of an
error-free document, exact BGS replication, posterior convergence, release
acceptance, or publication is made by this repair record.

## Independent-regression repairs after integrated_v4

The frozen independent-review target is integrated_v4, 547 pages, SHA256
`65a1031d77fe8a1ad49c40e62cd78559c73166e67ea102ff28ec1597870f0078`.
The source snapshot beside that PDF remains immutable. Confirmed RL01–RL11
findings concern late active summaries, historical-target transitions, and
forced page breaks. They are repaired in the working release source only.

Skeptical preflight: a local correction is insufficient when active summaries
repeat the old relation; a B16 failure cannot establish a D140 author-path
failure; and zero runtime flags alone cannot certify exact equilibrium. The
repair therefore follows each changed definition through active repeats and
rechecks historical records without executing models or samplers. The primary
criterion is faithful equation and result ownership in the reader-facing TeX.
Compile/render success checks integration only. Independent rendered regression
and human acceptance remain separate. The preflight passes for these focused
repairs; no publication, model edit, or numerical experiment is authorized here.

### Saved RL dispositions (working source, next integrated build pending)

- RL01/RL08: real liquidity divided by real GDP, with explicit nominal
  conversion; historical YAML fixed point uses bank discount and is separated
  from source C.38, with algebraic and continuation-sum domains.
- RL02/RL04: D140 baseline/final all-LSAP zero flags and two intermediate
  8/2000 counts are preserved. B16 extracted-path failures, 74 family-4
  events, widened search and forced-path deltas stay with B16. The period101/185
  comparator explicitly switches to active-liquidity/D286 inputs. Flag2 is
  fallback search-bound exhaustion, not a defined numerical catastrophe.
  Repaired chapter summaries, committee conclusion, late active teaching
  slice, active archive transitions and P086/P199/P214/P227/P240 captions.
- RL03: the 54-dimensional author HDF and its13.22 statistic are separated
  from D386's46-parameter active-liquidity target,92walkers,16steps and3.82
  ridge statistic, including the later active synthesis repeat.
- RL05/RL06: restored b_i, primitive/normalized shock conversion and fixed-
  innovation comparison; capital payoff includes U, gross-production marginal
  service product, and utilization costs. Consistent shock rescaling describes
  the same economy.
- RL07/RL09: conditional Euler relation includes valuation news; rate log
  coordinates have an affine floor and realized inflation conversion; wage
  MRS uses coefficient1 from the nonseparable BGS C.1/C.4; rate observation
  uses the exact gross-to-net map. The initial missing-sigma_c allegation
  was wrong for this utility kernel and was withdrawn after opening the
  primary source PDF43–44 and55. One erroneous late repair had inserted
  sigma_c; it has now been removed, with a source-led explanation added.
- RL10: removed the forced break before the bank-valuation synthesis section.
- RL11: distinguished bank-held, pure-total and historical hybrid entrant
  laws. The reviewer initially misidentified15.8 as hybrid; actual v4 has15.8
  pure-total and15.9 hybrid. Correct semantic labels are preserved; the genuine
  finding is the prose conflation of the historical code with pure-total.

The saved source delta is in `late_regression_repair_v4.diff` (exclusive late
files; shared-file surgical edits are additionally identified above). Exact
historical D140 and D386 phase records were reread; D386 input hashes match
D279 active-liquidity, whose D282 result declares46dimensions. No model,
likelihood or sampler was executed. Build and independent rendered regression
are still required for these newly saved repairs.
## Independent archive follow-up: RL12 and repeated targets

The independent late reviewer found further active repeats in v4 PDF421–431.
Preflight: a successful replay cannot validate another model's inequalities;
finite arrays cannot validate even a linear counterfactual. The smallest repair
is to state each historical target and the equation/initial/terminal residual
requirements at the actual passages. No runtime is required or authorized.

`part_iv_candidate_and_evidence_archive.tex` now identifies D139A as historical
B16 with lambda_cbl0.149, the no-extra-factor capital shock loading and YAML
liquidity helper. This was checked directly against historical
`bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/local_inputs/d139a_m.mod`
lines107,213,305,354. The archive's second liquidity ratio now distinguishes real
Lq/Y from nominal Lq_nom/(PY). The later h185/101-period comparison is explicitly
the active-liquidity D286 input candidate. D153–167 regime failures remain B16
findings, and D140 author-output headline arithmetic remains separate.

RL12 replaces finite-array validity with declared linear state/measurement
equations, initial conditions, terminal continuation and residual tolerances;
OBC adds regime inequalities. Exact accepted conditional paths are scoped to
the piecewise-linear anticipated-path problem, not the nonlinear stochastic
economy. Rendered independent regression remains pending the integrated build.

## Frozen v5 author verification and final narrow archive repairs

The isolated reviewer_validation_v5 build contains the saved RL repairs and
passed without source mutation during compilation: 549 pages, SHA256
`74fc87f2850e86d54246df4cd93f37f1f17a4c1f860bf89bbd1d52104ca2aa14`.
The author opened PDF401 and448–449 at1.7scale. The former displays the
correct C.1/C.4 MRS level relation and coefficient1; the latter separates
D140 author-output headline arithmetic and flags from B16 exactness failures
and the active-liquidity/D286 period101/185 comparator. Independent late
coverage remains the rotated reviewer's responsibility.

The late reviewer subsequently identified RL13: three technical-archive
references to PartV actually mean the numerical evidence in PartVI. Root
made those navigation corrections. Root then authorized this author to
repair two exact active-archive paragraphs without touching other source:

- The posterior-section lower-bound summary now names B16 and the later
  active-liquidity/D286 comparison, gives D140's zero baseline/final flags
  and intermediate8/2000counts, and prevents transferring local failure
  evidence to the author path.
- The D294 conclusion rejects its reviewed finite timing, extraction,
  search-domain and approximation checks; it no longer claims all possible
  local reconstructions are exhausted.

The active include path was inspected before editing:
`bgscontinuousflag` selects `technical_evidence_continuous.tex`, which inputs
`technical_evidence_archive.tex`. The similarly worded companion-only
duplicate in `bgs_mathematical_economic_teaching_reconstruction.tex` is
inactive in this release and was not edited. The previously repaired active
archive introduction to the B16 masked-path test remains in place. Sources
were declared frozen to root after these narrow edits; the next integrated
build must verify their layout and target boundaries. No model or sampler
was run.
