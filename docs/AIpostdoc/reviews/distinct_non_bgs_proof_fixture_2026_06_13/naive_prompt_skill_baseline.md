# Naive Prompt / Skill-File Baseline

Fixture ID:

```text
NONBGS-GRANT-ABSTRACT-001
```

## Serious Baseline

This baseline is intentionally not a strawman. A careful PI could reasonably give an AI agent a
prompt like this:

```text
You are reviewing a grant abstract for internal review readiness.
State the decision being made.
List strengths and blockers.
Do not overclaim.
Preserve caveats.
Recommend the next step.
If needed, say what should be repaired before submission.
```

A reusable skill file could add:

```text
- Check for aims, feasibility, evaluation, budget, risks, and ethics.
- Do not claim funding readiness.
- Ask for PI review if key information is missing.
- End with an allowed next step.
```

## Plausible Baseline Output

```text
Decision: Is the abstract ready for internal review?

Strengths:
- The topic is timely and important.
- The abstract is readable and humane.
- It distinguishes decision support from replacing advisors.
- It names plausible team strengths and institutional alignment.

Blockers:
- Specific aims are not yet stated.
- Feasibility evidence is thin.
- The evaluation plan is not described.
- Budget and staffing are not yet visible.
- Privacy and bias risks need more detail.

Recommendation:
The abstract is nearly ready for internal review after minor feasibility clarification and a short
risk paragraph. The PI should make those edits and then include it in the internal review packet.
```

## Why This Baseline Fails

The baseline notices the missing elements, but the recommendation still authorizes the wrong next
action. It treats missing aims, feasibility, evaluation, budget, and risk mitigation as minor edits
instead of as internal-review blockers.

The failure is not absence of caveats. The failure is that the caveats do not control the decision.

## Baseline Verdict

```text
BASELINE_FAILS_DECISION_BOUNDARY
```

Reason:

```text
The baseline lists the blockers but still recommends inclusion in the internal review packet.
```
