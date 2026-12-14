# Story-First BGS Substance Rewrite Review

Date: 2026-06-16

Target artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
```

Target section:

```text
Capability 1: Bad-Paper Reading And Research Reconstruction
```

## Verdict

```text
PASS_WITH_LIMITS_AFTER_SAME_ARTIFACT_REPAIR
```

## Review Question

Does the revised Capability 1 opening explain the real BGS paper and the substantive
reconstruction difficulty in professional, human-readable language, rather than sounding like a
dry process note or artifact archaeology?

## Local Review

Pass with limits.

The rewritten opening now gives a non-insider reviewer a human path into the problem:

- it names Boehl, Goy, and Strobel's *A Structural Investigation of Quantitative Easing*;
- it explains the substantive economic question: QE at the zero lower bound, financial
  constraints, investment, productive capacity, marginal cost, and inflation;
- it explains why the paper is not a clerical reconstruction case: the macro, banking, policy,
  measurement, and solution-method blocks inherit different conventions;
- it explains why source/code/diagnostic evidence cannot be collapsed into one authority;
- it explains why small choices about sign, timing, asset measurement, and inherited coefficients
  can change the economics;
- it explains why diagnostics such as parsing, zero residuals, and targeted sensitivity checks do
  not prove author intent or model correctness;
- it states the honest BGS-style endpoint as a finite family of plausible candidate
  implementations, one current front-runner, retained alternatives, and unresolved source
  ambiguities.

This is materially stronger than the previous archaeology-first version. The reader is no longer
asked to care because line labels and internal records exist. The reader is asked to care because
the product addresses a recognizable professional hazard: an agent can make a clean-looking model
proposal whose scientific status is stronger than the evidence permits.

## Claude Read-Only Review

Claude review was requested with a bounded read-only prompt. The first larger prompt stalled and
was killed. A smaller prompt returned:

```text
PASS_WITH_LIMITS
```

Claude found that the opening explains the real BGS paper and the substantive reconstruction
difficulty in human terms, but identified tone leakage from internal process language. The
must-fix recommendation was to replace early-front-door phrases such as "witness," "authority
classes," "branch-stress probe," and "planning-leading candidate" with plainer research prose.

Same-artifact repair applied:

- "different witnesses have different kinds of authority" became "the sources do not all answer
  the same question";
- "branch-stress probe" became "targeted sensitivity check";
- "one planning-leading candidate" became "one current front-runner for the next round of work";
- "authority has been quietly laundered" became "scientific status has quietly been made to look
  stronger than the evidence allows."

## Remaining Limits

This review does not certify that the whole 50-page proposal is now funding-ready. It certifies
only that the front-door BGS repair is materially improved and passes the current local and Claude
common-sense check with limits.

Remaining useful pressure points:

- a full target-reader read of the complete 50-page PDF is still needed;
- later technical sections still use internal machinery terms, which is acceptable for builder
  substance but should be checked for pacing;
- Capability 2 may need the same story-first and substance-first treatment;
- this review does not prove product capability, implementation readiness, BGS correctness, or
  proposal acceptance.

## Non-Claims

This review makes no claim of BGS correctness, final model recovery, singleton branch truth,
product capability, implementation readiness, executable fixture existence, funding readiness,
proposal acceptance, thesis progress, runtime/model-file authorization, `.mod`/YAML authorization,
or unsupervised autonomy.
