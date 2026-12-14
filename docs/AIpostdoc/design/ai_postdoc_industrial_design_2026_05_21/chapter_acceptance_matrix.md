# Chapter Acceptance Matrix

Date: 2026-05-21
Target class: `serious_academic_professional_design_document`

Acceptance under this matrix is target-specific. It does not certify BGS
scientific correctness, implementation readiness, production readiness, thesis
progress, or any stronger target.

## Required Elements

Abbreviations:

- OT: objective tie
- CE: case evidence
- FA: failure anatomy
- DM: design mechanism
- WS: worked scenario
- TA: tradeoff analysis
- EH: enforcement hook
- CB: claim boundary
- RS: reader-facing synthesis

## Pre-Write Acceptance Plan

| Chapter | Target class | Required elements planned | Primary case evidence | Gate or fixture | Non-transfer note |
| --- | --- | --- | --- | --- | --- |
| 1. Product Objective And Failure Baseline | serious academic/professional design | OT, CE, FA, DM, WS, TA, EH, CB, RS | old thin PDF; BGS final pilot report | Decision Kernel admission; document-substance audit | Does not certify thesis progress. |
| 2. Case Evidence And Claim Boundaries | serious academic/professional design | OT, CE, FA, DM, WS, TA, EH, CB, RS | BGS case overview; final pilot report | case-to-design translation blocks | Does not certify BGS scientific correctness. |
| 3. Goal-First Controller | serious academic/professional design | OT, CE, FA, DM, WS, TA, EH, CB, RS | AI-PostDoc control-law failure autopsy; Decision Kernel | Decision Kernel validator | Does not certify all future agent decisions. |
| 4. Review-Target Router | serious academic/professional design | OT, CE, FA, DM, WS, TA, EH, CB, RS | blocked dossier acceptance; review-target transfer fixture | review-target router; replay fixture | Slice acceptance does not certify full document. |
| 5. Evidence And Claim Registry | serious academic/professional design | OT, CE, FA, DM, WS, TA, EH, CB, RS | witness-authority confusion; YAML/code/PDF differences | claim registry gate | Does not prove claims true. |
| 6. Hypothesis-World Frontier | serious academic/professional design | OT, CE, FA, DM, WS, TA, EH, CB, RS | uncertainty handled as stop or human question | frontier node ledger | Does not bypass human permission for unsafe actions. |
| 7. Diagnostic Implementation Portfolio | serious academic/professional design | OT, CE, FA, DM, WS, TA, EH, CB, RS | diagnostic `.mod` candidates not corrected models | promotion blocker | Does not certify implementation readiness. |
| 8. Artifact-To-Chapter Integrator | serious academic/professional design | OT, CE, FA, DM, WS, TA, EH, CB, RS | local artifacts failed to become prose | artifact destination map | Does not certify chapter quality without review. |
| 9. Evaluation Gates And Replay Fixtures | serious academic/professional design | OT, CE, FA, DM, WS, TA, EH, CB, RS | thin-PDF/checklist convergence; fixture set | validator tests; Claude review protocol | Test pass does not certify production readiness. |
| 10. Rollout, Risks, And Non-Claims | serious academic/professional design | OT, CE, FA, DM, WS, TA, EH, CB, RS | traceability improved while objective failed | phased rollout gate | Does not implement the system. |

## Slice Gate

The first slice target is Chapter 4, Review-Target Router. It is central because
the BGS Trial-1 and thin-PDF failures both involved false promotion:

- blocked-dossier acceptance became too close to final success;
- PDF build and review records became too close to design substance;
- narrow review target acceptance risked being transferred to a stronger
  artifact target.

Full TeX writing is blocked until the slice receives `ACCEPT` under
`design_document_substance_review`.

## Post-Build Audit Rule

After the PDF is built, every major chapter must receive a row in
`document_substance_audit.md`. A chapter is blocked if any required element is
missing or if acceptance relies on page count, headings, matrix coverage, build
success, or review under a weaker target.
