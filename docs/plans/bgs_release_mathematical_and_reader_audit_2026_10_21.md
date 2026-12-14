# BGS release audit: mathematical correctness and reader comprehension

Date: 2026-10-21, Asia/Hong_Kong.

Status: **release blocked by reproduced defects; diagnosis and proposed execution
plan, not a completed manuscript repair or release authorization**.

## Objective and scope

The reader should be able to reconstruct the report's economic mechanisms and
nontrivial derivations from the report itself, with graduate-level mathematical
preparation but without keeping the source papers or repository open. The
existing target is an educated economist or technically literate committee
member. Source papers remain necessary for checking attribution and the wider
literature; they must not supply steps promised by the report's own exposition.

The target is `docs/AIpostdoc/finalBGS/bgs_final_2026_08_12.pdf`, 526 PDF pages,
SHA-256 `51701e99c8f61aa0806f91b0d6b572556c4520e8245b10dc28847105eb346b11`.
The wrapper of the same name includes the August 9 source tree. Preserve this
dated snapshot and its historical review records. A successor candidate must
have its own source/PDF binding and must not silently replace the dated release.

This response to the PI's question diagnoses the three examples, checks the
previous review evidence, and specifies how to produce a defensible release.
It does not claim an exhaustive review or change scientific conclusions,
model files, numerical evidence, or the manuscript. No new research runs are
needed to establish the defects below.

## Skeptical preflight and evidence contract

The question is whether the manuscript teaches mathematically consistent
relations and supplies their dependencies. The comparator is the exact PDF
named by the PI, its active TeX, and the relevant source equations—not another
similarly named historical draft. A clean build, a filled review field, and an
equation count cannot pass this question.

The preflight found two material flaws in simply repeating the earlier review:

1. The old equation reviews often assert that definitions, assumptions, and
   transitions were checked without giving the definitions or reconstructing
   the transition. Such a review cannot distinguish a correct explanation from
   the examples that the PI found.
2. Existing page mappings are not reliable for this PDF. For example, the old
   inventory locates the reset-price FOC on PDF page 31, but it is on PDF page
   28, printed page 13. The retained auxiliary file also reports different
   printed page numbers. Repair work must rebuild the active include tree and
   bind findings to labels plus current PDF and printed pages.

The revised diagnosis passes preflight because it inspects the actual rendered
examples and writes out the missing mathematics. The proposed whole-volume
execution remains subject to independent plan review and fresh coverage.

| Choice | Provenance and justification | Failure mode and early check | Status |
| --- | --- | --- | --- |
| Exact August 12 PDF | PI-specified artifact | Editing an inactive duplicate; verify compiled include/SyncTeX path | Baseline |
| Prepared economist as reader | Existing report reader contract | Assuming familiarity with notation introduced only later; test preceding-page knowledge | Working assumption |
| Local SW source | Durable corpus, ECB WP 722 with model appendix | Confusing nonlinear and linear notation; inspect both source equations | Source witness |
| Existing audit inventory | 1,394 equation entries, 809 structural units | Includes and stale positions can misstate rendered coverage; regenerate and reconcile | Navigation aid only |
| Independent mathematical and learner reviews | Three different observed failure classes | Agreement or generic praise without working through a result; require concrete derivations and interruption points | Proposed verification |

The release criterion is complete substantive review of the rendered document,
with no unresolved mathematical errors or comprehension-blocking gaps in the
claims it actually makes, and a positive independent-reader and PI verdict on
the final candidate. Source uncertainties can remain only when accurately
explained and the conclusions do not depend on resolving them.

Missing terms, undefined essential variables, inconsistent units/timing,
unjustified implications, source drift, missing coverage, and regressions veto
release. Build warnings, symbol searches, counts, and reviewer scores are
diagnostics only. A source ambiguity triggers source inspection or an explicit
qualified presentation; it does not justify silently choosing a model branch.
This work cannot establish exact full-BGS replication, empirical truth, posterior
convergence, product readiness, or the absence of all possible errors.

## Reproduced defects and required repairs

All anchors below refer to the PI's PDF. These rows are a seed issue list, not
an exhaustive list. All remain open until the TeX is repaired and reread.

| ID | Anchor | Finding | Required reader-facing repair |
| --- | --- | --- | --- |
| R01 | (7.5)–(7.10), printed p. 105 / PDF p. 120 | The same productivity symbol is used as a multiplicative level and as its additive log deviation without a conversion. | Define the positive productivity level and its log deviation; make (7.5) use the exponential under the linear-shock convention; show the marginal-product log calculation. |
| R02 | Display after (7.55), printed p. 113 / PDF p. 128 | Hats, steady-state bars, detrending, and the spending normalization are missing. | Start from the level resource identity; define deviations around the balanced-growth path; derive each coefficient and the spending conversion. |
| R03 | (1.23)–(1.24), printed p. 13 / PDF p. 28 | The FOC is obtainable, but the derivative, rearrangement, and what the firm holds fixed are compressed into one assertion. | Show the product rule, demand derivative, common multiplier, and the assumptions permitting differentiation inside the discounted expectation. |
| R04 | Definition after (1.26), printed p. 13 / PDF p. 28 | `MC` is explicitly nominal in (1.23), but `log(MC_t / MCbar)` is then called a deviation of real marginal cost. | Introduce `MC_t/P_t` explicitly before taking its deviation, and propagate the distinction through the reset-price recursion and Phillips curve. |
| R05 | Prose before (7.52) and display after (7.55) | All three coefficients are called steady-state shares, although the utilization coefficient is a marginal cost coefficient under the usual zero-cost-at-normal-utilization normalization. | Distinguish consumption/investment shares from the derivative of utilization costs. Do not take logs of a utilization-cost component whose steady state is zero. |

### R01: level productivity and its log

SW's model appendix, section 1.2, equations (1)–(2), uses a positive
multiplicative productivity level and specifies a process for its logarithm.
The linear model uses an additive productivity deviation. This is a notation
translation problem in the report, not evidence that the source production
function is wrong.

Use, for example, `A_t = exp(epsilon_t^a)` with steady-state productivity
normalized to one. Then

\[
Y_t(i)=e^{\varepsilon_t^a}[K_t^s(i)]^\alpha
       [\gamma^t L_t(i)]^{1-\alpha}-\gamma^t\Phi.
\]

The marginal product before log transformation is

\[
\operatorname{MPL}_t(i)=(1-\alpha)e^{\varepsilon_t^a}
 [K_t^s(i)]^\alpha\gamma^{t(1-\alpha)}L_t(i)^{-\alpha}.
\]

Taking the log relative to its balanced-growth reference path cancels constants
and trend terms and gives `mpl_t = epsilon_t^a + alpha(k_t^s-l_t)`.
If instead `epsilon_t^a` denotes the positive level in (7.5), (7.10) needs its
log deviation. Retaining both meanings without stating the conversion fails.

### R02 and R05: accounting, detrending, and different deviation scales

SW's model appendix, section 1.7, equation (27), printed p. 53 / PDF p. 54,
states

\[
Y_t=C_t+I_t+G_t+a(Z_t)K_{t-1}.
\]

Here `Z_t` is the utilization rate; `a(Z_t)` is its resource cost per unit of
predetermined capital. They are different quantities. For a positive quantity
`X_t`, define `hat X_t = log(X_t / bar X_t)` where `bar X_t` is its
balanced-growth reference path. Then
`X_t - bar X_t = bar X_t hat X_t + second-order terms`.

At normal utilization `bar Z=1`, with `a(1)=0`, first-order expansion gives

\[
\widehat Y_t \simeq
 \frac{\bar C_t}{\bar Y_t}\widehat C_t
 +\frac{\bar I_t}{\bar Y_t}\widehat I_t
 +\frac{a'(1)\bar K_{t-1}}{\bar Y_t}\widehat Z_t
 +\frac{G_t-\bar G_t}{\bar Y_t}.
\]

There is no first-order capital-deviation term from utilization costs because
its coefficient is `a(1)=0`. The utilization FOC makes `a'(1)` the steady-state
real rental rate. The ratio uses capital entering current production and must
be translated consistently into the source's detrended `k_y` convention.

The last term is an output-scaled level deviation. It equals
`g_y hat G_t` to first order if `hat G_t = log(G_t/bar G_t)` and
`g_y = bar G_t/bar Y_t`. Thus one may either retain a uniform log-hat convention
and include `g_y`, or explicitly define an exceptional output-scaled spending
deviation. The existing sentence “writing hats as lowercase variables” does
not perform this conversion. The shock innovation scale must also be converted
consistently when linking the spending process to SW's linear equation (1).

### R03: the omitted first-order-condition calculation

Write `p = P_t^*`, `Q_j(p) = (p/P_{t+j})^{-epsilon_p}Y_{t+j}`, and
`w_j = (beta theta_p)^j D_{t,t+j}`. An atomistic firm takes aggregate prices,
demand, discount weights, and the stated marginal-cost path as given. Assume
`p>0`, `epsilon_p>1`, an interior optimum, and enough convergence/integrability
to differentiate the expected sum. The displayed objective treats marginal
cost as independent of the firm's price. Then

\[
Q_j'(p)=-\frac{\varepsilon_p}{p}Q_j(p),
\]
\[
\begin{aligned}
0&=E_t\sum_j w_j\frac{\partial}{\partial p}
                  [(p-MC_{t+j})Q_j(p)]\\
 &=E_t\sum_j w_j Q_j(p)
       \left[1-\varepsilon_p\frac{p-MC_{t+j}}{p}\right]\\
 &=E_t\sum_j w_j Q_j(p)
       \left[(1-\varepsilon_p)+\frac{\varepsilon_p MC_{t+j}}{p}\right].
\end{aligned}
\]

Multiply the entire equality by `-p/(epsilon_p-1)`, a nonzero quantity known
at time `t`. This gives (1.24). It is the discounted sum that is zero;
individual future markup errors need not be zero. The text should state this
economic meaning and the flexible-price limit after the algebra.

R04 is a distinct downstream repair: the correct real-cost deviation under
the nominal-cost notation is
`mc_t = log[(MC_t/P_t)/(bar MC_t/bar P_t)]`. A derivation of (1.26) must use
that definition; the previous FOC alone does not explain its recursion.

## Why the previous audit cannot close these issues

The August 12 final ledger is
`docs/AIpostdoc/finalBGS/bgs_reader_journey_transition_repair_2026_08_09_whole_document_audit_final_2026_08_12/whole_document_audit_final.json`.
For example, its review of `eq:sw-intermediate-production-level` says:

> Definitions and timing are checked against the adjacent prose and source
> anchor bgs_mathematical_economic_teaching_reconstruction.tex:4574.

Its review of the reset-price FOC similarly says the equation “establishes the
local relation needed for the next prose consequence.” Neither statement
records the level/log distinction, the nominal/real distinction, or the missing
algebra. These are inadequate evidence, regardless of whether a structural
validator accepts the record. The ledger also has `independent_reader: null`
and `pi_verdict: null`. The release record itself explicitly withheld
mathematical truth and publication readiness.

Rechecking the existing ledger on 2026-10-21 with
`python3 scripts/scholarly_whole_document_audit.py validate --ledger <ledger above>`
returned exit code 0, `accepted: true`, and
`failed_or_unresolved_findings: 0`, despite R01–R05 above. The tool explicitly
calls its result `process_evidence_complete_not_readability_certified`.
This directly demonstrates that passing this validator cannot serve as the
substantive release test. Its output is retained at
`/tmp/bgs_release_diagnosis_2026_10_21/prior_audit_validation.json`.

Preserve this record historically, but reopen substantive correctness and
comprehension judgments. Carry over locations and genuine source evidence only
after verification. Do not copy old pass labels into a successor.

## Execution sequence for the complete release candidate

1. **Bind the manuscript being reviewed.** Freeze the August 12 source/PDF,
   rebuild into an isolated directory with SyncTeX, and regenerate the active
   document/Part/chapter/section/display hierarchy using the existing scholarly
   audit tools. Reconcile it against rendered pages; include unnumbered displays,
   material inline mathematics, captions, tables, and prose claims. Hidden or
   inactive TeX is not evidence of rendered coverage. Keep one consolidated
   defect record; do not build another authoring runtime.
2. **Diagnose every section and every mathematical transition.** Read in
   ordered segments of at most six normal-resolution pages. Carry the actual
   reader's knowledge forward. For every displayed relation, identify its role,
   definitions, units, timing, exact source, assumptions, and exact/approximate
   status. For every claimed implication, identify the predecessor equations
   and reconstruct the substitutions/derivative/expectation/linearization.
   Check ordinary claims, figures, and conclusions too. Prioritize Chapters 1
   and 7 to calibrate the method, then cover the entire volume before claiming
   diagnosis complete. Coverage cannot be filled with template assertions.
3. **Repair the actual TeX in coherent sections.** Every confirmed issue needs
   a concrete before/after passage. Define notation before use, show missing
   steps where the reader needs them, and make source-versus-local derivations
   explicit. Check all rendered repetitions and downstream uses. Preserve
   equations, qualifications, citations, and substantive conclusions; investigate
   every deletion. Do not shorten the report by discarding unresolved mathematics.
4. **Challenge and regress the candidate.** A mathematical reviewer must
   reconstruct the result from primitives and inspect sources. A separate
   low-context reader must explain the argument using only the preceding text
   and current section. For each repair, rerun the downstream chain and reread
   its whole Part; after every two Parts, reread the cumulative prefix. The
   author resolves concrete findings, then the affected material is reviewed
   again. Use symbolic/numerical tools selectively for decisive identities;
   they cannot certify economic assumptions or readable exposition.
5. **Review the frozen complete PDF.** After all local repairs, perform a final
   continuous whole-document read, rebuild/reference/rendering checks, and a
   content-preservation comparison. Review the actual final hash, not a prior
   draft. The independent reader and PI judge the complete report. Any material
   late edit reopens the affected reviews and downstream references. Only then
   create the proposed release package for the PI's release decision.

Use R01–R03 as known-failure calibration cases, plus R04–R05 as collateral
findings. A proposed reviewer/process must be able to expose the original
defects and explain why the corrected versions work. Give the independent
reviewer the passages before the author's diagnosis; otherwise agreement may
just reflect the supplied answer. These are development checks, not held-out
evidence of general review ability.

Each issue record needs only what supports repair: stable equation/section
label; current PDF and printed page; precise defect; source or derivation;
affected dependents; TeX change; verification; unresolved/repaired status.
Keep mathematical correctness, source fidelity, reader comprehension, and
rendering verdicts distinct. A genuine research uncertainty may be explained;
a missing proof of a claim retained as established may not be relabeled a caveat.

## Current decision and restart point

| Decision | Primary criterion | Vetoes | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Reopen release review | Three reported failures reproduced; additional local defects identified | Level/log and nominal/real inconsistencies, undefined normalization, omitted derivation | Full incidence elsewhere has not been assessed | Rebuild/bind the exact source and calibrate the substantive review on Chapters 1 and 7, then complete diagnosis | No completed repair, exhaustive audit, release readiness, or guarantee of zero remaining errors |

This plan and its issue examples are preparation for manuscript work. They are
not thesis progress or reader-facing improvement: the manuscript body is
unchanged (`baseline_only_no_material_thesis_delta`). A continuation must
produce and verify TeX/PDF changes after diagnosis; another review memo alone
does not close these issues.

## Inspection record

- Repository commit at inspection: `f26063c22d56eeb128bb7552ab9dfa402d75b22a`;
  worktree was clean at entry.
- Environment: local Python 3 with PyMuPDF, `rg`, `pdfinfo`, and `sha256sum`;
  CPU document inspection only, no scientific runtime or GPU initialization.
- Actual PDF pages visually inspected: 28, 120, 128; SW source PDF pages
  49, 50, and 54.
  Adjacent TeX and extracted source text were also inspected. This is a bounded
  diagnosis, not a continuous whole-report read.
- Source: durable
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/01_primary_foundation_candidates/smets_wouters_2007_ecbwp722.pdf`;
  official URL `https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp722.pdf`;
  previously captured hash
  `0ab0751431577f07c966a3a6ee54e3911adc7aa1d717dbdb8b07718715465e52`.
  Inspected the relevant model/appendix equations; no new empirical claim.
- Both required mission-control validators returned `accepted: true` for
  structural consistency only. The industry-DSGE lane remains separate.
- Temporary renders: `/tmp/bgs_release_diagnosis_2026_10_21/`.
- The serious-run manifest fields for data, seeds, sampling wall time, and
  GPU mode are inapplicable: no experiment or stochastic comparison was run.
