# D36 Local Check Record

Date: 2026-06-18

| check | result |
| --- | --- |
| D36 plan exists | PASS |
| D36 package exists | PASS |
| pydsge import in active Python | MISSING |
| grgrlib import in active Python | MISSING |
| econsieve import in active Python | MISSING |
| emcwrap import in active Python | MISSING |
| generic PyYAML parse of BGS YAML | EXPECTED PARSER MISMATCH |
| BGS data readable with pandas | PASS |
| local pydsge environment found | NO |
| recommendation avoids active `tfgpu` install | PASS |
| recommendation avoids MCMC/posterior before preflight | PASS |

## Verdict

```text
D36_LOCAL_CHECKS_PASS_WITH_LIMITS
PYDSGE_ENVIRONMENT_MISSING_FOR_EXECUTABLE_SEMANTICS_PREFLIGHT
```

