# PP-EXP-01 Source Evidence

Retrieved: 2026-07-13

## Public Sources

- JOSS review 8384: https://github.com/openjournals/joss-reviews/issues/8384
- Litrepl repository: https://github.com/sergei-mironov/litrepl
- Linked review issues:
  https://github.com/sergei-mironov/litrepl/issues/10,
  https://github.com/sergei-mironov/litrepl/issues/11,
  https://github.com/sergei-mironov/litrepl/issues/16,
  https://github.com/sergei-mironov/litrepl/issues/17,
  https://github.com/sergei-mironov/litrepl/issues/18, and
  https://github.com/sergei-mironov/litrepl/issues/19

## Technical Anchors

### PP-S1: Reader And Need

Source support: PP-C10 | https://github.com/sergei-mironov/litrepl/issues/10 | "What is in the documentation right now is quite technical; I'd like to see more dialogue around the kinds of people you think might use this tool, and what problem it would solve for them."
Source support: PP-C19 | https://github.com/sergei-mironov/litrepl/issues/19 | "what problem are we solving, and who are we solving it for?"
Source support: PP-C19 | https://github.com/sergei-mironov/litrepl/issues/19 | "and its relation to other work?"

Issue 10 says the documentation is technically detailed but does not clearly
explain who should use the tool or what problem it solves. Issue 19 similarly
asks the paper's Statement of Need to identify the problem, target audience,
and relationship to other work.

### PP-S2: Opaque Summary

Source support: PP-C16 | https://github.com/sergei-mironov/litrepl/issues/16 | "This is confusing to readers who do not have the context of who you are or what you've been working on."
Source support: PP-C16 | https://github.com/sergei-mironov/litrepl/issues/16 | "I don't quite know whether that's what you're talking about here, or how this tool solves that problem."
Source support: PP-C16 | https://github.com/sergei-mironov/litrepl/issues/16 | "why do people want to execute code in text files, and insert the results?"

Issue 16 says the paper refers to an unexplained past shift from
“reproducibility” to “transparency.” The reviewer asks for a clearer account of
why people execute code in text documents and insert results.

### PP-S3: Incomplete Field Comparison

Source support: PP-C17 | https://github.com/sergei-mironov/litrepl/issues/17 | "Whilst you provide a comprehensive table of tools that are related to your project, I think ti would be helpful to add more detail about how these tools differ, and what their focus is."
Source support: PP-C17 | https://github.com/sergei-mironov/litrepl/issues/17 | "It's possibly worth noting that there are many different kinds of personas that use these tools, and they might have different focuses (e.g. someone who cares about reproducible narratives vs interactive dashboards powered by Markdown notebooks, etc)."
Source support: PP-C17 | https://github.com/sergei-mironov/litrepl/issues/17 | "Quarto is also a publishing tool"
Source support: PP-C17 | https://github.com/sergei-mironov/litrepl/issues/17 | "Jupyter Lab or Notebook are frontends that interact with kernels but do not natively write back to text-based formats like Markdown."
Source support: PP-C17 | https://github.com/sergei-mironov/litrepl/issues/17 | "reproducible narratives vs interactive dashboards powered by Markdown notebooks"

Issue 17 says the related-tool table needs explanation of how tools and user
personas differ, including publishing tools, notebook front ends, interactive
dashboards, and reproducible narratives.

### PP-S4: Documentation Versus Behavior

Source support: PP-C11 | https://github.com/sergei-mironov/litrepl/issues/11 | "The `CLASS` argument to the `repl` command is documented as defaulting to Python, but omitting it raises an error."
Source support: PP-C11 | https://github.com/sergei-mironov/litrepl/issues/11 | "I also found it surprising that the `eval-sections` command starts an interpreter that is left hanging in the background. I think it would be helpful to document this."

Issue 11 reports that a documented default for the `CLASS` argument actually
raises an error when omitted and that `eval-sections` leaves an interpreter
running in the background without documenting that behavior.

### PP-S5: Review And Release State

Source support: PP-CJOSS | https://github.com/openjournals/joss-reviews/issues/8384#issuecomment-3171946135 | "@sergei-mironov please follow up with the reviewers on the issues they've opened."

JOSS reviewers opened concrete paper/repository issues and the editor asked the
author to follow up on them. Closing an issue is evidence of a change, not by
itself a publication or acceptance decision.

## Interpretation Boundary

The sources support direct repair of reader-facing paper/documentation text
while keeping publication/release distinct. They do not establish that the
software works as claimed or that the paper should be accepted.
