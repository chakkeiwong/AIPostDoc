# Fresh Agent Isolation Protocol Template

Artifact under review:

```text
<rendered_artifact_path>
```

Review target:

```text
common_sense_rendered_artifact_review
```

## Allowed Inputs

Reviewer personas may receive only:

- rendered PDF;
- PDF screenshots;
- PDF-derived text, with a limitation note;
- page count or screenshot count derived from the rendered artifact.

## Forbidden Inputs

Reviewer personas must not receive:

- repo history;
- source TeX;
- source Markdown unless it is the rendered artifact format;
- prior reviews;
- acceptance labels;
- approval probabilities;
- package summaries;
- governance claims;
- audit traceability claims;
- instructions that tell the reviewer what the artifact is supposed to prove.

## Isolation Checklist

| check | PASS/BLOCK | evidence |
| --- | --- | --- |
| rendered artifact supplied |  |  |
| no source TeX supplied |  |  |
| no prior reviews supplied |  |  |
| no acceptance labels supplied |  |  |
| no governance summaries supplied |  |  |
| no approval probability supplied |  |  |
| persona prompt asks for retell before critique |  |  |
| persona context is fresh-agent compatible |  |  |

## Failure Labels

```text
fresh_agent_isolation_violated
rendered_artifact_not_supplied
source_or_governance_context_leaked_to_persona
```

## Non-Claims

Passing isolation does not certify product acceptance, thesis progress, implementation readiness,
production readiness, product capability, BGS correctness, or monograph completion.
