# Phase 11 Batch 02 Tranche 04 Notes: Dynare Bridge, OBC Approximation, And Committee Report Assembly

Date: 2026-07-07

Scope:

```text
phase11_batch02 rows 39-55
macro buckets: M04, M08, M06
theme: same-surface Dynare bridge, OBC exactness/approximation, and final-report claim gates
```

These notes close the remaining direct-reading tranche for Batch 02. They do
not complete Phase 11, lesson saturation, or V5 readiness.

## Main Finding

The last Batch 02 tranche reinforces a three-layer lesson that the process
history must make easy for a human reader:

1. pydsge--Dynare agreement is a surface-specific bridge, not a final model
   verdict.
2. OBC/lower-bound counterfactuals require a separate exactness versus
   approximation vocabulary.
3. The final BGS report became a claim-gated scientific dossier, not merely a
   polished PDF.

This tranche is important because the artifacts look deceptively final:
Dynare logs print posterior-looking tables, generated `.mod` files are long and
complete-looking, and committee dossiers have executive verdicts. The evidence
shows that the project learned to keep those outputs tied to exact claim
classes.

## Evidence Read

### `d171_synth_first1_n187.mod`

The D171 synthetic likelihood `.mod` file is a long lineage witness. Its header
walks backward from D171 to D139A, D76, D75, D74, D64, D63, D62, D61, and D56F.
It also states repeatedly that the file is package-local and bounded: no
posterior, no MCMC, no source edit, no counterfactual, and no final BGS truth
claim.

The body contains the D56F dynamic-parafunc bridge. Derived quantities are
recomputed as `DYN_*` model-local expressions inside the model block rather
than treated only as static assignments. The equations are named against YAML
line anchors and carry flags such as `CBL_EXECUTABLE_CONVENTION_FLAG`,
`QE_OBSERVABLE_MEASUREMENT_FLAG`, and `OBC_ZLB_NO_RUN_GUARD`.

Lesson: generated `.mod` files are not just code. In this project they became
scientific memory objects: lineage, source anchors, parameter restrictions,
claim boundaries, and bridge assumptions are visible in the file itself.

### `d318_headline_delta_summary.tsv`

The D318 headline table compares baseline, official no-rate-shock, no-CBL,
no-CBL/no-QE-bond, and no-CBL/no-QE-bond/no-QE-capital masks across plotted
variables. The table has finite values and useful magnitude comparisons. It
also shows that some masks leave CBL nearly zero while other macro and
financial variables move.

Lesson: this is a headline comparison surface, not an exact OBC validation
certificate. It helps a reader see the scale and direction of mask effects,
but it cannot by itself decide whether official masked paths are exact
occasionally-binding-constraint solutions.

### `d63_candidate_mh40_dynare_stdout.log`

The D63 Dynare log is a trap for a casual reader. Dynare prints a posterior
estimation table, runs a 40-draw single-chain random-walk Metropolis-Hastings
mechanics check, and reports posterior means and HPD intervals. The run is
finite, fast, and impressive-looking on the page. But it is only 40 draws, one
chain, and the project consistently labels it a bounded mechanics diagnostic.

Lesson: future tooling must identify "posterior-looking output" and force the
claim class to remain diagnostic unless the sampler contract actually supports
posterior convergence or posterior-moment interpretation.

### `d67_matching_update_report.md`

D67 is one of the clearest same-surface discipline artifacts. It says D63 and
D64 match the pydsge observable/data contract at the name, column, and row
level; both include a dynamic-parafunc bridge; both have finite 43-row mode and
covariance objects; and both pass Cholesky. It then states the noncertificate:
D63 and D64 are restricted 43-estimated-row Dynare surfaces, while the pydsge
YAML prior surface has 54 prior rows, and no pydsge likelihood/filter parity
run has been performed.

Lesson: implementation parity is layered. Observable/data matching, dynamic
derived-quantity recomputation, finite Hessian, and pydsge likelihood parity
are different gates.

### `dynaremcp_bgs_real_test_subplan_consistency_audit_2026-05-14.md`

The early consistency audit is more sophisticated than a quick history would
suggest. It already records target-class non-transferability, branch/node
search, three-round node discipline, anti-drilling budgets, chapter readiness,
invalid premature under-spend, and the distinction between diagnostic `.mod`
files, implementation-ready `.mod` files, partial thesis candidates, and
thesis-grade candidates.

Lesson: the project did not lack governance concepts in May. The repeated
failure was that those concepts were not yet reliably enforced by a durable
controller that kept pushing safe next operations and translated evidence into
reader-facing substance.

### `d318_noer_al_obc.mod`

The D318 OBC `.mod` witness is a package-local preflight object built from a
long restricted lineage. It incorporates D246 paper-shadow deltas and sets
`NU_CBL=0` in both the static assignment and model-local `DYN_NU_CBL`. Its
header explicitly forbids posterior, final-BGS, OBC, effect-size, and
paper-error claims.

Lesson: OBC and CBL work often required changing the mathematical object being
tested. Such changes are valuable diagnostics only when the file labels the
object and forbids promotion to final truth.

### `d23 path_signature_summary.tsv`

D23 records branch-local lower-bound path signatures over monetary shocks. It
reports parser/Dynare/extract status, binding counts, clamp errors, minimum
`rn-xbar`, and maximum policy, macro, financial, QE/CBL, capital, growth, and
rate movements for several branch vectors and shock sizes.

Lesson: OBC diagnostics matured around typed signatures. A binding count or
finite path is useful because it localizes behavior; it is not automatically a
policy-effect validation.

### `bgs-branch-iter09-obc-placeholder/branch_report.md`

This early branch report states the core OBC problem in miniature. The source
placeholder `r=rn` is a valid witness for pydsge-style OBC syntax, but as a
standalone Dynare-style equality it hides the constrained regime. The branch
must be tagged as an OBC runtime placeholder, not treated as an ordinary
unconstrained equality.

Lesson: the exactness problem was visible early. The late OBC work was a
mature version of an old insight: lower-bound equations need runtime regime
semantics, not only static equalities.

### `d262_common_sense_scope_read.md`

D262 is a narrow common-sense read of a timing-shift test. It says the report
is understandable: shift official masks by up to two quarters, rerun exact
candidate logic, and check whether flags disappear. They do not. It also says
the report does not overclaim because the timing-offset hypothesis is only a
narrow clue and the OBC/effect-size blocker remains open.

Lesson: common-sense review was useful when the target class was narrow and the
review asked whether a reader could understand the limitation, not whether the
scientific problem was solved.

### `policy_qe_obc_c80/derivation_report.md`

The early OBC derivation report records the complementarity fact:

```text
r=max(x_bar,rn) iff r>=x_bar, r>=rn, and (r-x_bar)(r-rn)=0.
```

It also blocks the dossier pending typed OBC inspection, runtime semantics
validation, inequality metadata in diagnostics, and full policy/QE closure.
The addendum explicitly says that product-zero insufficiency and the source
`r=rn` placeholder are local subclaims, not full runtime validation.

Lesson: the mathematical seed of the later accepted-approximation discussion
was present early. Exactness requires inequalities and regime semantics, not a
single equality or a local algebra proposition.

### `bgs_d154_b16_obc_approximation_flag_source_method_defense_plan_2026_06_29.md`

D154 is the plan that turns OBC flags into a source-method question. It starts
from D153: baseline paths are flag-free, official cumulative counterfactual
masks are finite but flagged with pydsge flag code 1 around crisis/ZLB dates,
longer horizons do not clear all flags, and no source-default flag code 2
appears. It then asks whether flagged finite paths can be defended as an
author-code/package approximation, whether a source-backed repair exists, or
whether effect-size reporting must block.

Lesson: author code that ignores or discards flags is behavior evidence, not
scientific approval. OBC approximation needs a method defense and nonclaim
boundary.

### `d234_committee_reproducibility_surface.py`

D234 makes the limited-B16 report surface executable. The script checks that
the package-local pydsge YAML copy, data copy, Dynare replay `.mod`, Dynare
mode object, same-surface mapping table, objective-accounting table, and code
surface map exist. It writes SHA256 file manifests, a fresh-student
reproduction checklist, a plain blocker-status table, a report patch, a phase
result, and a run manifest.

It also hard-codes the crucial interpretive boundary: the pydsge likelihood
and Dynare-implied likelihood agree closely on the limited-B16 surface, but
that does not make limited B16 final BGS code and does not validate OBC,
effect sizes, synthetic recovery, or posterior convergence.

Lesson: a serious final report needs reproducibility surfaces that a fresh
student can inspect. The tool should generate these surfaces with hashes,
checklists, and claim boundaries.

### `d133_required_artifact_validation.tsv`

D133 validates the required artifact set for a B16 acceptance packet. It checks
the plan, D132 result JSON, close record, senior readout, two HDF replicate
backends, restricted comparator JSON, earlier restricted report and PDF,
senior-PI acceptance packet, active-CBL blocker evidence, no-CBL robustness
evidence, B16 source backend, and D117 preflight.

Lesson: acceptance packets became concrete file-evidence bundles. The process
history should explain that these are evidence surfaces for a restricted
claim, not bureaucratic clutter.

### `d63_candidate_mode_gate.mod`

The D63 mode-gate `.mod` file is a narrower ancestor of the later D171/D318
lineage. It labels the source-first wage/PAC repair, active `phi_y` and `LEV`
integration, source `zeta_w` and `lamb_cbl` support, and dynamic-parafunc
bridge. It also states that this is a bounded diagnostic only.

Lesson: D63 shows the transition from raw branch labels to executable
candidate witnesses. The file is useful precisely because it says what it is
not.

### `final_review_committee_bgs_dossier_d158.tex`

D158 is a mature committee verdict document. It separates the public
author-output headline LSAP counterfactual from independent structural
validation. It reports the D140 author-output numbers, the D139A limited-B16
pydsge--Dynare bridge, the D153--D157 OBC flag block, and the remaining
active-CBL/full-54 boundaries.

Its final scientific verdict is not "the paper is wrong." It says the public
author-output headline counterfactual is reproducible as an author runtime
result, while the same numbers are not independently validated as exact
structural OBC counterfactual effects under the current reconstruction.

Lesson: the correct final scientific style is bold but bounded. The reader
gets a positive statement, a limitation, and a non-accusatory verdict.

### `bgs_final_report_skeleton.md`

The June 14 skeleton is a useful midpoint. It names the planning-leading
candidate `cand_l64a_l68a_eq8a`, retains all eight finite first-ladder
survivors plus the non-executable `L64-C` source boundary, and offers two
honest endpoints: debug/write around the planning-leading candidate while
carrying the family, or write the report as finite-family non-identifiability.

Lesson: the candidate-family framing existed before the final committee
surface. The later report should be read as a refinement and evidence upgrade,
not as a sudden abandonment of branch discipline.

### `bgs_d143_committee_submission_empirical_gate_plan_2026_06_29.md`

D143 is an evidence-gate plan, not a prose-polish plan. It asks whether the
current reconstruction can support a committee-submission claim or produce an
exact evidence-backed gap table. It names final-code and final-doc gates:
runnable code, pydsge--Dynare agreement, posterior diagnostics, synthetic or
known-truth evidence, independent or source-faithful counterfactual generation,
and an explicit decision on active `lamb_cbl`.

Lesson: the committee report matured only when the plan worked backward from
claim classes and final gates. A future automatic tool must make those gates
first-class objects before it writes the narrative.

## Tranche 04 Lesson Deltas

The tranche modifies the V4 story in five ways:

1. The pydsge--Dynare bridge should be narrated as a narrow reproducibility
   surface with strong local evidence, not as the final code endpoint.
2. OBC exactness should be narrated as a method-bound approximation problem.
   The question is not only whether paths are finite, but what the solver
   could or could not certify about regime sequences.
3. Early OBC artifacts already knew that placeholders and product-zero
   equations were insufficient; late OBC work operationalized that insight.
4. Posterior-looking output from Dynare logs is historically important because
   it explains why the project needed explicit sampler-claim gates.
5. The final-report artifacts are best understood as claim-control machinery:
   hashes, file manifests, student checklists, blocker tables, and verdict
   taxonomies are how the project kept a readable report honest.
