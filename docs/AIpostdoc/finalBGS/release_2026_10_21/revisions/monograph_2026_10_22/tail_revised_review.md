# Independent revised-tail review

Candidate: frozen `build_evidence/monograph_v3/bgs_release_candidate_2026_10_21.pdf`, 531 pages, SHA256 `00fa715162e0d01df8dd3ddd2348123d652505dc13ff9b783d7109d14c8b7773`. Comparator: integrated_v16, 554 pages, SHA256 `b2608759edba4eb272a3161f5a063adff8a741e27bcd77380bd82b3051a6a7d0`.

Scope: Chapter18 boundary context PDF335–340, complete Chapters19–22 and technical/reference record PDF341–531. Pages are physical PDF pages. Sequential individual-page rendered reading at105dpi in batches of at most six; extracted text supports exact lookup but does not replace rendered reading. Parent owns manuscript changes. This reviewer edits only this record and `tail_revised_rendered/`.

Review question: does the revised tail now teach necessary premises locally and proceed continuously from economic equations through inference to its economic conclusion, with faithful source and historical identities? Particular checks are Chapter20 scalar-to-vector conditioning, predictive likelihood and prior before density transforms, historical synthetic validity and nominal90% inclusion counts, and visual/caption consistency. Applicable policies and skills are those documented in `tail_review.md` and the shared `plan_and_review.md`. Compilation and model review cannot certify human-reader acceptance.

## Ordered revised reading

### 335–340: Chapter18 boundary

Entry: Source discrepancies require local derivations and specific downstream receivers, while historical calculations retain their original equations.

The wage section now derives the household wage from the level marginal-rate-of-substitution relation, explains the h/gamma surplus coefficient and explicitly identifies printed C.57 h gamma. This is a material improvement. Observation-unit checks are concrete; the Appendix I–L discussion names separate rule, sample, posterior and closure questions and what each repair would require. No new mathematical defect found in this context. Repeated blue question plus generic four-box diagram still interrupts almost every subsection; these figures add little beyond the prose and preserve a visibly templated rhythm. Page340 is a sparse continuation, not missing content.

Exit: Some problems require equation correction, others new specification/source evidence or uncertainty analysis; Chapter19 must separate completed runtime repairs from unevaluated economic changes.

### 341–346: Chapter19 causes and remedies

Entry: Some problems require equation correction, others new specification/source evidence or uncertainty analysis; Chapter19 must separate completed runtime repairs from unevaluated economic changes.

The opening problem/change/status table is appropriate to the user’s explicit request. The chapter then supplies actual failure locations and implementation examples. Page344 reconstructs conditional likelihood, log-prior and objective signs before decomposing the numerical discrepancy; the 45-parameter/186-observation/11-observable candidate is named locally. Liquidity coefficients and retained-earnings effects are carefully distinguished. Page346 derives the change of density from probability preservation and gives a logistic numerical example. These are substantive expansions, not cosmetic recaps. The unrelated transition→measurement→likelihood→posterior diagram above parameter transforms remains a poor match to the subsection’s actual reasoning.

Exit: Loader compatibility, prior accounting and a zero-liquidity intervention have distinct targets; a density transform must preserve probability and derived parameters must follow the primitive vector.

### 347–352: curvature, regime test, transition to inference

Entry: Loader compatibility, prior accounting and a zero-liquidity intervention have distinct targets; a density transform must preserve probability and derived parameters must follow the primitive vector.

Page347 now supplies scalar first and second derivatives before the vector Hessian and distinguishes proposal-covariance repair from changing innovation covariance inside a likelihood. This resolves the earlier jump. Page348’s three dated notional rates explain the exit-date failure, preserves the historical equality convention, and distinguishes local failures from author replay. The Chapter19 end remains a long runtime list, but its limited budgeting role is explicit. Page352 still repeats two roadmaps, an imperative title, generic diagram and a green-progress-bar aphorism before the next chapter; the body improvements do not remove this interruption. Prefer one short bridge about why matched equations and data are needed, with the rest omitted or integrated where used.

Exit: A successful load, finite density or stored replay does not validate an altered candidate; the next chapter must derive the same prediction density and posterior that the comparison will evaluate.

### 353–358: Chapter20 inference sequence

Entry: A successful load, finite density or stored replay does not validate an altered candidate; the next chapter must derive the same prediction density and posterior that the comparison will evaluate.

The scalar example now proceeds directly to vector form without beginning the hidden-bank example again. Page355 adds a useful variance calculation linking .10 yesterday variance, .8 transition, .016 shock variance to .08 prediction variance and .16 observation variance. Likelihood and normalized posterior now precede sampler-coordinate changes, resolving the old ordering defect. However the proposed conditioning bridge is absent: the gain P/(P+R) on353 and matrix gain PH'S^-1 on356 are still stated, without square completion or the joint covariance. This is a concrete remaining teaching gap. Page357 still switches y_t from observed vector to log output, then back to scalar observation without warning. Use a distinct output symbol or explicitly state scope. The measurement-only scalar likelihood is now correctly labelled a known-state limiting case. No clipped equation found in this batch.

Exit: Predictive state and measurement uncertainty, score, prior and posterior are now ordered coherently, but a reader still needs an external Gaussian-conditioning fact to derive the gain.

### 359–364: parameter coordinates and numerical evidence

Entry: Predictive state and measurement uncertainty, score, prior and posterior are now ordered coherently, but a reader still needs an external Gaussian-conditioning fact to derive the gain.

The transform section follows a defined posterior, which is better. Leverage eta and nu_k still lack an economic reminder at20.29; the vector Hessian20.31 repeats Chapter19’s result without retrieving its scalar chain-rule step or giving a precise cross-reference. Its density/proposal distinction is correct. The four evidence types now follow the calculation they classify. Pages360–361 nevertheless insert a toy ridge, separate outcome recap and another diagram before the comparison, then Chapter21 will teach the ridge again. Page362’s numerical decomposition still calls the historical restricted candidate simply M before moving to the later active-liquidity comparison; a one-sentence limited-B16 identity/reminder would prevent accidental transfer. Pages363–364 clearly state the two generator errors and the YAML-versus-C.38 liquidity recursion, including convergence and zero-persistence distinctions. These source boundaries are materially stronger. The six significant figures versus many printed digits in20.35 is explicitly addressed.

Exit: Tested implementation agreement and small-amplitude generated-data parity apply to declared candidates; direct liquidity relief, continuation value, delayed cash flow and measurement must be specified together before the evidence can speak to an economic mechanism.

### 365–370: Chapter21 evidence and identities

Entry: Tested implementation agreement and small-amplitude generated-data parity apply to declared candidates; direct liquidity relief, continuation value, delayed cash flow and measurement must be specified together before the evidence can speak to an economic mechanism.

The Chapter21 opening still uses two diagrams, a boxed summary, a bold re-summary and a question before the first substantive section. Page366 now clearly distinguishes the captured54-parameter author sampler from the local46-parameter active-liquidity chains and92-walker/16-step limits; this resolves a baseline identity burden. The ridge plot now names investment-shock scale and bank amplification axes. Page367 states averaging before time extremum locally, a strong mathematical clarification. The localB16 OBC diagnosis on369–370 preserves its separation from author outputs and names the subsequent active-liquidity comparator. Page370 still calls pac mean-outside-interval an “anomaly” and warning without recalling that the helper computes a shortest90% empirical interval; that fact matters before a reader infers an invalid summary. Add its actual interval convention here, not only in the later record.

Exit: Public replay reproduces the stated three extrema, local paths fail their specific regime tests, and the candidate posterior evidence does not yet allocate the mechanism; these findings belong to different samples and model versions.

### 371–376: diagnostic restart

Entry: Public replay reproduces the stated three extrema, local paths fail their specific regime tests, and the candidate posterior evidence does not yet allocate the mechanism; these findings belong to different samples and model versions.

The lookup comparison table on371 is legible, though followed by a largely empty page. Appendix I–L are summarized with precise differences but repeat Chapter18’s new expanded discussion closely. At372–376 the main argument still restarts: five premises, denial that these are five endings, new boxed diagnosis, four hypothetical worlds, a recap of what positive evidence means, another repair recap, four more questions, a causal diagram, classifications, and an aphorism precede the actual capital algebra. This is the strongest surviving narrative defect. It is not repaired by a disclaimer that the following material is not another list. Preserve the useful specific examples or move them beside the matching defect; begin the synthesis from the capital relation and explain its new economic consequence. Generic authoring sentences about what an error chapter should resemble or what a reader will encounter are removable scaffolding. The capital-clock toy uses beginning-of-period K_t while the next section uses installed end-of-period K^p_t; an explicit notation sentence would reduce another timing reset.

Exit: The intended synthesis is to locate failures on the purchase→bank→capital→macro→data chain, but the reader has crossed a second introduction rather than yet learned the new consequence.

### 377–382: capital, bank value, liquidity and wages

Entry: The intended synthesis is to locate failures on the purchase→bank→capital→macro→data chain, but the reader has crossed a second introduction rather than yet learned the new consequence.

Page377 now reconciles Chapter15's normalized investment disturbance with the primitive efficiency disturbance, restates both complete capital laws, and explicitly cancels their common inherited capital and investment. The resulting difference and capital payoff can be reconstructed locally; this repairs a major baseline jump. Pages378–379 distinguish source bank-held assets, aggregate assets, and the YAML hybrid, with the useful170-total/100-to80-bank/.1-entry example. However C.75 still sends the product expansion to15.2, calls it uncontroversial, then asserts the conditional Euler relation. Repeat the local differential and steady-state Euler linearization here. Page380 recalls the long-bond payoff and explains current versus lagged prices, although its linearization remains cross-referenced. Page381 correctly distinguishes zero-steady liquidity levels/GDP ratios and the YAML versus C.38 continuation recursions; put the recursion before its solved fixed point. Page382 correctly distinguishes shadow, actual nominal and real rates. The wage formula is the corrected h/gamma relation, but here is attributed to C.57 without recalling the printed h gamma discrepancy; add that local note and define wage-indexation iota_w before the sticky-wage row.

Exit: Capital differences can now be reconstructed locally; bank valuation and wage discussion still need intermediate algebra or a source correction reminder.

### 383–388: measurement, generated data and implementation

Entry: Capital differences can now be reconstructed locally; bank valuation and wage discussion still need intermediate algebra or a source correction reminder.

Observation transformations have clear simple annualization and YAML quarterly-percentage conventions. The following closure and synthetic-failure stories repeat Chapters18–20; their facts and local/upstream attributions are correct. Page385 still contains a misleading amplitude diagram: 'larger scales fail' is left of accepted0.15, while 'no recovery claim' occupies a numeric position. Remove it or give amplitude a correctly ordered axis with the interpretation outside that axis. The prose correctly explains why changing regimes prevents extrapolation from0.15 to1.0. The total-derivative formula is a useful new reason that freezing a derived coefficient changes the model. Compatibility and stale-root examples on386–387 repeat the four worlds, but the specific Appendix K history and the QL example c−s=0, 2c−2s=0 should be retained at one home. The QL conditions—full-column-rank map, genuinely redundant equations, timing and recovery map—are strong. Page388 adequately explains initial-state and residual-shock matching; its diagram should show both inputs entering both solvers. The ridge subsection then repeats the local46-parameter/92-walker/16-step facts from366 and the author replay repeats again.

Exit: Failure causes are now distinguishable and model identities mostly explicit, but the diagnosis repeats nearly all the preceding evidence; the amplitude diagram still misrepresents scale.

### 389–394: evidence repetition and conclusion boundary

Entry: Failure causes are distinguishable and model identities mostly explicit, but the diagnosis repeats preceding evidence.

The local regime and author-output boundaries remain clear. The captured4500×199×54 sampler differs from the described5000-sample/200-chain procedure; the text explains what evidence about trimming/export would reconcile them, which is useful. The pac mean warning recurs without its interval convention. Pages390–391 again classify five evidence levels and repeat all four appendix reconstructions before a final diagnosis. This mostly repeats372 and earlier18/21 material. The classification of current active-liquidity, historicalB16 and D246 candidates on391 is scientifically necessary, but would serve best as a compact local identity reminder rather than another broad taxonomy. The final machine metaphor on392 adds another ending before PartVII and Chapter22. Chapter22 begins with a generic history diagram and boxed acceptance instruction before returning to the QE mechanism.

Exit: The mechanism is conditionally coherent, public numerical objects are reproduced, and exact author-object regeneration is not established; Chapter22 should now use these results for its economic conclusion.

### 395–400: conclusion and technical-record entry

Entry: The mechanism is conditionally coherent, public numerical objects are reproduced, and exact author-object regeneration is not established.

The conclusion's return to the twenty-unit holder swap and its explicit separation of2014Q3 investment from2014Q1 inflation/consumption extrema reduces cognitive load usefully. It explains what slack bank constraints or complete non-bank arbitrage would change. However four generic recap diagrams, several restatements of the affirmative result, a boxed instruction and another glass metaphor still burden the conclusion. The final four evidence requirements are specific and falsifiable. The technical-record preface on399 now states the scientific argument has ended and gives a specialist lookup purpose. Yet Chapter23's opening on400 still says 'The preceding computational chapter' and that this chapter 'advances to the stronger question', conflicting with that placement. Replace with explicit Chapter20/21 references and describe retained detail. Its header and technical material are legible.

Exit: A first reading can stop after the conclusion; subsequent material should be supporting detail attached to the established claims, without a renewed scientific introduction.

### 401–406: historical likelihood and replay record

Entry: Subsequent material should be supporting detail attached to established claims, without a renewed scientific introduction.

Chapter23 continues with basic definitions and repeated evidence classifications. Page401 specifically says 'Chapter17 has already separated the computational objects', a stale hard-coded reference after reorganization; use the relevant semantic label. The comparison table on403 is legible. The mathematical numerical record is clearer than the baseline: page404 identifies historical limited-B16,405 names its retained YAML investment and liquidity choices,406 interprets0.0535 in absolute log units rather than relative to the absolute likelihood and defines draw averaging before temporal extrema. These are valuable corrections. They do not require the repeated generic measurement→likelihood→posterior diagrams on402–404.

Exit: The historical B16 likelihood comparison and captured-author replay now have explicit identities and computations; their numerical support remains separate from exact regime acceptance.

### 407–412: exact-regime details and active liquidity

Entry: Historical B16 likelihood comparison and captured-author replay have explicit identities; their numerical support remains separate from exact regime acceptance.

The author replay flags and testedB16 failures are carefully separated. Page408 locates family4 at exit-to-slack, retains the historical equality-allowed test convention, and qualifies the finite one-spell search; this fixes the earlier misclassification. Page409 explains inactive-family1 mismatches without allowing untested entries to overrule active inequalities. Pages410–411 distinguish zero-steady level liquidity, real/nominal GDP conversion, covariance factor versus symmetric square root, and exact piecewise anticipated-path solution versus the original nonlinear stochastic economy. Page412 names the later active-liquidity/D286 comparison and its185-period errors separately. The repeated author-method/OccBin diagrams and headings remain redundant, but no new mathematical or rendering defect was found in this batch.

Exit: Failure applies to particular candidate paths and active margins; numerical covariance repairs and matching prefixes cannot settle the economic specification or the full path.

### 413–418: historical conclusions and implementation entry

Entry: Failure applies to particular candidate paths and active margins; matching prefixes cannot settle the economic specification or full path.

The author-method/OccBin comparison now says a fallback need not minimize any path-error loss, regime change need not create a discontinuity, and failed bounded searches do not prove global nonexistence. Those distinctions are sound. Pages414–417 repeat the evidence taxonomy and conclusions yet again before the implementation chapter. The 'published-paper-error accusation' discussion should explicitly concern the quantitative headline or full-model conclusion, since local printed equation defects have already been demonstrated. As phrased, a reader may think independently established algebraic typos also require a full posterior replication before they can be called errors. The closing paragraph now identifies the following material as support for the earlier reader-facing argument. Page418's 'pydsge chapter' should have an explicit chapter reference, though its translation-test purpose is clear.

Exit: The implementation guide is about preserving a declared historical candidate across languages, not using software agreement to choose between source equations.

### 419–424: B16 code, data and historical chains

Entry: The implementation guide preserves a declared historical candidate across languages; software agreement does not select source equations.

Files and candidate lineage are explicit on420. Absolute likelihood residuals replace inappropriate relative-to-log-likelihood normalization. Page421 gives the historicalD136 chain identity, seeds,64walkers/45parameters, continuation length and rough autocorrelation estimator, including the common-start/transient limits. That is substantive clarification. The student walkthrough and economic file map are appropriate to a technical guide, although the same model-file/parameters/solver-output diagram repeats at418,419 and424 without adding detail. Page424 still lists six near-identical nonconclusions as instructions to a student; a short paragraph attached to the actual comparison would reduce the administrative tone. No new equation or rendering defect found.

Exit: Historical B16 files and chain screens are reproducible in their declared environment and do not support claims about the later active-liquidity candidate.

### 425–430: numerical overview and active-liquidity identity

Entry: Historical B16 files and chain screens do not support claims about the later active-liquidity candidate.

The mode/covariance paragraph distinguishes a stationary local density maximum, an arbitrary candidate point, a proposal covariance and a short mechanical sampling check. Its generic ridge visual still has unlabeled axes. Chapter25 immediately repeats the same four-box taxonomy twice under a heading promising five checks; the table supplies all five, but neither diagram helps. Pages428–430 clearly distinguish the current active-liquidity model from D246/B16 and the captured author sampler; four-point residual0.326, local92-walker/16-step limits and author-table versus posterior-convergence limits are stated. The two invalid generator definitions are correctly called wrong relative to the intended truth and the later3.83e−11 parity belongs to the repaired active-liquidity objects. The active-lambda ridge is still evidence about the tested local geometry rather than proof of global nonidentification. Headline replay and localOBC failures remain distinct.

Exit: Correcting generated-data definitions establishes matched likelihoods at the tested amplitude; it does not remove the ridge or validate the local full counterfactual path.

### 431–436: published-object overview and history entry

Entry: Correcting generated-data definitions establishes matched likelihoods at the tested amplitude; it does not remove the ridge or validate the local full counterfactual.

The published-object table on433 distinguishes table precision, graph-route reproduction, selected appendix draws and missing variant objects. Its shortest empirical90% interval explanation is accurate and should be retrieved at the earlier pac warning. Chapter26 nevertheless repeats the identical generic taxonomy diagram twice and Chapter27 adds a further boxed introduction. The technical-history framing is now explicit, which is better than making the reader discover its genre. The Appendix I–L overview repeats prior prose closely but retains the endpoint, unit and approximation distinctions. No new mathematical defect found.

Exit: Published objects have different reconstruction routes; the following history records how those route-specific judgments were reached.

### 437–442: candidate history and synthetic validity

Entry: Published objects have different reconstruction routes; history records how those route-specific judgments were reached.

The source-versus-code discussion distinguishes a demonstrated C.75 algebraic sign defect from an unproved claim about the published quantitative result. Page439 correctly separates half-sample held-out evaluation from points selected on the complete sample, and says a finite-sample objective exceeding truth is not itself nonidentification. Pages440–441 explain the two invalid synthetic definitions and preserve the later candidate transition. Their semantics are correct. Section27.4's title still asks whether 'official lower-bound paths' satisfy their inequalities, although the tests described are local paths under official masks; change the title to name the local reconstruction. Most body paragraphs explicitly retain that distinction. Generic research-question diagrams and repeated boxed instructions remain numerous.

Exit: B16 and later active-liquidity numerical comparisons have distinct inputs and validity limits; neither supplies the missing independent exact test of author-output paths.

### 443–448: path matching, historical provenance and numerical restart

Entry: Local numerical comparisons have distinct inputs and validity limits; neither supplies the missing independent exact test of author-output paths.

Page443 provides concrete initial-state mapping counts, same shock values,101-period prefix and185-period full-path failure, with the appropriate later active-liquidity identity. Page445 gives the historical-results index and states explicitly that new algebraic corrections were not propagated to a new estimation or counterfactual. These are useful reproducibility facts. Chapter28 then restarts the same taxonomy with three diagrams on446 and another six-item list on447, despite the preface declaring a lookup record. This is still visibly a compilation of repeated introductions. The historical B16 likelihood and mechanics values are legible and locally qualified; no new numerical contradiction found here.

Exit: Historical numerical values belong to retained model inputs and must not be read as results from the corrected manuscript equations.

### 449–454: B16 posterior and first synthetic stages

Entry: Historical numerical values belong to retained model inputs rather than the corrected manuscript equations.

The B16 posterior section now names45parameters,64walkers, shared starts and the rough autocorrelation estimator before interpreting stored medians. The synthetic opening on450 and stage table451 explicitly reject the first two recovery definitions and distinguish evaluated-input parity from recovery. That repairs the major baseline framing. Some historical prose still states its original interpretation as current before retracting it. Most concretely,453 says early shocks were0.1 times estimated standard deviations and its amplitude ladder multiplied estimated B16 standard deviations. The later lookup audit establishes a unit fallback instead, so these sentences remain false as factual descriptions. They must say these were nominal multipliers applied by the unrepaired generator, whose shock lookup used unit scales. Source `technical_evidence_archive.tex:1075–1096`; also close the unmatched quote in 'nominal ``true vector'. At454 the code-parity fact is sound, but 'local recovery problem' should be 'recorded objective differences' in these invalid experiments.

Exit: The early numerical calculations demonstrate matched evaluations; their claimed generating truth was wrong, so their recovery interpretations are withdrawn.

### 455–460: corrected names, corrected scale and interval counts

Entry: Early numerical calculations demonstrate matched evaluations, but their claimed generating truth was wrong.

Page455 directly confirms the unit fallback and then corrects the name map. Page456 explains the remaining full-sigma versus0.15-sigma mismatch and the later scale-consistent comparison. The29-item recap on457–459 retains stale recovery verdicts under a superseded-history preface; this is scientifically safer than the baseline, but cognitively expensive because it repeats the entire preceding narrative. The first41/42 and38/42 counts appear in items23/26 on458 before the interval convention; add a short nominal90%, correlated-row, descriptive-only reminder before item23, or eliminate the redundant recap while preserving unique facts at their chronological homes. Page459 still says 'current code surface is still a limited B16 bridge' and no generated-data posterior exists; it should say 'At that stage, the historical closure audit...' since the selected current model is active liquidity and the next paragraphs add chains. Page460 substantially improves the statistical reading: equal-tailed fifth/ninety-fifth intervals are nominal90%,38/42 is not automatically poor and41/42 is not inherently better, rows are correlated, truth need not maximize a finite-sample posterior, and exploration diagnostics are separate. Preserve that explanation and retrieve it before the earlier count.

Exit: The scaled generating definition is now correct; short-chain interval inclusion and best-minus-truth values remain descriptive until a valid recovery protocol and exploration evidence exist.

### 461–466: interval evidence, selected-point replay and counterfactuals

Entry: Correct generating scale permits a valid comparison, while interval inclusion and best-minus-truth values remain descriptive pending a recovery protocol.

Pages461–462 now explicitly separate38/42 and36/42 inclusion counts from split-chain/drift evidence, note the correlation of rows and the fact that more visited points can raise a best-found objective, and reject ranking recovery by these counts alone. This resolves the baseline statistical error. Page463 names the historical criterion that truth dominate selected local points and says it is too strong as a general recovery criterion; the corrected likelihood comparison is properly retained as an engineering result. Pages463–464 give B16→D246→active-liquidity selection as historical changes. The wording 'use limitedB16 as the named validation model' at the top of464 still sounds current before the next paragraphs supersede it; use past tense or quote it as a historical decision. The author replay and four-draw B16 regenerated values are explicitly different objects on465–466, with failure-date locality explained. No new equation defect found.

Exit: The current selected candidate differs from B16, and stored-author replay remains separate from B16's flagged regenerated quantities.

### 467–472: lower-bound history and published-source introduction

Entry: Stored-author replay remains separate from B16's flagged regenerated quantities.

The exit-to-slack margin, inactive-family1 issue, finite-domain limitation and later active-liquidity path are stated consistently. Page468 says the reviewed local alternatives do not exhaust possible reconstructions or prove failure of D140's path; that is useful. Chapter29 begins yet another pair of taxonomy diagrams before provenance. Page472 briefly describes the earlier stored-draw comparison as a 'correct current statement' before later paragraphs provide the stronger captured-sampler result. Identify that statement as historical to avoid an apparent reversal. The detailed source-object list and appendix identities are useful lookup material.

Exit: Published table and figure claims require their own source objects; the local regime failures remain tied to the tested reconstructed economies.

### 473–478: appendix reconstruction history

Entry: Published table and figure claims require their own source objects; reconstructed variants need their own equations, data and posterior outputs.

The variant distinctions and two AppendixJ endpoints remain explicit. Pages474–477 are still a dense chronological stream of successive coordinate-search gains, cloud counts and readiness judgments. As technical history this preserves reproducibility, but a compact stage/result table with one paragraph explaining why each stage changed the interpretation would be easier to use than near-identical consecutive sentences. Preserve all unique numbers if reformatted. Page475 now explicitly says a known mode is not a mathematical prerequisite to MCMC, and476 states that draws below the candidate maximum do not invalidate the sample; adverse split/drift diagnostics carry the separate exploration conclusion. These repair baseline overstatements. AppendixL's four missing relations and finite local approximation are clearly separated on477–478. The rendered-figure comparison now distinguishes array identity, pixel identity and regenerated economic objects. No new clipping or mathematical defect found.

Exit: The appendix variants have concrete partial reconstructions and unresolved variant-specific specification or exploration problems; the figures that follow show only the stated reconstruction route.

### 479–484: figure identities and earlier comparisons

Entry: Appendix variants have concrete partial reconstructions and unresolved specification or exploration problems; figures show only their declared reconstruction route.

Pages479–481 distinguish earlier bounded comparison sheets from the later full2000-drawD288 figures, repairing the baseline provenance ambiguity. Side-by-side official/regeneratedFigures1–5 are identifiable and unclipped; full-page versions follow. Pages482–484 explain the balance-sheet series, the distinct2014Q1/Q3dates and the author-route counterfactual identity. The Figure5 prose on479 still calls the sigma_c comparison a portfolio-adjustment comparison. This is a substantive economic-label error, repeated on486/488: the inspected BGS paper defines sigma_c as relative risk aversion, not the portfolio-adjustment-cost parameter pac.

Exit: Figure provenance is clearer, but the economic interpretation of the sigma_c comparison needs correction in prose and captions.

### 485–490: interval convention, IRFs and sampler identity

Entry: Figure provenance is clearer, while the sigma_c economic label remains wrong.

Page485 explains why the pac mean0.572 can lie outside the helper's shortest empirical90% interval0.027–0.152, despite misleading percentile headings, and qualifies the35-row three-decimal comparison. Prefer the exact implemented interval name over the later shorthand HPD. The plotting-convention paragraph defines pointwise medians and2.5–97.5percentile bands, not simultaneous uncertainty. Pages486–488 name the full2000-draw pools,40/30quarter horizons,linearTrue/False choices, units and single mean-parameter dashed sigma_c=1.5comparison. Figure29.10's caption still wrongly names portfolio adjustment. The4500×199×54captured sampler and last500pool are distinguished from the reported5000×200dimensions. Pages489–490 correctly separate the author c=50autocorrelation result from split-chain and other estimator results. Plots are legible without clipping.

Exit: IRF and sampler conventions are explicit; the sigma_c definition is the material remaining error in this figure sequence.

### 491–496: appendix mechanisms and decomposition conventions

Entry: Declared plotting and sampler conventions determine how appendix figures can be interpreted.

Page491 names160draws from the retained pool, pointwise95%bands,40quarters and source-plausible normalization. Pages492–494 connect liquidity provision, government-bond purchases and conventional policy by the question each experiment answers. Their amplitudes are explicitly incomparable before normalization. Pages495–496 then explain draw-specific matching of the QE output peak, including zero scaling for invalid peaks, before displaying the comparison. These transitions are substantially more useful than generic diagrams. Page496 corrects the baseline caption problem: the displayed decomposition has no rate panel, and the notional-rate convention is mentioned only as a broader plotting convention. The12selected reconstructions, initial-state split and affine-term allocation remain explicit.

Exit: These are conditional mechanism and historical-allocation diagnostics under declared local conventions, not exact appendix reproduction.

### 497–502: decomposition, spell indices and source cross-reference

Entry: The appendix figures are conditional mechanism and allocation diagnostics, not exact appendix reproduction.

Figures29.18–29.19 separate positive and negative allocations and name the selected high-probability reconstructions, averaging and initial-state conventions. Pages498–499 explain the returned spell index k, different updated-state versus transition inputs, lack of future-shock integration and flag2returnk=17. The plot caption preserves all231and8failures and rejects an expected-duration interpretation. These correct a major baseline ambiguity. Page500's summary clearly separates table precision, full-draw plotting, bounded appendix diagnostics and missing variant evidence. Chapter30 begins another boxed introduction and an unanchored 'Return to the earlier visual'; it should remain a lookup cross-reference rather than restart the scientific story. Page502's C.75 conditional-return qualification, C.77bank-held asset interpretation and C.79positive-current-price derivative are consistent with the main discussion.

Exit: The technical cross-reference summarizes source defects and reconstruction limits already derived in the main argument; it should not be mistaken for a new conclusion.

### 503–508: current reconstruction limits

Entry: The technical cross-reference summarizes source defects and reconstruction limits already derived in the main argument.

The source/runtime distinction on503–504 is correct and the active-liquidity candidate is distinguished from D246. Pages505–508 recapitulate the restricted likelihood bridge, stored-output replay, failed local regime validation and bounded appendix reconstructions. The ridge passage specifies fractional coordinates, normalizes the monitored direction and restricts the short92-walker/16-step exploration conclusion to that protocol. This avoids claiming global nonidentification or refutation of longer sampling. Its synthetic-history subsection is still a dense D295–D302sequence inside a numbered list, with much of the discussion repeated from the earlier technical record; it remains difficult to use as continuous reading. An indexed result table could preserve the unique values and candidate distinctions without another full introduction.

Exit: The restricted model is reproducibly evaluable, but the stronger posterior, full counterfactual and same-object appendix claims remain unestablished.

### 509–514: notation reference

Entry: The scientific narrative is complete; this section supplies lookup definitions and derivation locations.

ReferenceA's tables are legible and identify the realized real deposit return, actual versus notional nominal rate, installed versus effective capital, bank-held versus total assets, and additive versus logged liquidity. The C.75summary keeps the negative conditional return term, realized news and steady M. The C.79summary keeps the continuation-price derivative. These tables are useful lookup material. Generic blue question/timeline inserts still interrupt the tables without adding equivalent detail. No new rendering defect or mathematical contradiction found.

Exit: Source symbols, timing and ownership conventions can be looked up without changing the model identities used in the main argument.

### 515–520: bank teaching concordance and scalar continuation

Entry: Lookup definitions preserve source timing and ownership conventions.

The equation-family map is readable. ReferenceB retains the longer two-bank calculation while pointing to Chapter4's main derivation. Its homogeneity paragraph now correctly says homogeneity alone does not prove additivity and ties the additive value coefficients to the linear net-worth recursion. The corner qualification, positive-multiplier qualification and differing numerical theta examples are local and explicit. ReferenceC begins with the scalar continuation premise and shows the one/two-period substitutions. These appendices contain more visible question/diagram scaffolding than a monograph needs, but the mathematical exposition now decomposes the relevant steps rather than merely naming them.

Exit: The bank spread result is conditional on the stated constraint and interior holdings; scalar lower-bound values depend on the full proposed continuation.

### 521–526: scalar checks and New Keynesian pricing

Entry: Bank spreads and scalar lower-bound values depend on explicit optimization and continuation assumptions.

The numerical continuation on521 is derived from the same slack model, and the entire later slack tail is verified through invariance. The succeeding scalar source example repeats much of the preceding algebra and reintroduces several generic diagrams; consolidation would help but cannot delete unique conditions. Pages524–526 correctly stage household discounting, reset-price demand, the derivative and auxiliary recursions. The corrected discount product and negative dispersion exponent are accompanied by exact source-appendix/code distinctions. Most importantly,526 fixes the baseline double-log error: X_t is explicitly a vector already containing component log deviations, with log(A_t/bar A) defined only for each positive level component. No new equation defect found in this read.

Exit: The NK lower-bound system changes one actual-rate equation while future consumption, inflation and reset prices adjust jointly.

### 527–531: matrix conventions and bibliography

Entry: The NK lower bound changes the actual-rate row, while the remainder of the equilibrium reacts through expectations.

Page527 defines the nonzero deviation floor as −log(bar R), and528–529 keep the single-spell restriction, conditional future innovations, all-later-date sign requirement and distinction from general multi-spell OccBin paths. Page528 still has adjacent near-duplicate headings 'Boehl Scalar Spell Check' and 'Scalar Spell Check In Boehl Notation'; keep one. Bibliography530–531 distinguishes the2024published BGS article from the2022manuscript, specifies the inspected OccBin technical appendix/code, and calls local project material local provenance rather than a published source. No clipping or broken reference visible.

Exit: The references preserve source versions and computational conventions. They do not by themselves establish that every literature requirement has been met.

## Completed v3 review and priority

Actual continuous rendered coverage is physical PDF pages335–531inclusive, read as ordered individual pages in batches of at most six. This report is bound to frozen `build_evidence/monograph_v3/bgs_release_candidate_2026_10_21.pdf`,531pages,SHA256 `00fa715162e0d01df8dd3ddd2348123d652505dc13ff9b783d7109d14c8b7773`. It does not certify a later source edit or PDF. Human acceptance remains pending.

Priority1 scientific correction: sigma_c is relative risk aversion / consumption curvature, not household portfolio adjustment (v3PDF479,486,488). The BGS primary extract identifies it at264–265and1782–1790, with Figure5caption1878–1882. Correct the three technical-archive occurrences and retain pac as the distinct portfolio-adjustment cost. Root reports this source correction after v4; it is not rendered in v4 and requires the final narrow build check.

Priority2 source/history corrections: the unrepaired synthetic generator used unit fallback scales, not estimated sigmas (453); old B16 and no-posterior statements need past tense (459/464); the lower-bound-path heading must name local reconstructions (441). Interval counts require their nominal90%definition before interpretation. These were sent to root; v4 regression is recorded separately.

Priority3 teaching repair: Chapter21's repeated openings and misplaced examples, C75product/Euler steps, C57trend correction, Ch20conditioning and local reminders, liquidity recursion, and P093amplitude order need the reported manuscript changes checked in v4. Broader residuals are repeated generic diagrams and dense duplicate chronological recaps in the technical record; these remain a monograph-voice concern even where scientific qualifications are correct. Duplicate Boehl headings at528are a simple remaining navigation defect.

Substantive improvements over baseline include current versus historical model identities, explicit invalid generating definitions, nominal-interval/count interpretation, finite-sample truth-versus-mode distinctions, plotting and sampler conventions, absence of a known-mode prerequisite for MCMC, corrected historical spell-index labels, positive component/log-vector definitions, and qualified NK pricing/source corrections. Compilation and this review do not certify human readability or full scientific replication.

## Targeted consolidation advice for the author

These source anchors refer to the revision present when inspected; use the named paragraph or label if line numbers move. They concern the frozen v3 reading, not a certification of later builds.

- `parts_v_vi_scientific_reader_route.tex:1041`, section 'Turn The Evidence Into A Diagnosis': replace the five-premise list and two explanation paragraphs with one transition: 'The replay and comparison results now let us locate the remaining disagreements. We begin with the capital stock that the purchase is meant to finance, then follow the bank's valuation of that stock and the prices and observations through which the effects are measured.' Keep the section label if referenced; a new overview diagram is unnecessary.
- `errors_and_gaps_linear_synthesis.tex:13–86`: omit the wherebox, current `sme_scene_errors` include, four-question list, duplicate chain diagram, generic classification paragraph and gentleaside. Proceed into 'First Break: The Capital Clock'. If the section-level label is referenced, preserve it. The opening should not promise that every scientific reason is complete before the missing derivations have actually been repaired.
- Preserve `sme_scene_errors.tex:13–30`'s distinct numeric capital-clock example beside the capital-payoff subsection, with one sentence that its K_t is a beginning-period stock while the surrounding K^p_t denotes end-period installed capital. Its 'wrong105' example must explicitly be a hypothetical pre-installation/pre-depreciation misuse, not an alternate valid capital-accounting convention.
- Move `sme_scene_errors.tex:34–46`'s saved-class-path example into the existing compatibility subsection (around synthesis source386's rendered discussion). The local recovery/hashes distinction is useful; the second account of the same example at the opening is not.
- Move `sme_scene_errors.tex:50–61`'s x=2 outside |x|<1 example beside the actual Appendix K inherited-root restriction. It then explains a concrete result instead of opening a second chapter.
- Put `sme_scene_errors.tex:65–76`'s margin equation and sign criteria immediately before the local regime-path diagnosis. Preserve its label. Use the same shadow-rate symbol already in the nearby material, or explicitly equate them.
- Omit `sme_scene_errors.tex:78–111`'s positive-evidence recap, repair recap and narrative instructions after the examples have been integrated. All unique positive findings remain in the first half of Chapter21; those sections can be recalled with one precise sentence where needed.

Specific first-use repairs: the pac warning in `parts_v_vi_scientific_reader_route.tex:965–972` should state the helper's shortest empirical90% interval convention (already established in `technical_evidence_archive.tex:3617–3639`) before drawing attention to the mean. Suggested wording: 'The helper computes a shortest empirical90% interval, although the printed headings suggest fifth and ninety-fifth percentiles. For a skewed or multimodal distribution, the mean can lie outside this interval. The exact route reproduces the row; resolving the label and assessing the draws are separate tasks.' A shortest empirical interval need not be a unique highest-density region, especially for multiple modes; keep the implemented convention precise.

For C.75, `errors_and_gaps_linear_synthesis.tex:230–255`, show the differential of Omega=M H and H=(1−theta)+theta(1+mu)nu_n locally, then the steady-state-normalized Euler equation leading to0=r^d_(t−1)+E_(t−1)hat M_t. Preserve the conditional news distinction. For C.57/C.68 at449–480, state that the displayed h/gamma form follows from level C.4 and trend division whereas printed C.57 has h gamma, and define iota_w as non-reset wage indexation before using it.

`visual_master_catalog.tex:755–757`, P093, is the concrete amplitude-axis error on PDF385. Its timeline orders 'larger scales fail' before accepted0.15 and treats an inference caveat as a location. A replacement axis should order tested amplitudes numerically and place 'no full-amplitude recovery inference' in the caption; a textual replacement is sufficient.

