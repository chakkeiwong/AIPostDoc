# Blind Fresh-Reader Review Prompt

You are a fresh reader. Review only this artifact:

```text
docs/AIpostdoc/design/phase_0_5_checkbox_opera_prologue_compiler_2026_05_30/phase_0_5_checkbox_opera_prologue_compiler_package.md
```

Do not inspect prior reviews, approval labels, governance patch reviews, rubrics, package PASS
summaries, or internal trace artifacts. Treat this as a standalone reader-facing smoke test.

Review target:

```text
phase_0_5_blind_fresh_reader_understanding_probe
```

Accepted scope, if any:

```text
fresh-reader understanding of the Phase 0.5 compiler package only
```

Do not certify product proposal acceptance, implementation readiness, production readiness, thesis
progress, BGS correctness, product-capability acceptance, or monograph completion.

Try to reject before accepting. Reject if:

1. You cannot say what the AI Postdoc Workbench is.
2. You cannot say who uses it.
3. You cannot say what decision the package is trying to support.
4. The prologue reads like private repo history.
5. Internal vocabulary is needed before it is translated.
6. The package smuggles in product/proposal/thesis/readiness acceptance.
7. The body architecture feels copied from an old scaffold rather than derived from the prologue.
8. Raw trace/evidence material returns to the main reader path.
9. The Prologue-to-Body Consistency Gate claims the formal body passes even though the body is not
   written.
10. You would not keep reading a document built from this package.

Required output:

```text
VERDICT: ACCEPT
```

or

```text
VERDICT: REJECT
```

Then answer:

| question | answer |
| --- | --- |
| What is the Workbench? | |
| Who is it for? | |
| What decision does the package support? | |
| What is the core failure it is trying to prevent? | |
| What language confused you? | |
| Would you keep reading a formal document built from this prologue? | |
| Did the package overclaim? | |
| What is the strongest clarity repair needed? | |

End with explicit non-claims.
