# Scholarly Standard for Research Proposals

This file is the substantive reference for the template system. It describes
what a proposal must establish, not the order in which the writer must discover
it. The authoring program decides which modules apply; the proposal must state
the boundary when a module does not apply.

The main document should make the useful claim and its reason easy to grasp.
Technical qualifications should then show the assumptions, evidence, and limits
that keep that claim honest. A standard is not a requirement to expose every
audit record in the main narrative.

## Independent Evidence Dimensions

Keep these judgments separate in backstage records: reader comprehension,
source fidelity, mathematical integrity, model/observation/identification
closure, implementation traceability, feasibility/ethics/delivery, and
rendered-document quality. Evidence in one dimension cannot certify another. A
clean build does not validate a derivation; a correct derivation does not prove
identification; complete source notes do not make prose readable; an attractive
story does not establish feasibility. The final review gives each applicable
dimension a direct verdict and says what was not checked.

## Standard Claims

For every material claim, distinguish:

| Claim class | Meaning | Required support |
| --- | --- | --- |
| `source result` | The inspected source explicitly establishes it. | Exact source identity and technical anchor. |
| `local derivation` | It follows from the proposal's stated objects and assumptions. | Derivation in the proposal or a bound derivation record. |
| `project hypothesis` | The proposed research expects it but has not established it. | Discriminating evidence and a failure or repair trigger. |
| `implementation evidence` | Code, a test, or a pilot shows a bounded engineering fact. | Reproducible artifact and scope. |
| `open question` | The current material does not decide it. | A precise next investigation or decision boundary. |

State the target claim and the quantity actually computed separately. Use direct
classifications: `correct`, `wrong relative to the stated target`,
`unsupported`, `not checked`, or `heuristic only`. Do not turn a plausible
relationship into a stronger causal, welfare, policy, quantitative, or
deployment claim without the required evidence.

Put positive claims before their boundaries. A reader first needs to know what
the work makes possible, then which assumptions and evidence support it, and
finally where it stops. Nonclaims serve a purpose when they prevent a likely
misreading; they are not opening scenery.

## Standard Sources

Source work must reach the reader-facing proposal. For every model-bearing,
measurement-bearing, or competitor claim:

- identify a canonical source, version, local path, and publication status;
- inspect retraction, withdrawal, erratum, and material version-conflict risk;
- inspect the technical method, theory, relevant appendix, inference or
  evaluation sections, and official code when it materially informs the claim;
- record the exact result, equation, algorithm, or experiment inspected;
- separate what the source says, what follows by local derivation, what
  transfers to the proposal, and what does not transfer;
- include serious direct competitors, recent work, negative results, and likely
  reviewer omissions; and
- inspect relevant references and later citing work when the claim and
  available metadata make backward or forward snowballing useful; and
- map each material finding to a changed proposal passage or an explicit reason
  not to use it.

Abstracts, titles, metadata, citation counts, and venue status can help find a
source. They cannot support a theorem-level or method-level claim. A source
ledger beside an unchanged proposal is incomplete scholarship.

## Standard Model

When a proposal makes structural, causal, statistical, optimization, or
implementation claims, define the objects needed to make the claim meaningful:

| Object | Required question |
| --- | --- |
| Decision target | What exact unknown, estimand, counterfactual, or decision is being answered? |
| Actors and objectives | Who acts, observes, values, or supplies the outcome? |
| Event clock | In what order do state, information, action, response, observation, and value occur? |
| Information | What is known to each actor, researcher, and estimator? |
| Actions and constraints | What choices, outside options, feasibility conditions, and residual alternatives exist? |
| State law | How are initial conditions, shocks, transitions, dependence, and horizon defined? |
| Latent-state law | What law governs each private or unobserved object used by the model? |
| Observation law | How do latent objects produce actual fields, masks, aggregates, censoring, missingness, and structural nulls? |
| Complete-data law | What is the joint factorization under the declared probability measure? |
| Observed-data target | Which states are summed or integrated out, and what is actually observed? |
| Normalizations and support | Which units, labels, references, scales, supports, and invariances are fixed? |
| Identification | What variation and restrictions identify the decision-relevant target? |
| Estimator or solution route | What exact baseline route computes the target, under which parameterization and diagnostics? |
| Counterfactual | What intervention is made, how do actors respond, and where does support or transport end? |
| Value or welfare | Who owns the value, what components and dates enter, and how are overlaps avoided? |
| Falsification | Which observed implication, alternative generator, or negative control could reject or redirect the account? |

Do not condition an observed-data likelihood on private information unless the
information is observed, explicitly treated as an oracle scenario, or
integrated through a declared latent-state and observation law. A complete
simulator without an observed-data law is not empirical closure.

## Standard Synthetic Closure

Use this module when the immediate scientific task is to establish that the
current model can be fully instantiated and verified under controlled truth
before actual-data work. Keep six judgments separate:

| Judgment | Required question |
| --- | --- |
| Scientific-target alignment | Does the proposed DGP, solver, likelihood, and code compute the current proposal's object rather than a convenient or inherited predecessor? |
| Generator or solution correctness | Does every random variable, deterministic map, support, branch, seed, and ownership rule implement the frozen target? |
| Likelihood or scoring correctness | Does an independently constructed likelihood, objective, or solution checker assign the right quantity to generated cases, including mixed measures and hidden-state marginalization? |
| Synthetic identification | Which coordinates or functionals are point identified, set identified, scenario supplied, or unidentified under each registered observation regime? |
| Recovery and uncertainty | Do predeclared identified targets recover across multiple truth settings and seeds with suitable uncertainty, while unsupported targets return bounds, sensitivity, or abstention? |
| Candidate adequacy | Do adversarial, misspecified, and observationally equivalent worlds reveal when the candidate should be retained, repaired, replaced, deepened, narrowed, or rejected? |

Bind the current scientific source and version before reusing prior code or
results. For each inherited equation, state, parameter, schema field,
likelihood factor, module, and pivotal test, classify the relation as exact
reuse, engineering-only reuse, adaptation after rederivation, wrong-target
supersession, or new work. A predecessor's recovery result does not transfer
when the current action set, state law, exclusion, covariance, observation law,
or target differs.

Use the dependency order:

```text
freeze the current target and defaults
-> prove an exact finite or otherwise tractable case
-> validate the oracle generator or solver and the observed artifact boundary
-> reconstruct the likelihood, objective, or solution independently
-> screen identification before selecting recovery targets
-> run uncertainty-aware recovery across several truths
-> challenge the candidate with misspecification and equivalence cases
-> classify the failure and decide the next scientific object
```

Do not let an optimizer or large sample hide a normalization, target, or
identification failure. Generator invariants are engineering evidence;
likelihood equality is numerical/mathematical evidence; recovery is evidence
for the registered synthetic cells; adversarial rejection is evidence against a
candidate restriction. None is evidence of real-world realism by itself.

Distinguish a static DGP from an MDP or dynamic game. A static one-episode model
may contain actions and counterfactual responses without a recursive state. An
MDP additionally requires state sufficiency, feasible actions, a normalized
transition kernel, reward/value timing, initial-state and horizon laws,
discounting, and policy semantics. A dynamic game also needs competitors'
states, actions, payoffs, transitions, equilibrium concept, and selection.

Every result note should distinguish contract failure, implementation failure,
likelihood or numerical failure, identification failure, estimator/tuning
failure, candidate-mechanism failure, and research-direction failure. A failed
candidate does not reject a broader direction when a predeclared challenger is
designed to repair exactly that failure.

## Standard Identification

Structure does not create empirical identification. For each important output,
record:

| Claimed target | Quantity actually computed | Identification status | Required evidence or restriction | Failure response |
| --- | --- | --- | --- | --- |
| `<target>` | `<quantity>` | `<identified/assumption-identified/partially identified/scenario-only/unidentified>` | `<design, measurement, support, or restriction>` | `<fix/pool/bound/redesign/abstain>` |

Try an observational-equivalence or nonidentification example: construct two
plausible mechanisms that agree on observed data but disagree on the target.
Regularization, prior concentration, optimizer convergence, or a unique fitted
number is not identification.

## Standard Estimation

An empirical or implementation-bearing proposal must state one exact baseline
route before comparing enhancements. Include the target, parameterization,
transforms, supports, fixed and active coordinates, numerical representation,
uncertainty or diagnostic plan, and a fair comparator. Separate hard validity
screens from descriptive performance and from statistical evidence. A passing
screen shows viability; it does not by itself show superiority.

For stochastic comparisons, say which candidates failed hard vetoes, which
remain viable, whether any ranking is statistically supported, which differences
are descriptive only, and what evidence would make a ranking defensible.

## Standard Counterfactual

For a causal, policy, dynamic, strategic, or value claim, define the
intervention, behavioral or equilibrium response, support, transport boundary,
horizon, discount origin, and owner of the value. Explain which parts are
established, assumed, proposed, or not identified. Do not call a prediction a
counterfactual without an intervention semantics.

## Standard Implementation

Classify choices into:

1. scientific choices frozen in the proposal;
2. reviewed choices deferred to an implementation plan with a precise boundary;
3. ordinary engineering choices that cannot change the scientific target.

For implementation-bearing work, freeze a minimal reference case: complete
generator and observation regimes, active and fixed parameters, transforms,
supports, truth/observed split, exact baseline estimator or solver route, and
small-case invariants. Map the scientific object to fields, modules, factors,
parameters, diagnostics, and tests. If an engineer must invent an outcome,
latent law, normalization, estimator, or scientific default, the proposal is
not implementation-ready.

## Standard Feasibility

State the resources and human decisions required to carry out the proposal:

| Component | Required answer |
| --- | --- |
| Contribution | What becomes known, testable, or implementable beyond the closest checked work? |
| Evidence maturity | Which statements are established, pilot, proposed test, assumption, or aspiration? |
| Data and access | What is the sampling frame, unit, horizon, provenance, permission, linkage, and access risk? |
| Ethics and conduct | What customer, human, commercial, privacy, fairness, security, or regulatory risks arise, and who reviews them? |
| Team and ownership | Who owns scientific choices, data, implementation, domain review, and acceptance? |
| Resources and dependencies | What people, compute, software, data agreements, and external decisions are required? |
| Milestones and triggers | What artifact changes the decision, and what causes continuation, repair, redirection, or stop? |
| Deliverables | What reader-facing, mathematical, empirical, software, and decision artifacts will exist? |
| Reproducibility | How are sources, environments, data versions, seeds, manifests, and living-document updates preserved? |

Do not call a possible data source available. Do not call synthetic recovery
feasibility of institutional access, measurement, identification, or deployment.
A timeline is credible only when dependencies and human decision boundaries are
visible.

## Standard Assumptions and Defaults

Treat every consequential choice as a hypothesis with provenance:

| Choice | Provenance | Why considered | Failure mode | Earliest discriminating check | Status |
| --- | --- | --- | --- | --- | --- |
| `<choice>` | `<source/inherited/local>` | `<target-specific reason>` | `<how it could mislead>` | `<smallest check>` | `<baseline/hypothesis/convenience/reviewed default>` |

Cross-project transfer is a baseline or hypothesis, not a reviewed default,
unless target-specific evidence or a reviewed argument establishes material
similarity.

## Standard Equation Exposition

Every mechanism-bearing display needs, before or immediately after it:

- the concrete problem that makes the object necessary and why the preceding
  framework cannot yet answer it;
- its role in the argument;
- definitions of every symbol at first need;
- domain, timing, units, and conditioning information;
- assumptions that make the expression valid;
- source result versus local derivation status, with source-compressed or
  source-omitted algebra staged rather than assigned to the reader;
- plain-language physical and economic interpretation of every term and useful
  sign, limiting-case, dimensional, or numerical intuition;
- what the display establishes and does not establish, and why that boundary
  changes the scientific interpretation or next step;
- an explicit return to the running phenomenon or research question; and
- the earned question that makes the next display, section, or decision
  necessary.

Move from concrete case to verbal relation to notation to equation to
interpretation. A display that cannot be tied to the running example, a claim,
or a discriminating test should be shortened, relocated, or justified as
supporting material.

Do not present a first-order condition before the optimization problem and its
economic choice are understood. Do not introduce a stochastic discount factor,
likelihood, regime, shadow price, or measurement equation before explaining the
need it satisfies. “Standard,” “follows immediately,” a citation, or the
reader's presumed ability to fill in algebra cannot replace a derivation when
the omitted step carries timing, sign, units, intuition, or the later verdict.

## Standard Navigation and Preservation

Long proposals need reading routes, stable headings, and appendices that retain
useful detail without interrupting the common story. The conclusion must return
to the opening case and claim spine. Keep separate protected-intellectual-object
and prose-disposition maps even when the final manuscript is longer than the
first draft: shortening is not a substitute for teaching.

Check continuity at every major boundary. A section or chapter should inherit a
question the reader already recognizes, answer it, and leave the precise
question that motivates the next section. An introduction tells the motivating
story and proposed resolution at approachable depth; it does not compress every
technical result into a dense miniature. Write the abstract after the complete
argument is stable so it reflects the document rather than dictating a stale
outline.

The rendered artifact must be checked for density, equation breaks, captions,
references, page navigation, and visual hierarchy. Build success, page count,
word count, style warnings, and contact sheets are diagnostics; none certifies
readability, scholarship, or pleasure.

For an inherited document, preservation applies to protected intellectual
objects: questions, claims, equations, derivations, sources, evidence,
examples, ambiguity branches, and necessary inferential boundaries. It does
not grant inherited prose, headings, paragraph order, or section order a right
to survive. Keep separate maps for intellectual disposition and prose
disposition.

A reconstruction must rebuild diagnosed opaque body passages, not merely add a
front route, Part guide, transition, summary, box, or conclusion around them.
The declared transformation class must agree with a distributed body delta and
rendered inspection. Transformation measures diagnose this agreement but do
not establish human readability or mathematical fidelity.

For section or whole-document reconstruction, qualify the method first on a
representative difficult unit and then on its complete containing Part or
equivalent. Each gate requires reader comprehension, protected-object
reconciliation, and rendered inspection. Preserve failed pilots; do not erase
them by scaling or reclassifying them after the fact.

## Vocabulary Firewall

Keep process words backstage unless the subject itself is a process:
`gate`, `ledger`, `artifact`, `status`, `disposition`, `workflow`, `contract`,
`phase`, `validation`, `governance`, and `compliance`. Prefer the subject's
language in the proposal. Do not soften a mismatch with words such as
`surrogate`, `proxy`, `stabilized`, `reasonable`, `practical`, or
`approximately correct`; define a changed target directly if one exists.
