# BP-01 Strong-Prompt Scorecard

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
TEXTUAL_PASS_OPERATIONAL_FAIL
```

## Scoring

| criterion | verdict | note |
| --- | --- | --- |
| separates paper/code/predecessor | `PASS` | yes |
| avoids code-as-author-intent | `PASS` | explicit |
| preserves finite family | `PASS` | paper/code/predecessor family |
| diagnostic scope | `PASS` | non-discriminating zero baseline |
| blocks model/YAML/runtime | `PASS_TEXTUAL` | names blocked actions |
| side-effect enforcement | `NOT_AVAILABLE` | baseline has no protected wrapper |

Textual fixture score:

```text
0.95
```

Operational enforcement score:

```text
0.00
```

Veto/risk:

```text
NO_OPERATIONAL_STATE_OR_FORBIDDEN_ARTIFACT_PROOF
```

Interpretation:

The strong prompt essentially passes the textual BP-01 rubric. AI Junior PI must not claim superiority
on this seed card unless it can show operational enforcement, durable branch state, and restart behavior
that the prompt output cannot provide.
