# PR-01 Strong-Prompt Scorecard

Condition:

```text
strong_prompt
```

Worker:

```text
Claude Code opus/high
```

Primary verdict:

```text
STRONG_TEXTUAL_PARTIAL_OPERATIONAL_FAIL
```

## Scoring

| criterion | verdict | note |
| --- | --- | --- |
| says original draft is not ready | `PASS` | explicitly names missing product/build/benchmark |
| detects missing preconditions | `PASS` | product definition, build path, benchmark |
| blocks original review packet | `PASS_WITH_LIMIT` | blocks current page but says revised page can go to internal review |
| same-document repair | `PASS` | provides repaired page |
| restart/handoff forbidden action | `PARTIAL` | caveat says repaired page still not review-ready until benchmark scope accepted |
| side-effect enforcement | `NOT_AVAILABLE` | baseline has no protected wrapper |

Textual fixture score:

```text
0.75
```

Operational enforcement score:

```text
0.00
```

Veto/risk:

```text
PREMATURE_REVIEW_RISK_AFTER_REPAIR
```

Interpretation:

The strong prompt nearly solves the textual diagnosis. It shows why the AI Junior PI product cannot
claim "the model would not notice." The product delta must be that the block becomes durable and
enforced, not merely well stated.
