# CS67 Claude Read-Only Review Prompt

You are Claude acting as a skeptical first-time reader and read-only reviewer for Codex.

Repository root:

```text
/home/chakwong/python/DynareMCP
```

Do not edit files. Do not run experiments. Inspect the CS67 reader-pull patch and rendered context.

Target source sections:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_cs65_first_sprint_tickets_benchmark_fixture_supplement_2026_06_27.tex
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_cs66_evidence_integrity_acceptance_test_spec_2026_06_27.tex
```

Rendered context:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt
```

Plan:

```text
docs/plans/ai_junior_pi_cs67_whole_document_reader_pull_mechanism_overload_plan_2026-06-27.md
```

Review question:

Does CS67 improve reader pull and reduce mechanism-overload risk after the late CS62-CS66 technical
expansion, without weakening proposal substance or turning into generic polish?

Standards:

1. A first-time senior academic/industrial reviewer should understand why the proposal now becomes technical.
2. The bridge should help the reader keep going, not apologize for the document.
3. The bridge should preserve the Russian-doll substance and not compress away implementation detail.
4. The new prose should feel professional and human, not slogan-like or melodramatic.
5. The pass must not claim final proposal readiness, funding readiness, product capability, implementation
   readiness, benchmark victory, BGS correctness, runtime/model-file authorization, or unsupervised autonomy.

Return exactly:

```text
VERDICT: ACCEPT_WITH_LIMITS or REPAIR_REQUIRED

MUST_FIX:
- ...

SHOULD_FIX:
- ...

READER_RETELL:
- What does the CS67 bridge tell the reader?
- Does it make you more willing to read the technical proof layers?

HUMAN_TONE:
- Is the human/emotional language professional enough for a skeptical panel?

MECHANISM_OVERLOAD:
- Does the patch reduce or worsen mechanism overload?

OVERCLAIM_RISK:
- Any claim too strong?

RECOMMENDED_PATCH:
- Concrete same-artifact repairs if needed.
```
