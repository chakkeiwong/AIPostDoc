# Technical tail diagnosis: baseline physical pages 418–526

Date: 2026-10-21 (Asia/Hong_Kong). Native Codex colleague
`coverage_plan_review`; assigned by root under the reviewed release program.
Status: **complete rendered diagnosis of physical pages 418–526**, in ordered
segments TT-S01–TT-S19. Diagnosis only; no manuscript edits and no new
scientific runs. Exact source verification remains pending where identified.

Baseline: `docs/AIpostdoc/finalBGS/bgs_final_2026_08_12.pdf`, SHA-256
`51701e99c8f61aa0806f91b0d6b572556c4520e8245b10dc28847105eb346b11`.
Physical PDF page = printed Arabic page + 15. Source paths abbreviate
`docs/AIpostdoc/finalBGS/bgs_reader_journey_transition_repair_2026_08_09/`.

This continues `late_results_diagnosis.md`. Its exit understanding is that
restricted computations and released-output replay provide specific evidence,
while exact structural interpretation, statistical identification, and global
equilibrium existence require different arguments. Repeated formulas in this
technical record must agree with the earlier derivations and their source
conventions. The main preflight risks are inherited acceptance labels,
historical candidate mixing, short-chain evidence promoted into identification,
and numerical agreement promoted into model equivalence. Any unresolved source
claim remains open; coverage and compilation do not establish correctness.

Pages were rendered individually with PyMuPDF scale 1.7 (122.4 dpi,
1041×1347 pixels) under `/tmp/bgs_release_2026_10_21/tail_renders/` and opened
in ordered groups of at most six. Text extraction assists navigation only.

## Issues

- **TT01 — pointwise likelihood agreement versus equivalence**, PDF 418,420,
  423–424,426,428; `bgs_mathematical_economic_teaching_reconstruction.tex`
  Chapter 24 and current-numerical-evidence opening. The implication “same
  equations + same data + same parameter point => same likelihood up to known
  accounting differences” also needs the same solution/regime, initial-state
  law, measurement/shock covariance, probability conventions, and filter or
  approximation. At one point, agreement does not establish identity of two
  likelihood functions; a residual small relative to the absolute log likelihood
  is not a generally invariant accuracy criterion. Retain the actual residuals
  and their scoped protocol, name what accounts for residual disagreement,
  and describe pointwise numerical agreement. Do not infer common targets
  solely from coincident values. The four-point claim on 428 correctly narrows
  the evidence, but still needs the inherited tolerance and approximation
  stated rather than treated as an automatically reviewed standard.
- **TT02 — limited-B16 posterior evidence not fully exposed**, PDF 421,
  source around lines 8443–8464: 16384 active steps, acceptance .1845–.1860,
  steps/(50 tau) ~1.124, and watched-median agreement .0697 pooled SD are
  presented as enough for a limited posterior interpretation. These are
  diagnostics under a specific historical protocol, not a generic convergence
  guarantee. Verify the underlying autocorrelation method, observed parameters,
  independent starts, stationarity, and Monte Carlo precision before retaining
  the acceptance assertion. This is a source/evidence check pending, not a
  proved bad posterior.
- **TT03 — stale section references**, PDF 421 implementation box,
  source line 8470: “Sections 10.4–10.8” should point to current Chapter 24
  sections, using labels rather than hardcoded numbers. Nearby claims about
  what is covered should include mode/covariance and missing-scope sections
  at 24.9–24.10 if those are intended.
- **TT04 — candidate-family and evidence-ladder language**, PDF 427–428:
  “finite candidate family” must mean the enumerated candidates actually
  considered, not a proved exhaustive family. “One Evidence Ladder” conflicts
  with the page's own statement that the checks are target-specific dimensions.
  Preserve the separate positive evidence; remove unsupported implication.
- **TT05 — repeated ridge-to-identification inference**, PDF 429: the
  92-walker,16-step local diagnostics establish failed exploration under that
  protocol. They do not alone show that more sampling cannot help or identify
  an empirical invariance. Profile/synthetic evidence supplies a separate,
  local source of ridge evidence. Link the specific calculation and its
  limitations; see LR12. Distinguish the author 13.22 statistic from local
  rough 3.82, as this page already does numerically.
- **TT06 — exactness rescue versus quantified approximation**, PDF 430–431:
  a nonzero quantitative approximation-error bound can support a controlled
  approximate effect, not by itself an exact equilibrium effect. This repeats
  LR13. State separately what would establish exact acceptance and what would
  justify an approximation. The comparison-label overlap LR02 repeats on 430.
- **TT07 — distributional explanations inferred from summaries**, PDF 433,
  435 and later table discussion: exact reproduction of a mean lying outside
  a reported interval shows that the mismatch is present in the stored-summary
  route; it does not itself prove that skewness rather than an HPD convention,
  poor mixing, averaging across walkers, or a reporting error caused it. Name
  the actual interval/summary calculation and inspect the draw distribution
  before attributing the result to a highly skewed posterior. Reproduction
  rules out a new local transcription failure for that row, not every possible
  original transcription or summary-definition error.
- **TT08 — parameter recovery, identification, and holdout leakage**, PDF 439:
  finite-sample profile values exceeding the generating parameter are expected
  in ordinary identifiable statistical models; that fact alone does not prove
  failure to identify the parameters. The two-dimensional ridge geometry,
  changes with sample size, and actual-data agreement provide separate local
  diagnostics. Points selected using the complete sample and then scored on
  its second half are not held-out validation; the selection already used that
  half. Only the first-half-selected/second-half-scored comparison is a holdout.
  State this distinction and preserve the reported 3/4 versus 4/4 results.
  The actual-data 2/4 restraint is useful, but the page cites D282 where the
  named actual-data ridge calculation appears to be D302; verify the reference.
- **TT09 — author sampler assigned to local candidate**, PDF 440:
  the sentence “later chains activate the direct liquidity channel ... active-
  liquidity sampler ... (D289)” follows local predecessor/current-candidate
  chains but D289 is the captured author HDF, not a new chain on the declared
  restricted candidate. Keep the separate generating models and records.

## Ordered rendered segments

### TT-S01: pages 418–423

Entry understanding: restricted computations and released-output replay supply
specific evidence; exact structural interpretation, statistical identification,
and global equilibrium existence require separate arguments.

Read Chapter 24 opening, implementation objects, limited-B16 substrate,
translation steps, data mapping, and reproduction walkthrough. The explicit
separation of B16 predecessor from current active-lambda candidate is clear and
should govern every historical numerical claim. The likelihood subtraction
(-952.7910998947327)-(-952.8445861069526)=.0534862122199 agrees with the
printed residual; this arithmetic does not establish likelihood identity
(TT01). The B16 posterior interpretation needs its full historical diagnostics
(TT02), and the implementation route has stale section numbers (TT03).
Data order, 186-observation sample, 45-parameter vector, covariance, and timing
are correctly identified as necessary translation checks. No model was run.

Exit understanding: the B16 bridge is reproducible historical evidence at a
declared point, and translation requires matching every input and convention.
Next inspect the stated limits and the current numerical evidence.

### TT-S02: pages 424–429

Entry understanding: the B16 bridge is reproducible historical evidence at a
declared point, and translation requires matching every input and convention.
Next inspect the stated limits and the current numerical evidence.

Read B16 conclusions, MOD economics, mode/covariance/MCMC roles, missing Dynare
scope, and Chapter 25 through posterior and synthetic diagnosis. The chapter
properly treats finite short Dynare runs as mechanics only; the modal and
covariance terminology still needs LR21's precision. Its broad implementation
identity language exceeds one-point evidence (TT01). The repeated “ladder” and
finite-family phrases have TT04. The current four-point bridge is correctly
assigned to active lambda, not B16. The author sampler and local ridge chain
statistics are numerically distinct here, but empirical identification is
still overstated from short exploration failures (TT05).

Inspected raw D289 result JSON: stored chain shape (4500,199,54); last500
maximum split statistic 13.219795541337811; all 54 parameters above 1.5;
author-style emcee c50 maximum IAT 8.29885 versus positive-sequence maximum
100.51137. The result explicitly distinguishes these conventions and refuses
convergence certification. The main source path is
`bgs_d289_author_sampler_posterior_convergence_dossier_2026_07_01/run/d289_author_sampler_posterior_convergence_result.json`
under the corpus's `08_foundation_model`. This resolves the numerical
13.22/shape check previously left open in LR12; it does not validate the split
statistic as a universally calibrated R-hat for interacting ensemble walkers.

The two synthetic errors are clearly classified: fallback shock-name lookup
and a 0.15-sigma generator compared against full-sigma truth. Removing these
errors supports the specific repaired comparison, not identification by itself.

Exit understanding: current implementation parity, author-output diagnostics,
and local ridge evidence are different results on different objects. The
synthetic continuation must preserve the generator's exact scale and must not
promote parity into successful parameter recovery.

### TT-S03: pages 430–435

Entry understanding: current implementation parity, author-output diagnostics,
and local ridge evidence are different results on different objects. The
synthetic continuation must preserve the generator's exact scale and must not
promote parity into successful parameter recovery.

Read the synthetic conclusion, replay table, OBC conclusion, and complete
Chapter 26 dossier. Headline numbers are the same stored-output extrema
checked against D140 earlier; no temporal mean occurs here. OBC claims remain
finite-object checks, but nonzero error bounds are again placed among paths
to exact-effect acceptance (TT06). The figure repeats LR02's overlapping
comparison label. The published-object table usefully distinguishes table
summary reproduction, author-path replay, mechanism reconstructions, and
missing same-variant objects. Table-row totals and draw counts await their
raw result records. Mean-outside-interval interpretation needs the actual
summary definition (TT07). I–L candidates are explained by their different
remaining equations, samples, and numerical issues; D444's inspected local
summary supports this classification, with primary-source checks still open.

Exit understanding: a printed table can match a stored sampler exactly while
the posterior itself remains insufficiently explored; plots and appendix
reconstructions carry different evidence. The detailed record must now show
the generating candidate and calculation for each earlier conclusion.

### TT-S04: pages 436–441

Entry understanding: a printed table can match a stored sampler exactly while
the posterior itself remains insufficiently explored; plots and appendix
reconstructions carry different evidence. The detailed record must now show
the generating candidate and calculation for each earlier conclusion.

Read Chapter 27 opening, controlling source versions, candidate vocabulary,
synthetic/profile evidence, posterior discussion, and the entry to OBC tests.
The source hierarchy properly distinguishes official published PDFs from
working notes and code; its C.75 SDF argument still inherits LR01's conditional
expectation problem. Page 438 names five short “economic specifications,” but
the fifth item NU_CBL is a shadow-value coefficient rather than a candidate
model; rewrite the list's introduction or separate the coefficient definition.
The first of four synthetic comparisons correctly reports likelihood parity,
while its parameter-recovery/identification inference and complete-sample
holdout usage have TT08. The page's 2/4 actual-data restraint should remain.
Page 440 mixes D289's captured author sampler into local candidate chronology
(TT09). Page 441 clearly distinguishes the invalid shock-name and scale
experiments from the later repaired predecessor test, and then restates the
OBC question without claiming the restricted likelihood bridge validates it.

Source inspection during this segment resolved LR17: installed pydsge
`engine.py` evaluates family 4 at s=l+k, the exit/slack boundary. It was captured
with SHA-256 in `release_2026_10_21/source_evidence/pydsge_engine/`. The actual
fallback scans a family-4 sign change and has no best-loss minimization;
the late report records this direct evidence for LR14/LR17/LR20.

Exit understanding: the numerical record has a sensible candidate hierarchy,
but some profile/holdout and chain ownership assertions need correction.
Next inspect whether the OBC evidence isolates a bounded search failure or
supports a stronger full-path statement.

### TT-S05: pages 442–447

Entry understanding: the numerical record has a sensible candidate hierarchy,
but some profile/holdout and chain ownership assertions need correction.
Next inspect whether the OBC evidence isolates a bounded search failure or
supports a stronger full-path statement.

Read the full-path/OBC continuation, published-object reproduction, and Chapter
28 through mechanics evidence. Pages 442–443 give the most specific limitation:
finite-prefix agreement through period 101 and a small local period-102
comparison coexist with a failed 185-period periodic-cycle approximation screen.
The report usefully says that machine-precision clamp error is not sufficient
for full-path validation, and identifies the checked input-state/shock mapping.
These claims still need the raw referenced numerical records for final numerical
verification. Page 442 repeats TT06 by saying an approximation-error bound could
support an exact structural effect-size claim. Table and graph reproduction are
carefully distinguished on 443–444, but those facts do not establish posterior
convergence. Chapter 28's opening says all results concern the same declared
candidate even though the following pages return to historical limited-B16
results; this repeats LR22. The six-check list is usefully dimensional rather
than a logical implication. Pages 446–447 repeat TT01's one-point-equivalence
and absolute-likelihood-relative tolerance issues. A “finite positive-definite
mode” on 447 is a category error: positive definiteness applies to a Hessian,
precision, or covariance matrix, not to a parameter point. State the actual
matrix and sign convention (TT10, also LR21).

Exit understanding: bounded path agreement and exact stored-output arithmetic
support their scoped results, while full-path OBC validity and posterior
convergence remain separate. The next detailed posterior record must identify
the B16 candidate, actual convergence diagnostic, and uncertainty of summaries.

Additional issue: **TT10 — positive-definite mode**, PDF 447. Replace the
phrase with the verified property of the relevant covariance or negative
log-posterior Hessian; do not imply that a mode is itself positive definite.

### TT-S06: pages 448–453

Entry understanding: bounded path agreement and exact stored-output arithmetic
support their scoped results, while full-path OBC validity and posterior
convergence remain separate. The next detailed posterior record must identify
the B16 candidate, actual convergence diagnostic, and uncertainty of summaries.

Read the limited-B16 diagnostics and household, rigidity, policy, financial,
QE-root, and shock summaries, then the synthetic chronology through discovery
of the shock-name lookup bug. TT02 applies to the claim that the tau/acceptance
and watched-median screen makes all parameter-family moments interpretable.
The limitation to B16 and absence of active liquidity are stated clearly here.
The claim on 449 that posterior evidence is not why the report is unfinished
must remain explicitly B16-specific because the report elsewhere diagnoses
insufficient exploration of the author/current candidates.

Pages 450–453 show a serious ordering problem: several pages interpret an
increasing objective away from the “true vector” and compare scaled generated
samples before page 453 reveals that the generator did not use the supposed
shock scales. The earlier claims are historical rejected interpretations;
identify that status at entry and give the repaired experiment before the
extended failure history (TT11). Even for a correct finite sample, nearby
likelihood values higher than the data-generating vector are normal and do not
alone establish non-identification (TT08). A bounded coordinate-search value
is not necessarily a local optimum, as page 453 itself acknowledges. The raw
residuals, process -11 exits, and covariance mismatch are important reproducible
facts and should stay, with explicit run identities and scoped interpretation.
Agreement of likelihood values at tested points remains numerical parity,
not a proof of identical likelihood functions (TT01).

Exit understanding: the early synthetic comparison is invalid as a recovery
experiment because the shock-name lookup used unit fallback scales. Its
likelihood comparisons have a separate, limited interpretation; the corrected
generator must establish its actual DGP before any recovery inference.

Additional issue: **TT11 — rejected experiment explained as live evidence**, PDF
450–453 (continuing later). State the invalid-generator status before discussing
its apparent recovery failure; preserve its numbers in a clearly historical
account so the reader does not have to reverse several pages of inference.

### TT-S07: pages 454–459

Entry understanding: the early synthetic comparison is invalid as a recovery
experiment because the shock-name lookup used unit fallback scales. Its
likelihood comparisons have a separate, limited interpretation; the corrected
generator must establish its actual DGP before any recovery inference.

Read the first correction, discovery of the remaining 0.15-versus-full-sigma
truth error, final scale-consistent interpretation, the 29-item historical
summary, and short generated-data posterior continuations. TT11 extends
through 457: the summary retains several now-invalid conclusions in present
tense (items 4,5,7,10,12,16–20) before items 21–22 invalidate their declared
truth. Those rows need explicit historical/rejected status and one current
conclusion. No individual scientific number needs to disappear.

The later chains correctly remain diagnostics, but their coverage discussion
needs a statistical correction (TT12). The displayed 5–95 percent interval is
a 90 percent interval; 38/42 = 90.48 percent coverage is not by itself evidence
of failed recovery, and 41/42 is not intrinsically better. The 42 entries are
not 42 independent replications: several parameters share three datasets and
sampler runs. The observed misses, short-run drift, and split diagnostics are
different evidence, and only the latter can indicate incomplete exploration
under their stated calculation. A fitted posterior target exceeding the
true parameter's target is not itself failure. The manuscript must state the
interval estimand, repetition scheme, sampler diagnostic convention, and the
specific inference each statistic supports. The ensemble-walker dependence
caveat from TT02 applies to any R-hat built from interacting walkers.

Exit understanding: two generator/truth errors were corrected, leaving
finite-chain diagnostics on a declared 0.15-scale B16 experiment. Their
stationarity and exploration must be checked separately from nominal coverage
and from the expected finite-sample difference between truth and a fitted mode.

Additional issue: **TT12 — nominal coverage and fitted-target gains**, PDF
457–459 and continuing. Correct the implied interpretation of 38/42 versus
41/42 for 90 percent intervals; separate repeated-sampling calibration from
chain convergence. Do not require the true parameter to maximize a finite-
sample likelihood or posterior as a generic recovery criterion.

### TT-S08: pages 460–465

Entry understanding: two generator/truth errors were corrected, leaving
finite-chain diagnostics on a declared 0.15-scale B16 experiment. Their
stationarity and exploration must be checked separately from nominal coverage
and from the expected finite-sample difference between truth and a fitted mode.

Read the 512-step continuation, recovery-protocol diagnosis, clean Dynare
objective route, historical candidate selection, author replay, and OBC entry.
The chain-drift/split statistics on 460 are distinct from 36/42 interval
coverage; neither a monotonically increasing sampled maximum nor truth misses
alone justify “validation evidence moves in the wrong direction” (TT12).
Page 461 makes the faulty rule explicit: “preflight can pass only if ... local
and profile comparison points do not beat the scale-consistent truth.” This
is not a valid generic recovery criterion; ordinary identifiable models need
not have their finite-sample mode at the generating parameter. It may describe
an old engineering screen, with a stated narrow role, but cannot support
posterior-recovery acceptance. Page 460 incorrectly calls theta a “Calvo-style
parameter”; the BGS notation and page449 identify theta as banker survival.
This is TT13 and must be checked across all aliases.

The clean Dynare likelihood-route evidence on461 is useful, but comparing an
unrounded returned number to a four-decimal printed objective establishes
rounding agreement, not internal precision of the old route. Page462 calls B16
“current” and selected several times before updating to D246 and then active
lambda at the end; this repeats TT11's chronology/current-state confusion.
The replay on463 gives the same headline extrema and appropriately distinguishes
four extracted local paths from the 2000 stored-output draws. Page464 defines
l and k incorrectly as current/future constrained periods: the inspected engine
uses l as waiting time to the constrained spell and k as its duration (TT14).
Page465 again calls family4 an in-spell binding condition; the captured engine
places it at the exit date l+k (LR17). The tested finite-domain qualification
must accompany the zero-exact-candidate numbers (LR18).

Exit understanding: the useful positive results are clean selected-point
Dynare evaluations and reproducible released-output extrema. The OBC argument
now needs correct spell timing, finite-domain scope, and separation of path
validity from approximation accuracy.

Additional issues:
- **TT13 — theta notation drift**, PDF460. “Calvo-style parameter theta”
  conflicts with banker-survival theta in the BGS financial block and PDF449.
  Verify the run's parameter mapping and use its actual economic name.
- **TT14 — spell timing definition**, PDF464–465. In the inspected pydsge
  engine, l is waiting time before a constrained spell and k its duration;
  they are not current versus anticipated constrained-period counts. Align
  this definition with families at0,l-1,l,l+k-1,l+k and all earlier chapters.

### TT-S09: pages 466–471

Entry understanding: the useful positive results are clean selected-point
Dynare evaluations and reproducible released-output extrema. The OBC argument
now needs correct spell timing, finite-domain scope, and separation of path
validity from approximation accuracy.

Read the OBC boundary summary, current full-path comparison, and Chapter29
through the AppendixI/J local constructions. The page467 distinction between
101-period prefix agreement and the failed185-period diagnostic is useful.
“Local rescue routes exhausted” should be bounded to the explicitly tested
routes and horizons, not all possible repairs. TT06 recurs on466 as a nonzero
approximation-error bound being a route to an “exact structural OBC upgrade.”
The independent exact comparator and an approximate-result error certificate
are different routes and must yield different conclusions. The late provenance
history names the relevant datasets and appendix variants, but the historical
absence of publicly captured I–L packages as of2026-07-01/02 must remain a
capture-status claim, not a proof that no such author artifacts exist.

Chapter29 repeats the target-class definitions already made in Chapters26–28;
keep them concise and point to the earlier definitions, so the new material is
the actual table/figure result. The AppendixJ seed correctly separates both
1983:I–2008:III and1983:I–2008:II sample windows and warns that finite prior/
likelihood values do not create an appendix posterior. The AppendixI beta-prior
numbers (.900,.050) and number of estimated dimensions need the exact appendix
or raw-run witness before final verification. Page471 visibly prints literal
backslashes before underscores in code names such as qe\_bgs and phi\_qeb
(TT15); this is a rendered typography issue, not notation semantics.

Exit understanding: the appendix work must be judged variant by variant:
benchmark stored outputs, altered QE-rule parameters, sample-window changes,
and household extensions require different inputs and cannot inherit one
another's reproduction status. Next inspect their detailed local outcomes.

Additional issue: **TT15 — literal escape characters in rendered code names**,
PDF471 and any repeats. Remove double escaping/detokenization errors so actual
file and parameter identifiers display as qe_bgs, phi_qeb, etc., while retaining
correct LaTeX escaping in ordinary text.

### TT-S10: pages 472–477

Entry understanding: the appendix work must be judged variant by variant:
benchmark stored outputs, altered QE-rule parameters, sample-window changes,
and household extensions require different inputs and cannot inherit one
another's reproduction status. Next inspect their detailed local outcomes.

Read the I/J/K optimization history, K sampler diagnostics, L reconstruction,
and Figure1–5 comparison definitions. The pages preserve useful counts, local
candidate improvements, prior/source-root restrictions, and remaining model
specification gaps. However “locally stationary mode ... authorize MCMC” on473
and the repeated idea that MCMC is illegitimate until a mode is found convert
a chosen initialization protocol into a general statistical requirement (TT16).
A mode can help a sampler; MCMC correctness does not require a known mode.
Most seriously, on474: representative chain states having lower log posterior
than a candidate is said to imply “the chains are not a posterior replication.”
That implication is wrong. Typical posterior draws normally have lower density
than a mode, especially in many dimensions. The separate poor split/drift
statistics may support inadequate exploration; retain and explain that evidence
without the invalid density comparison. “Flat” one-dimensional posterior
profiles with source/YAML anchors do not by themselves prove statistical
weak identification; priors, nuisance adjustment, scale, and cross-parameter
directions need separate treatment.

The detailed L outcome is explicitly a finite local approximation, and its
four remaining specification questions should be checked against the actual
appendix before being called omissions of the public source. Figure1 provenance
and Figure2–5 qualitative matching are stated at an appropriately limited
scope. Page476's “exact sampler-backed reproduction” phrase should specify
whether it refers to exact summary arithmetic, draw count, or coordinate
identity. The reported diagonal-curvature screen includes44/45 finite J
curvatures while all four candidates are called passes; verify the original
screen's tolerance and why the nonfinite dimension was acceptable.

Exit understanding: the appendix variants have different bounded construction
and exploration results, but their numerical progress cannot be judged by
proximity to a mode alone. The remaining figure and table sections should state
exactly which visual or arithmetic equality was checked.

Additional issue: **TT16 — mode-first rule and typical-set error**, PDF472–474.
Treat a stationary-mode prerequisite as the chosen historical protocol, not
MCMC theory. Lower posterior density at sampled states than at a candidate
maximum does not invalidate the posterior sample. Use independently justified
stationarity, mixing, effective-size, and calibration evidence instead.

### TT-S11: pages 478–483

Entry understanding: the appendix variants have different bounded construction
and exploration results, but their numerical progress cannot be judged by
proximity to a mode alone. The remaining figure and table sections should state
exactly which visual or arithmetic equality was checked.

Read all five official/local comparison sheets, the larger balance-sheet and
counterfactual plots, dated headline extrema, and table-summary discussion.
Figures29.1–29.3 make the visual agreement and different plotting style visible;
labels and axes are very small on the three-comparison page478. Figures29.4–29.5
on479 explicitly show an earlier bounded diagnostic while their captions cite
a separate2000-draw D288 result. For a release, show or link the actual final
D288 comparison when claiming that evidence, or retain the figure's old status
prominently and avoid implying that it is the final run. The larger plots on
480–482 are readable. Page480 gives dates2014Q1,2014Q3,2014Q1 for the three
extrema, confirming that these quantities are selected dates, not time averages
(LR16). The comparison uses model-implied counterfactual path statistics;
“cumulative” concerns nested removed-shock masks, not a time-integrated effect,
and should be explained once beside the legend.

Page483 repeats TT07 and adds an internal interval-definition conflict: it
first calls the0.027–0.152 range a5%–95% interval, then calls it HPD. Equal-tail
quantiles and an HPD interval are different objects. Matching the author summary
arithmetic does not determine why the mean0.572 lies outside that interval.
Inspect the author routine, axis/draw conventions, and actual summary before
assigning the skewness explanation. The2000-draw mean0.534/95% quantile0.975
comparison is from a different draw object and should be labeled accordingly.
Neither a mean outside an HPD interval nor table reproduction alone establishes
or refutes posterior convergence.

Exit understanding: stored outputs reproduce particular dated extrema and
qualitatively matching plots, while table matching reproduces one summary
routine. The remaining impulse-response discussion must identify the shock
normalization, draw source/count, and precise meaning of its interval summaries.

### TT-S12: pages 484–489

Entry understanding: stored outputs reproduce particular dated extrema and
qualitatively matching plots, while table matching reproduces one summary
routine. The remaining impulse-response discussion must identify the shock
normalization, draw source/count, and precise meaning of its interval summaries.

Read the final D288 Figure4/5 plots, TableD.1/N details, author-sampler trace
and convergence panels, and the AppendixE.1 mechanism experiment. The full
D288 plots are in fact shown as Figures29.9–29.10, so the earlier comparison
sheets should point directly to these later figures rather than appear to
show the final draw-count run. Figure29.11's histogram visibly has a long
pac tail, but that is not yet a sufficient check of the exact HPD/quantile
routine behind the printed table (TT07). Its parameter axes are hard to read
at normal scale; the relevant pac panel merits a readable close-up if used
as evidence. Figure29.12 labels the split statistics as “R-hat style,” which
is appropriately cautious; the text should retain the same ensemble-specific
qualification. The previously inspected D289 JSON supports the4500×199×54
shape, retained99500 draws, and13.22 maximum statistic.

An absent500stored iterations and one walker need the author save/discard
and sampler-history conventions before treating them as a substantive conflict
with “5000 total/200chains.” A stored array can legitimately omit burn-in or
an excluded walker; the numerical mismatch is real but its cause is not yet
checked. The sharp early log-probability steps visible on488 also need the
saved target/tempering/tuning history before the whole4500-iteration plot is
interpreted as drift of one fixed posterior. The final retained-window checks
remain a separate calculation.

The IRF figures show bands but their captions do not specify the band
probability, point statistic, axis units, or horizon unit. That matters for
scientific interpretation, even when graph reproduction is scoped honestly
(TT17). AppendixE.1 explicitly identifies a160-draw candidate and its
liquidity-peak normalization. AppendixE.2 names the AR(2) peak rule but still
needs the actual normalization value and units where a reader compares sizes.

Exit understanding: the final IRF draw-count run and author-sampler diagnostics
are visible, but their uncertainty conventions and saved-chain history must be
stated. The remaining appendix-mechanism figures should distinguish a policy
shock normalization from independent replication of the published response.

Additional issue: **TT17 — plot estimands and units missing locally**, PDF
484–489 and subsequent IRFs. State point statistic, band probability/type,
units, horizon unit, and shock normalization once in a common caption note
with explicit cross-references, so the pictures can be interpreted without
opening author code or the original paper.

### TT-S13: pages 490–495

Entry understanding: the final IRF draw-count run and author-sampler diagnostics
are visible, but their uncertainty conventions and saved-chain history must be
stated. The remaining appendix-mechanism figures should distinguish a policy
shock normalization from independent replication of the published response.

Read AppendixE.2/E.3 andH.7/H.8 figures, both historical-decomposition figures,
and the duration figureG.6. The E/H narrative correctly warns that different
raw shock amplitudes cannot be compared and labels output-peak matching as a
local candidate convention. Add the bands/units definition fromTT17 and say
whether matching is draw-by-draw or after summarization; those operations
can differ. The two historical-decomposition figures separately show positive
and negative components, but their blue line, shock legend names, units,
initial-condition contribution, and relation between the two component sums
need one explicit explanatory paragraph or formula. Literal sort\_nhd in
Figure29.18's caption repeatsTT15.

Figure29.20 distinguishes state-duration and transition-duration routes and
shows k_max clipping, but it never defines their dated inputs or says which
quantity is averaged (l, k, or total waiting-plus-binding time). Nor is it clear
whether “expected” means an expectation over future shocks, a deterministic
zero-future-shock duration, or an average over12 extracted parameter/state
draws (TT18). These are different statistical objects. The plotted saturation
near17quarters and the 12-draw histogram make that distinction consequential.
Keep the precise statement that this is a bounded diagnostic; supply the
actual code-derived estimand before retaining an “expected duration” label.
The full timestamps in plot ticks are unnecessary and overlap; quarterly
labels would make the axes readable. No new scientific computation is needed
to identify these exposition gaps.

Exit understanding: E/H compare locally normalized policy responses, F
reconstructs signed historical contributions, and G is a bounded duration
calculation whose expectation/timing definition remains to verify. The final
reproduction verdict must preserve these distinct targets.

Additional issue: **TT18 — duration estimand and timing undefined**, PDF494–495.
Define both reported duration calculations from their dated state/shock inputs,
spell coordinates, future-shock treatment, draw aggregation, and k_max
handling. Do not equate a deterministic spell length or12-draw average with
a fully integrated conditional expected duration without the required argument.

### TT-S14: pages 496–501

Entry understanding: E/H compare locally normalized policy responses, F
reconstructs signed historical contributions, and G is a bounded duration
calculation whose expectation/timing definition remains to verify. The final
reproduction verdict must preserve these distinct targets.

Read the published-object summary and Chapter30 through the first stronger-
comparison requirements. The positive reproduction results are scoped to
specific author objects, and the limitations for variantsI–L remain explicit.
Page496 again attributes the pac summary discrepancy conclusively to skewness
(TT07). The source-equation cross-reference gives useful locationsC.52–C.96,
but the C.75 account must inherit the conditional-expectation repair identified
inLR01. Page498's zero-steady-state point is correct as a warning against
log-linearizing the zero bank liquidity stock; an observed positive liquidity
series can still use its own explicitly stated measurement normalization.
The C.77 stock-ownership distinction and C.79 return-convention warning are
meaningful; retain exact forward references to the actual equations.

Page499 properly identifies the active-lambda four-point bridge and separates
D246 predecessor evidence. Page500 calls an SVD factor a square root (LR19)
and treats a non-positive covariance as a possible posterior-geometry symptom;
the exact matrix kind and any approximation need naming (LR21). The arrows
from likelihood/posterior to replay/OBC to published objects could imply a
logical promotion path even though the caption denies transfer; make the
links represent workflow/data relations explicitly or use parallel rows.
Page501's four-point summary is clear, but “ridge/nonidentification limitation”
needs the narrower statistical interpretation already recorded inLR12/TT05.

Exit understanding: the final report has three different positive witnesses—
restricted implementation agreement, replay of released outputs, and bounded
mechanism reconstructions. Its stronger conclusions depend on named model,
posterior, source, and full-path assumptions that remain to be stated precisely.

### TT-S15: pages 502–507

Entry understanding: the final report has three different positive witnesses—
restricted implementation agreement, replay of released outputs, and bounded
mechanism reconstructions. Its stronger conclusions depend on named model,
posterior, source, and full-path assumptions that remain to be stated precisely.

Read active-lambda synthetic/profile/chain summaries, the final variant
conclusion, ReferenceGuide divider, and macro/capital notation tables. The
newly precise residuals3.83e-11 and2.18e-11 are quoted as selected-point parity;
retain their exact protocol/run identifiers. TT08 recurs at the end of502:
full-sample-selected winners are scored on a second half that helped select
them and must not be called holdout evidence; only first-half selection followed
by second-half scoring provides that separation. Page503 gives an explicit
ridge vector(.404,-.532,-.744) but does not identify whether these are raw,
relative, or standardized coordinates; the source projection convention must
be stated beside the display. The two16-step local chain results have the
LR12/TT05 limits and cannot prove global nonidentification.

The final conclusion at504 is appropriately a report about reconstruction and
limitations, but it must inherit those corrected limits. The notation guide's
macro table labels deposit return as known for old-bank payoff; the timing
must distinguish ex-ante nominal promised payoff from the realized real payoff
and inflation risk when matchingC.3/C.74–C.76. Its central notional-versus-actual
rate distinction is helpful. The capital table on507 clearly identifies
installedK_t^p, servicesK_t^s=U_tK_{t-1}^p, and gross capital returnR_t^k.
That table should govern the earlier C.62 derivation repairs. Investment-shock
v_i is left “primitive or scaled depending on convention”; add direct chapter/
equation references to each convention rather than leaving the reader to infer
which one applies.

Exit understanding: the report's final restricted-candidate conclusion must
be separated from finite-sample recovery and holdout overclaims. The notation
guide now has to reconcile each reused financial and policy symbol with the
same dated definitions used in the derivations.

### TT-S16: pages 508–513

Entry understanding: the report's final restricted-candidate conclusion must
be separated from finite-sample recovery and holdout overclaims. The notation
guide now has to reconcile each reused financial and policy symbol with the
same dated definitions used in the derivations.

Read the bank/policy notation tables, ambiguity and equation-family maps, and
the opening of the constrained-bank teaching concordance through(30.7).
The guide distinguishes bank-held stocks from economy-wide assets, zero-
steady-state L^q from the GDP-scaled measurement process, and source families
C.1–C.96. It still needs internal chapter/equation hyperlinks rather than only
source row numbers so it works as the advertised reader-navigation aid.
The liquidity stock/measurement distinction must also be reflected in the
actual(7.55) repair and all repeated later equations, without asserting that
old code used a newly corrected convention.

The new unnumbered concordance starts equation numbering30.1 afterChapter30
and retains the previous “Reader's Notation and Equation Guide” running head
on513 although the title has changed. Give this reference chapter an explicit
appendix identifier/running head and stable references (TT19). Its concrete
40-unit and60-unit arithmetic is internally correct, but it switches from
an opening20-unit purchase to a10-unit teaching purchase without explaining
that it has changed the illustrative size. The funding substitution
(30.2)→(30.3)→(30.4) is algebraically correct. The continuation equation(30.5),
marginal wealth weight(30.6), and augmented discount factor(30.7) are explicit;
when moving to(30.6), clarify differentiability and the optimized continuation
value whose derivative is used. The symbol convention has now changed to GK
survival sigma/diversion theta after a BGS guide using theta for survival;
announce that switch locally and citeChapter4.

Exit understanding: the teaching concordance starts from bank funding and
survival-weighted future wealth, with correct balance-sheet algebra. The next
steps must make the constrained optimization, multiplier normalization, and
portfolio conditions explicit and consistent with the earlier Chapter4.

Additional issue: **TT19 — concordance numbering and running head**, PDF512–513
and following. The unnumbered reference chapter inheritsChapter30 equation
numbers and the previous notation-guide running head. Give it an explicit,
consistent appendix identity and update cross-references after rebuilding.

### TT-S17: pages 514–519

Entry understanding: the teaching concordance starts from bank funding and
survival-weighted future wealth, with correct balance-sheet algebra. The next
steps must make the constrained optimization, multiplier normalization, and
portfolio conditions explicit and consistent with the earlier Chapter4.

Read every numbered display(30.8)–(30.41), the unnumbered scalar inputs and
numerical results, and their surrounding prose. The bank shadow-value algebra
and the Lagrangian differentiation agree conditional on interior asset choices
and an atomistic bank taking coefficients/prices as given. State those
conditions beside(30.17)–(30.18). Binding of the inequality alone does not imply
strictly positive lambda; KKT permits a zero multiplier at a degenerate binding
point. Page515's strict “with a binding constraint, lambda>0” needs that
qualification (TT20). Its “twenty-unit purchase revisited” still calculates a
ten-unit reduction, and its last sentence promises a next section about
capital production that does not follow in this reference appendix.

The arbitrary-floor substitutions(30.21)–(30.28) are algebraically consistent
with the given terminal rule, provided both1−a s1 and1−a rho/(1−a s1) are
nonzero. Only the first restriction is stated. The zero-floor arithmetic
−1.125 and−1.0714,−.1429,.1429 is correct for the supplied rule. However the
coefficients s1=.4,s0=.2 are imposed: they are not shown to solve the unconstrained
scalar model for the stated primitives. Label this a conditional illustrative
continuation rule, or derive a compatible stable slack solution before calling
it an equilibrium example (TT21). The general sign test must cover the assumed
future slack path, not just its first date, unless invariant slackness follows
from the terminal rule.

The repeated scalar derivation on518 introduces a time-index error:
(30.35)–(30.36) put q_{t+1} on the left but E_t future terms on the right.
Use E_t q_{t+1} throughout the date-t conditional calculation, or explicitly
assume a deterministic/no-future-innovation path (TT22). Equations(30.37)–(30.38)
then follow by substitution, again subject to their nonzero denominator.
The sign margins(30.39)–(30.41) need the same conditional-path convention.
The comparison label overlaps the boxes on519 (LR02; shared macro repair
assigned to root). The statement “forward looking at every arrow” overstates
the static contemporary Taylor-policy row; distinguish the expectations in
the Euler/Phillips equations from the current policy response.

Exit understanding: the concordance's algebra is reproducible under stated
interiority and an imposed terminal continuation rule. The remaining NK
example must supply the actual Euler/Phillips derivation and define its
conditional regime path without mixing realizations and expectations.

Additional issues:
- **TT20 — KKT interiority and strict multiplier**, PDF514–515. State interior
  asset-choice assumptions; binding alone gives lambda>=0, not necessarily>0.
- **TT21 — conditional terminal rule and denominator domain**, PDF516–519.
  Preserve both denominator restrictions; distinguish imposed terminal
  coefficients from a solved unconstrained decision rule and state the future
  slackness check needed for full regime validity.
- **TT22 — future realization replaced by conditional mean**, PDF518,
  (30.35)–(30.36), and any descendants. Use consistent E_t q_{t+1} notation
  unless a deterministic path convention is declared.

### TT-S18: pages 520–525

Entry understanding: the concordance's algebra is reproducible under stated
interiority and an imposed terminal continuation rule. The remaining NK
example must supply the actual Euler/Phillips derivation and define its
conditional regime path without mixing realizations and expectations.

Read every numbered display (30.42)–(30.59), the unnumbered state vector,
notional-rate expression and actual-rate maximum, and their surrounding prose.
The Calvo prose on 520 says only that a fraction can choose a new price, while
the following equations use theta as the probability of retaining the old
price. State locally that the resetting fraction is 1−theta (TT23); there is
no explicit contrary fraction in the rendered prose. The product in the firm's
objective (30.44), involving the successive lambda/P terms, needs a precise
source definition and derivation of its stochastic discount factor; the current
text does not establish that it is the household's pricing kernel. Do not
silently replace this formula without checking the source. The dispersion
equation (30.48) introduces Pi_t^n without a local definition. The reset-price
auxiliaries (30.50)–(30.51) are not linked explicitly to the optimal reset price,
so calling these displays the complete Calvo system is premature (TT24).

The policy floor is on the actual gross rate R_t, not on the notional rate Z_t:
the statement Z_t>=1 immediately after R_t=max{Z_t,1} is wrong in a binding
regime. Page 521 defines hats as log deviations from the nonstochastic steady
state. Equations (30.54) and (30.56) nevertheless set hat R_t=0 at the bound.
For R_t=1 this should be hat R_t=−log bar R under that convention, unless a
different normalization or bar R=1 is explicitly imposed (TT25). The same
normalization must govern the unnumbered maximum on 523. References at the
end of 522 to Chapter 10, equations 10.1–10.2, and a next chapter are stale
or insufficiently linked for this final concordance (TT03/TT19).

Page 523 correctly defines l as waiting time and k as duration, but the boundary
sign checks (30.57)–(30.59) must be tied to the complete assumed regime path;
later slackness cannot be inferred without the appropriate continuation
argument. The comparison with OccBin on 524 should be restricted to the
stated one-spell problem: general OccBin regime paths need not share that
restriction (TT26). The bibliography on 525 cites the BGS manuscript as 2022
although the report also analyzes the published Review of Economic Studies
version. Identify both versions accurately and tie equations to the version
actually used. The rendered DSGE\\_mod literal is a formatting defect. Check
stable bibliographic identifiers from captured sources instead of inventing
missing DOI or URL fields (TT27).

Exit understanding: the final NK concordance currently mixes a notional-rate
constraint with an actual-rate bound and an incompatible log-deviation floor.
Its Calvo block needs explicit pricing-kernel and auxiliary-variable links;
the remaining bibliography must distinguish published sources from local
provenance and from earlier manuscript versions.

Additional issues:
- **TT23 — Calvo reset fraction left implicit**, PDF520: name 1−theta as the
  reset fraction under the equations' non-reset-probability convention. This is
  a local definition gap, not a contradictory fraction in the existing prose.
- **TT24 — pricing kernel and incomplete reset-price explanation**, PDF520–521,
  especially (30.44), (30.48), (30.50)–(30.51): verify the objective's source,
  define Pi_t^n, and derive/link the auxiliary equations and optimal reset price.
- **TT25 — notional/actual floor and hat normalization**, PDF520–523,
  especially (30.54), (30.56): R_t>=1 permits Z_t<1; a log deviation of the
  actual rate at this bound equals −log bar R, not zero without renormalization.
- **TT26 — conditional regime-path coverage**, PDF523–524: boundary tests alone
  need a continuation justification; scope the OccBin comparison to the stated
  path restrictions.
- **TT27 — bibliography version and identifier hygiene**, PDF525: separate the
  published BGS article from the 2022 manuscript; repair literal backslashes
  and verify identifiers against durable source records.

### TT-S19: page 526

Entry understanding: the final NK concordance currently mixes a notional-rate
constraint with an actual-rate bound and an incompatible log-deviation floor.
Its Calvo block needs explicit pricing-kernel and auxiliary-variable links;
the remaining bibliography must distinguish published sources from local
provenance and from earlier manuscript versions.

Read the final bibliography entry [14] and inspected the complete rendered
page. The entry properly describes the BGS project materials as local
provenance rather than a published scholarly source. It is nevertheless too
aggregate to locate the manuscript, local model source, executable-input
records, or replication notes individually. Add stable internal references to
the actual provenance register and versioned source records when those are
intended as scholarly evidence. There are no displays on this page and no
new rendering defect beyond the general bibliography navigation issue.

Exit understanding: the bibliography preserves the distinction between local
project evidence and published sources. The release still needs resolvable
source/version references, the diagnosed mathematical repairs, and verification
of the candidate's actual rendered text before any release acceptance.

## Coverage and limits

The rendered baseline was read continuously from physical page 418 through
526. Together with `late_results_diagnosis.md`, this reviewer has diagnosed
physical pages 331–526. Each segment records the entry and exit understanding
and the diagnosed equations, tables, figures, and prose. The final segments
explicitly cover all numbered displays (30.8)–(30.59) plus their unnumbered
scalar inputs/results, state-vector display, notional-rate expression, and
maximum-rate relation; 525–526 contain bibliography entries rather than
displays. Root's `manual_display_locations` provides the complete display
location inventory. Rendered inspection, local algebra checks, source checks,
and scientific-evidence checks are separate accomplishments: unresolved
source/evidence items above remain open, and reading coverage certifies none
of them by itself.

## Candidate repair file scope

The active top-level entry is `bgs_final_2026_08_12.tex`, which inputs
`bgs_forensic_opening_repaired_main.tex`. All paths below are relative to
`bgs_reader_journey_transition_repair_2026_08_09/`. These are repair scopes,
not permission to alter the protected baseline. Work only in root's assigned
candidate copy. The two large main files contain duplicate conditional bodies;
do not assume that editing a matching inactive body changes the rendered PDF.

| Active source scope | Diagnosed material and repair ownership |
| --- | --- |
| `paper_appendix_mathematical_issues_reader_chapter.tex` | Early portion of this review, PDF331 onward: discount-factor realization/expectation, liquidity fixed-point branch, rate normalization, entrant-base claim, stale navigation (LR01,03–07). Coordinate with the mathematical/source reviewer. |
| `parts_v_vi_scientific_reader_route.tex` | Computational/result narrative including affine transition/intercept, mode/Jacobian argument, statistics/units, finite-grid and short-chain inference, candidate ownership (LR08–13,22). |
| `part_iv_candidate_and_evidence_archive.tex` | Detailed candidate evidence in the technical record, PDF397–417: malformed implication displays, spell indices/family4, headline statistic, mode/covariance and finite-grid claims (LR14–21). |
| `bgs_mathematical_economic_teaching_reconstruction.tex`, the part-V branch invoked through `part_v_detailed_computational_layer.tex` → `bgs_domain_reader_rewrite.tex` | Detailed implementation and numerical-evidence chapters, including PDF418–430: likelihood comparison scope, B16 evidence, stale section references, candidate-family labels (TT01–06). Do not patch only the matching inactive body in the top-level forensic main. |
| `technical_evidence_archive.tex` (via `technical_evidence_continuous.tex`) | Chronological scientific evidence through PDF504: historical-invalid-run status, source/candidate ownership, sampler diagnostics, interval definitions, finite-sample recovery/holdout, duration and IRF conventions, local-ridge interpretation (TT07–18 plus repeated earlier issues). Preserve original run outputs and historical model definitions. |
| `bgs_forensic_opening_repaired_main.tex`, final reference-guide/concordance/bibliography region around lines15400–15840 | Printed notation guide, unnumbered concordance chapter identity/running heads, and active inline bibliography (TT19,27). The standalone `bgs_bibliography.tex` is not the active bibliography for this entry. |
| `sme_scene_bank.tex` | Constrained-bank concordance: interiority/KKT, ten-versus-twenty-unit illustration and stale next-section sentence (TT20). This file may be reused elsewhere; inspect each compiled occurrence. |
| `lower_bound_scalar_duration_concordance.tex` | Arbitrary-floor scalar calculations and imposed continuation coefficients; both denominator restrictions and future slackness (TT21). |
| `lower_bound_occbin_nk_concordance.tex` | Scalar expectations, Calvo objective/auxiliaries, actual/notional bound, log-deviation normalization and stale chapter references (TT22–25). |
| `lower_bound_boehl_scalar_concordance.tex` | Boundary sign checks, rate normalization, and one-spell scope of the OccBin comparison (TT25–26). |
| `visual_master_catalog.tex` | Shared comparison-label collision (LR02). Root owns this macro repair. |

The four narrow checks of IRF conventions, D273 duration, B16 diagnostics, and
the Calvo objective are now resolved in `late_source_check_supplement.md`.
That supplement records material failures: D273 includes capped solver
failures and uses selected high-probability reconstructions, while the Calvo
block inherits an inconsistency in the paper's main-text dispersion formula
that its technical appendix and author code resolve. The continuous segment
notes above retain the state of knowledge at their read time. No new model
runs were performed. Corrected mathematical exposition must not be described
as having generated historical calculations whose executed equations differ.
