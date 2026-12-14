# Tail review: bounded v4 regression

## Binding, scope and method

Reviewed PDF: `../../build_evidence/monograph_v4/bgs_release_candidate_2026_10_21.pdf`.
SHA256: `d0decce009e5d096bbeee1890881377bcf162d521519d928e041b4ebca7d9063`.
529physical pages; printed Arabic folio is physical page minus15.

This is a bounded regression after the continuous v3tail reading recorded in
`tail_revised_review.md`. The earlier continuous reading covers physical
pages335–531of v3, SHA256
`00fa715162e0d01df8dd3ddd2348123d652505dc13ff9b783d7109d14c8b7773`.
It must not be represented as a continuous v4reading. Page-map similarity was
used only for navigation. V4pages below were actually viewed as separate
105dpi images in ordered batches of at most six, with equation and caption
inspection. Images are in `tail_final_rendered/`.

Actual v4pages inspected:352–365,371,373–390,398–400,451,456–462.
Total44pages. No economic experiments, model edits or manuscript edits were
performed by this reviewer.

The preflight was to test whether the reported manuscript repairs answer the
specific v3reader interruptions, preserve source/model distinctions, and
introduce no local mathematical or notation error. More pages, fewer repeated
paragraphs, compilation and reviewer agreement are not acceptance criteria.

## Findings at the repaired locations

###352–357: scalar and vector conditioning

The chapter now starts with one hidden bank-net-worth state and one noisy
observation. Page354shows the two-square expansion, the completed square,
variance PR/(P+R), posterior mean and numerical gain before the likelihood.
The extra constant equals the predictive residual term and is independent of
the hidden state. The interpretation of measurement noise and state
uncertainty follows the algebra.

Page355defines the fixed-regime Gaussian reference and independent shocks
before the covariance calculation. Page356derives the joint covariance of
state error and observation innovation, sets Cov(e−Kv,v)=0, invokes joint
Gaussianity and expands the remaining variance. The reader can reconstruct
the gain, state mean and covariance update locally. Page357then distinguishes
this exact linear-Gaussian reference from the ensemble approximation used
when regime selection changes. The new mathematics is coherent in the
declared reference setting and rendered without clipping.

###357–365: observation notation, local reminders and candidate identity

Page357introduces y_t^Y for output and reserves y_t for the observation
vector. **Incomplete repair:** page358Eq20.20still uses −y_t in the
GDP-denominator expansion, and the flexible-output paragraph says the gap is
y_t−y_t^f. Both mean scalar output. Use y_t^Y consistently and define the
flexible-output counterpart locally. Sent to root for final correction.

Page360now recalls the bank incentive constraint, defines eta,nu_k,lambda,
states positivity conditions for leverage and gives the scalar second-derivative
chain rule before the vector Hessian. This supplies the necessary local
premises while preserving the density-Jacobian qualification. Page363names
historical B16with liquidity disabled before the numerical decomposition,
then separately names the active-liquidity four-point comparison. Page365
derives the historical liquidity helper from its recursion before the fixed
point, distinguishes a nonzero denominator from convergence of a continuation
sum, and contrasts the source's current funding benefit. These repairs pass
the bounded comprehension check.

###371and373–390: diagnosis sequence and relocated examples

Page371states the shortest empirical90%interval before discussing the pac
mean; it explains why the printed fifth/ninety-fifth-percentile labels are
misleading and keeps interval labeling separate from sampler exploration.

Pages373–375now move directly from the available evidence into the capital
clock. The old chain of repeated openings has been consolidated. The numeric
100/5/0.05capital example is beside the dated-payoff problem and explicitly
names the hypothetical wrong105production use; the beginning-stock versus
end-stock convention is local. The investment shock conversion and full
capital laws remain, so the teaching repair has not deleted the mathematics.

Pages376–377show the Omega=M H product differential, the positive-reference
proportional form, the normalized Euler relation and conditional versus
realized valuation news. The safe-real-return convention is stated before
the negative conditional term; nominal-real conversion is retained. This
repairs the missing bridge without pretending a sign flip alone defines a
complete stochastic economy.

Pages379–380show liquidity recursion before the fixed point and preserve the
source/helper difference. Page380explicitly recalls printed C.57's h gamma
versus the derived h/gammaand defines iota_wbefore the wage equation. The
source correction is visible where the corrected result is repeated.

Page383replaces the erroneous ordered-amplitude timeline with a direct
0.15sigma_jversus1.0sigma_jcomparison. Its caption says earlier larger-scale
attempts failed under their historical conditions; the repaired test does not
establish full-amplitude recovery. It no longer implies the higher amplitude
was never attempted.

Page384places the saved-class-path example beside compatibility repair;
385places x=2outside|x|<1beside the stale admissibility predicate;387places
the signed lower-bound margin immediately before path validation. Each
example now explains the defect at the point of use. The source/candidate,
local/author-path and numerical/economic distinctions remain intact.

The diagnosis still contains many generic question-and-diagram interruptions,
and the four appendix summaries recur at373and388–389. The most severe
multiple-start defect is repaired, but this is not a clean bill of health for
the whole monograph voice. Human continuous reading remains necessary.

###398–400: technical-record entry

The opening now names Chapters20and21and describes the following material as
a supporting record of definitions, model versions and numerical comparisons.
It also states that the historical computations did not evaluate the complete
corrected manuscript system. The stale 'preceding computational chapter' and
'Chapter17' references are gone at the inspected locations. Repeated generic
taxonomy diagrams remain, which limits the improvement in continuous reading.

###451and456–462: synthetic chronology and interval counts

Page451now states the unit-scale fallback and calls early amplitudes nominal
multipliers of an unrepaired generator. The ladder no longer falsely claims
to have multiplied estimated B16sigmas. Its nominal 'true' vector quotation
is closed. The passage preserves numerical comparison values while withdrawing
the false recovery interpretation.

Page456defines fifth–ninety-fifth equal-tailed intervals as nominal90%when
41/42first appears in the chronological recap, and states correlated-row and
descriptive limitations. Page457uses past tense for the restricted-B16closure
audit and explains why later chains were a new stage rather than a
contradiction. Pages458–461maintain the correct distinctions:38/42is about
90.5%,41/42is not inherently better,42correlated rows are not42independent
replications, truth need not maximize a finite-sample posterior, greater
best-found values can follow from more search, and split/drift checks are
separate exploration diagnostics.

**Residual historical-tense defect:** page462top still says 'The honest
scientific classification is therefore: use limited B16as the named
validation model...' before later paragraphs replace it with active
liquidity. Change this to an explicitly historical decision for the next
bounded exercise. The local candidate identities are otherwise preserved.
Sent to root. The long29-item recap remains cumbersome as prose; no claim is
made that a corrected qualifier alone turns that chronology into a fluent
argument.

## Post-v4source corrections requiring final rendered confirmation

The continuous v3reading found a substantive Figure5label error at
PDF479,486and488. The technical archive called sigma_c a household
portfolio-adjustment parameter/comparison. The primary BGS extract defines
sigma_c as relative risk aversion / consumption curvature (lines264–265and
1782–1790); the Figure5caption at1878–1882specifies the dashed prior-mean
comparison sigma_c=1.5. It is distinct from portfolio-adjustment-cost pac.

Root reports correcting all three active archive occurrences after v4,
including an Euler/hours mechanism reminder. These changes are source
corrections outside this frozen v4PDF. They need inspection in the final
build, together with the two local residuals above. The adjacent duplicate
Boehl headings at v3PDF528were also reported as a simple navigation repair.

## Disposition

The inspected v4repairs materially improve local teaching, conditional
probability exposition, source fidelity and historical interpretation.
The remaining output-notation and historical-tense fixes are concrete and
bounded. Sigma_c is a material source correction found during the completed
tail reading and remains outside the reviewed v4render. Repeated technical
introductions and diagrams remain an explicit prose limitation. This report
does not certify human acceptance, full-document coherence, posterior
convergence, or scientific replication.
