# V6 Phase 04 Vocabulary Translation / Internal-Term Demotion Gate

Output artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/panel_comprehension_package_2026_05_28/vocabulary_translation_internal_term_demotion.md
```

Unit contract:

Translate internal terms into human product language and define where raw IDs may appear.

Required content:

- table mapping every main-path internal term to a human-readable term;
- allowed locations for raw IDs, schemas, event IDs, trace IDs, and object versions;
- forbidden locations for raw IDs: title, abstract, first product explanation, value proposition,
  approval argument, and first user walkthrough;
- example rewrite of one v5 trace-heavy paragraph into panel-readable prose;
- diagnostic scan rules for future proposal/PDF generation.
- panel-facing section denylist scan for title, abstract, first product explanation, user/pain
  section, value proposition, approval argument, and first walkthrough.
- full panel-facing body internal-token density scan.

Required denylist scan table:

| panel-facing section | forbidden raw IDs/internal labels present? | quoted offending text or `none` | verdict |
| --- | --- | --- | --- |
| title | yes/no | required | PASS/BLOCK |
| abstract | yes/no | required | PASS/BLOCK |
| first product explanation | yes/no | required | PASS/BLOCK |
| user/pain section | yes/no | required | PASS/BLOCK |
| value proposition | yes/no | required | PASS/BLOCK |
| approval argument | yes/no | required | PASS/BLOCK |
| first walkthrough | yes/no | required | PASS/BLOCK |

Full-body density rule:

```text
panel-facing body internal-token density <= 1 internal token per 500 words
0 raw trace/object/event IDs outside marked evidence/support sections
0 unexplained governance phase labels outside marked evidence/support sections
```

Density scan row:

| body region | word count | internal token count | density | forbidden raw IDs outside support? | verdict |
| --- | --- | --- | --- | --- | --- |
| full panel-facing body | required | required | required | yes/no | PASS/BLOCK |

Veto diagnostics:

- terms are listed but not translated;
- raw IDs can still dominate the main path;
- `ObjectiveContract`, `DefectResponse`, `StepVerdict`, `ReviewEvent`, `FrontierItem`,
  `TRACE-V5-001`, `PATH-A`, or `EVAL-*` appear without a human term;
- no example rewrite;
- no future scan rule.
- denylist scan table is absent, incomplete, or omits a panel-facing section.
- full-body density scan is absent;
- internal-token density exceeds the allowed threshold;
- raw trace/object/event IDs or unexplained governance labels appear outside marked support
  sections.

Same-artifact repair rule:

Repair the same vocabulary table and demotion rules until a fresh reviewer is protected from
private vocabulary overload.

Pass condition:

The artifact can block a proposal whose opening reads like an internal audit log.

Integration condition:

Future proposal/PDF review must scan against this vocabulary gate.

Non-claims:

Vocabulary translation does not remove the need for technical evidence in supporting sections.
