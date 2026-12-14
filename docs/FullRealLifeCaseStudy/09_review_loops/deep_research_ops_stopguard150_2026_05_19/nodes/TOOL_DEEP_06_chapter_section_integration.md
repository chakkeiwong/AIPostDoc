# TOOL-DEEP-06 Packet: Tool-Design Chapter Section Integration

Date: 2026-05-19
Operation id: `OP-104`
Primary node: `TOOL-DESIGN-DEEP-01`
Selected node: `CH-TOOL-DESIGN-CHAPTER-SECTION-INTEGRATION-01`
Target chapter: Tool-design lessons
Target class: `chapter_package`

## Operation Summary

This operation assembles the tool-design findings into a partial chapter-section candidate. It does
not claim that any MCP capability has been implemented. It explains how the BGS research failures
map to future AI-postdoc tool architecture.

## Section Candidate: Tool-Design Lessons

### Admitted Subclaims

1. **The failures are structured, not random.** They fall into proof/algebra, source/steady,
   OBC/regime, and data/measurement families.
2. **Each family has executable acceptance tests.** The tool requirements now name input artifacts,
   expected outputs, and veto conditions.
3. **Tool implementation order matters.** Source trace and steady-vector emitters unlock `.mod`
   promotion; observation/helper tools unlock data claims; OBC tools unlock QE runtime semantics.
4. **Research artifacts are tool-design specifications.** Node packets supply motivating cases and
   test fixtures for future MCP work.

### Rejected Shortcuts

| Shortcut | Reason rejected |
| --- | --- |
| tool gaps are just generic "need better tools" notes | each gap has owner/schema/test |
| Claude/Codex acceptance implies tool capability exists | review acceptance only certifies documentation/governance |
| no-mod certificates are failures only | they identify missing source/steady/OBC/data tool artifacts |
| data/OBC/Dynare blockers can be solved in one tool | requirements are separate but composable families |

### Blocked Bridges

| Bridge | Current blocker | Next child |
| --- | --- | --- |
| implemented DynareMCP source trace | no code implementation in this run | MCP implementation subplan |
| implemented steady-vector emitter | no source-calibrated vector tool | MCP implementation subplan |
| implemented observation/helper builder | no solved-state integration | state-space tool subplan |
| implemented typed OBC inspector | no runtime/typed regime checker | OBC tool subplan |

## Chapter Readiness Delta

Tool-design readiness improves to:

```text
partial_tool_design_chapter_section_with_architecture_and_acceptance_tests
```

This section can be used in the AI-postdoc report as a concrete proposal seed for future MCP
development.
