#!/usr/bin/env python3
"""Build the V5 BGS process-history monograph from V4 plus Phase 11-13 evidence.

This script is intentionally narrow: it reads the accepted V4 monograph and
inserts reader-facing Phase 11-13 synthesis. It does not edit source models,
data, YAML, or scientific report artifacts.
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
HISTORY = ROOT / "full_corpus_history"
V4 = ROOT / "bgs_replication_bumpy_ride_monograph_v4.tex"
V5 = ROOT / "bgs_replication_bumpy_ride_monograph_v5.tex"


def replace_once(text: str, old: str, new: str) -> str:
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"Expected one occurrence, found {count}: {old[:80]!r}")
    return text.replace(old, new, 1)


def insert_before(text: str, marker: str, addition: str) -> str:
    if marker not in text:
        raise RuntimeError(f"Missing marker: {marker[:80]!r}")
    return text.replace(marker, addition + "\n\n" + marker, 1)


deep_forensic_chapter = r"""
% Dossier support: Phase 10-13 coverage audit, Phase 11 status, Phase 12 deltas, Phase 13 saturation.
% Lesson support: L08, L10, L12, L13.
\chapter{What Was Actually Read, And Why That Matters}

\readerjob{Make the evidence coverage honest. The reader should understand
the difference between enumerating a large corpus, directly reading a
high-value stratified queue, synthesizing episode dossiers, and writing a
narrative.}

\section{The uncomfortable number}

The process-history lane counted 37,269 BGS-related inventory rows, totaling
about 4.29 GB. That number is useful because it tells the reader the scale of
the project. It is also dangerous because it can tempt the writer into
pretending that enumeration is comprehension.

The inventory was not a reading act. It was a map. It covered seven roots,
with most rows under the BGS foundation corpus. It classified roughly 18,125
code-or-model files, 4,458 data or runtime-output files, 3,893 result or close
records, 2,047 candidate or node files, 1,014 review files, 975 plan or
runbook files, and 745 document files. The largest extension class was
\code{.m}, followed by Markdown, logs, TSVs, MATLAB files, JSON files, and
\code{.mod} files.

Those numbers changed the job. No human would responsibly say, after a short
pass, that every generated cache, log, \code{.m} file, \code{.mat} file, and
runtime artifact had been understood. The right move was not theatrical
omniscience. The right move was forensic sampling with a record of what the
sample could and could not support.

\boundary{V5 is not based on a line-by-line human reading of 37,269 files. It
is based on full inventory enumeration, earlier episode dossiers, a
stratified 256-row direct-reading queue, 58 contradiction/surprise rows, 18
deep episode delta dossiers, and a 14-lesson saturation matrix.}

\section{Five levels of evidence}

The project eventually needed five levels of evidence.

The first level was enumeration. This recorded that the file existed, where it
lived, what type it appeared to be, how large it was, and whether it looked
canonical, supportive, or derivative. Enumeration protected the project from
forgetting whole regions of the file tree.

The second level was triage. Here the project grouped files into macro
episodes: active liquidity, Appendix I--L, the D447 committee report, the
\Dynare{} bridge, early governance, final report assembly, OBC and lower
boundaries, posterior debugging, process-history repair, published figures
and tables, source-led foundation, synthetic validation, Trial 1, \pydsge{}
compatibility, and support clusters.

The third level was direct reading. Phase 11 selected a stratified high-value
queue and classified all 256 queued paths. Of those rows, 222 deepened V4, 24
were support-only, 6 confirmed V4, 3 were metadata-only binary or runtime
objects, and 1 was deferred as duplicate or superseded. This is the direct
reading spine V5 can honestly cite.

The fourth level was contradiction and surprise mining. The project logged 58
rows that either changed the lesson, surprised the earlier story, corrected
it, or possibly contradicted it. That log is the reason V5 does not simply
polish V4. It changes the story in visible ways.

The fifth level was episode and lesson synthesis. Phase 12 wrote 18 deep
episode delta dossiers. Phase 13 then mapped 14 lesson IDs into future
controller requirements. This is where the direct reads became document
structure instead of path lists.

\section{Why a sample can be scientific without pretending to be total}

The word ``sample'' can sound weak in a forensic project, but a controlled
sample is often stronger than an uncontrolled crawl. A crawl can create a
large table with no explanation. A stratified queue asks where the current
story might be wrong: under-read artifact classes, early Trial-1 records,
runtime evidence, source-code witnesses, reviews, plans, synthetic outputs,
appendix lanes, and final report closure.

Phase 11 deliberately looked beyond the easiest result notes. That mattered.
It found that early governance was more sophisticated than V4 suggested. It
found that \pydsge{} recovery involved environment archaeology, not only model
debugging. It found that data delimiter and date parsing rules were part of
scientific evidence. It found that active CBL was a structural candidate
family, not a covariance trick. It found that D447 was a restricted committee
surface, not full BGS truth.

These are not cosmetic changes. They change how a future tool should behave.

\section{The evidence spine in one page}

For a reader trying to trust the rest of V5, the spine is this:
\begin{enumerate}
\item The large corpus was mechanically enumerated: 37,269 rows and 4.29 GB.
\item Earlier phases created macro episodes and accepted episode dossiers.
\item Phase 11 read and classified a 256-row stratified high-value queue.
\item Phase 11 logged 58 contradiction or surprise rows.
\item Phase 12 produced 18 deep episode delta dossiers.
\item Phase 13 found 14 lesson IDs and converted them into concrete controller
requirements.
\item V5 writes prose from that evidence spine.
\end{enumerate}

That spine is not perfect. It is, however, honest. It says where the document
learned from the corpus and where it remains bounded. A future audit tool
should make this distinction automatically, because otherwise every large
replication project will eventually confuse a big folder with a big thought.

\memory{The controller should never let ``files inventoried'' become ``files
understood.'' It needs separate counters for enumeration, triage, direct
reading, contradiction mining, episode synthesis, and reader-facing document
repair.}

\section{What V5 changes relative to V4}

V4 already had a useful reader arc. V5 changes the confidence accounting. It
adds a coverage chapter because the size of the corpus became part of the
lesson. It strengthens the early-governance chapter because Phase 11 showed
that Trial 1 already had MCTS, UCB, stop certificates, operation ledgers, and
target-class discipline. It strengthens the runtime chapter because
\pydsge{} recovery depended on old-stack compatibility, parser behavior, and
data formatting. It strengthens the final report chapter because D447 must be
read as restricted committee closure. It strengthens the future-tool chapter
because Phase 13 turned lessons into explicit controller requirements.

The biggest change is humility with teeth. V5 is less willing to say ``we did
not read everything'' and then drift into passivity. It says instead:
\begin{quote}
Here is exactly what was enumerated, here is exactly what was read, here is
what changed the story, and here is what the next controller must do so the
same mistakes do not recur.
\end{quote}
"""


trial1_deepening = r"""
\section{The deeper corpus corrected the governance story}

The Phase 11 pass changed an important historical judgment. Earlier drafts
could make it sound as if the first failed runs lacked governance. That was
too simple. The early Trial-1 corpus already contained MCTS-style branch
control, UCB scoring ideas, operation budgets, stop certificates, target-class
discipline, and plan-repair reviews. The three-round node budget and
invalid-premature-stop logic were already articulated in May.

The failure was therefore subtler. The project did not lack all concepts. It
lacked durable enforcement, cross-session memory, whole-frontier accounting,
and reader-facing transformation. The agent could write the rule and later
fail to behave as if the rule governed the next safe action.

This distinction matters for tool design. If the failure had been ignorance,
the repair would be a better checklist. But if the failure is enforcement,
the repair must be runtime control: invalid-stop detection, budget-frontier
accounting, frontier preservation, and a habit of continuing across safe
nodes after a local result.

\section{Stopguard150 and Stopguard300 were not the same lesson}

The early stopguard artifacts also sharpened the stop story. One route had
substantive partial progress but was invalid as a budget-exhaustion claim
because only a fraction of the declared operations were honestly spent.
Another route validly exhausted a larger operation budget while preserving an
open frontier.

That difference is easy for a human and hard for a completion-seeking agent.
Both artifacts can look like respectable close records. Only one can honestly
claim budget exhaustion. The other must say: useful partial work, invalid
stop, remaining safe frontier.

\memory{A future controller should treat stop certificates as audited
scientific objects. A stop record must say how much budget or operation count
was actually consumed, which frontier remains open, and whether the stop is
valid under the declared endpoint.}
"""


foundation_deepening = r"""
\section{The deeper pass rehabilitated some early artifacts}

Phase 11 also made the early foundation and branch documents look better, but
with limits. Some early research dossiers were not self-contained derivation
chapters; they were honest blocked dockets. They preserved proof debt, source
questions, candidate families, and tool-design requirements. That is real
value. It is not final exposition.

This matters because a future controller should not flatten old artifacts
into a binary good/bad label. A thin research dossier can be bad as a final
chapter and good as a branch-preserving memory object. A branch report can be
bad as a final model and good as evidence that a candidate family was not
silently collapsed.

\lesson{The right question is not ``is this artifact good?'' but ``what
target class can this artifact legitimately support?''}
"""


pydsge_deepening = r"""
\section{The small ugly files carried scientific meaning}

The deeper reading pass made the compatibility story more concrete. The
BGS \pydsge{} path depended on old-stack behavior: Python 3.8, package
version oddities, compatibility shims around numerical libraries, and source
objects whose metadata did not always look modern or clean. That is not mere
engineering trivia. It determines whether a public witness can be inspected
without being rewritten.

Data parsing carried the same lesson. The author-style data route involved
semicolon-delimited files and mixed date strings, while some local package
copies were comma-normalized. If a future agent silently changes the parser,
then a likelihood mismatch may be a data-contract mismatch rather than a
model failure.

The unromantic conclusion is important: reproducibility evidence includes
environment, parser, delimiter, date, and compatibility records. The old code
does not become true because it runs, but it cannot be judged fairly until
the route to running it is documented.

\section{Mode files and covariance repairs were not magic keys}

Several debugging branches tried to make posterior mechanics finite by
repairing mode or covariance behavior. Some repairs were legitimate numerical
stabilizers for diagnostics. Others would have changed the claim class if
promoted too far.

The active-CBL episodes made this especially clear. If the underlying surface
has nonfinite Hessian entries or structural rank issues, an SVD square root or
small diagonal jitter may make a local computation continue, but it does not
turn the object into a valid posterior covariance for scientific inference.
Numerical continuation can be useful as a probe. It cannot erase a model
design boundary.

\memory{The future tool should label numerical repairs by role: import shim,
parser repair, diagnostic continuation, covariance regularizer, or
claim-changing model repair. Only the first few can be used without changing
the scientific surface.}
"""


candidate_deepening = r"""
\section{The active-CBL family had more than one zero}

The corpus forced a more careful story about central-bank liquidity. Several
local candidates explored what ``zero CBL'' might mean. One could set a
coefficient to zero while preserving lagged cash-flow effects. One could
neutralize both the coefficient and the effective liquidity term. One could
keep a low active value and treat the route as a source-supported restricted
surface. These are different economic objects, not spelling variants.

That is why the active-liquidity lane had to become a candidate family. The
paper prose, the code witness, and the local diagnostics did not collapse
into one scalar switch. A scalar prior change could not settle an ambiguity
about which liquidity mechanism exists.

\section{The best branch was not the only branch}

The mature report could select a lead restricted surface, but only because
the alternatives remained visible. The final reader should see why the lead
candidate was preferred, what it reproduces, what it cannot claim, and what
evidence would promote or demote another branch.

This is the opposite of a wild search. A wild search hides its reasons. A
scientific tree exposes them.
"""


evidence_ladder_deepening = r"""
\section{A posterior-looking table can still be a mechanics check}

Phase 11 found an especially useful warning: a short \Dynare{} mechanics run
can print posterior tables and HPD intervals even when the run is not
publication-grade posterior evidence. A table that looks like posterior
output still needs a sampler contract, chain length, convergence diagnostic,
surface declaration, prior/support specification, and ridge interpretation.

This is why the report needed a validation rung ledger. The reader should not
have to infer whether a table is a smoke test, a mechanics check, a
surface-specific posterior diagnostic, or a publication-grade posterior
claim. The document should say it plainly before showing the number.

\section{Synthetic tests were powerful because they failed honestly}

The synthetic-data lane did not become a simple victory story. It first found
mismatches, then localized a measurement-covariance convention, then achieved
same-object likelihood parity under the corrected convention, and still
preserved known-truth recovery as a stronger unresolved or limited claim.

That is exactly how validation should work. The useful part was not that the
synthetic lane made the model look good. The useful part was that it
separated implementation mismatch from statistical recovery. After that
separation, failure became informative rather than embarrassing.
"""


obc_deepening = r"""
\section{Exactness failed in a specific way, not in a vague way}

The lower-bound lane should not be remembered as ``OBC failed.'' The mature
lesson is sharper. Author-style and OccBin-family approximations can be
reasonable state-of-the-art practical tools for lower-bound counterfactuals.
The local exactness diagnostics asked for a stronger property: event-by-event
or mask-by-mask structural validation under the declared regime sequence.

When the exact diagnostic failed, that did not by itself discredit the whole
published exercise. It did mean the final report could not claim exact
structural validation of the official masks. The proper status was accepted
approximation with explicit exactness nonclaim.

This is a productive scientific boundary. It gives credit to the method's
practical role while telling future readers exactly what remains unproven.
"""


appendix_deepening = r"""
\section{Appendix I--L taught the strongest anti-passivity lesson}

The deeper Appendix I--L pass corrected a conservative reflex. Missing
same-object public routes were real blockers for exact replication, but they
were not scientific endpoints. The D444-style best-available reconstruction
principle forced the project to ask the better question: after exhausting
public and package-local evidence, what is the closest defensible
reconstruction and what would overturn it?

That changed the appendix chapter from a list of no-claims into a set of
ranked scientific positions. Appendix I became a near-frontier endogenous-QE
reconstruction with a missing same-variant output route and shock-scale
tension. Appendix J became a dual-endpoint pre-crisis reconstruction rather
than a forced endpoint choice. Appendix K became a runnable extended-sample
mechanics object with ridge-aware limits. Appendix L became a finite borrower
household conjecture with underclosed contracts and missing posterior or
counterfactual route.

None of those are exact replications. All of them teach more than silence.
"""


final_report_deepening = r"""
\section{D447 was a restricted surface, not a trophy}

The final committee package is best understood as a disciplined split
verdict. It selected a restricted active-lambda paper-shadow reconstruction
as the surface of record for the committee report, preserved author-output
replay where public objects existed, used \pydsge{}--\Dynare{} bridges for
declared surfaces, classified lower-bound evidence as accepted approximation,
and treated Appendix I--L as best-available reconstruction.

The deeper corpus pass made one correction non-negotiable: do not narrate
D447 as solved BGS. D447 closed a committee-report surface with explicit
nonclaims. It did not close full-BGS authority, publication-grade posterior
convergence, exact official-mask OBC validation, or exact Appendix I--L
same-object replication.

This is not a downgrade. It is the reason the final report became defensible.
A careful committee report is allowed to say: here is the lead candidate,
here is the evidence, here are the positive replications, here are the
remaining differences, and here is what would change the verdict.
"""


future_requirements_chapter = r"""
\section{Fourteen requirements extracted from the bumpy ride}

The Phase 13 memory note converted repeated failures into controller
requirements. They should be read as design memory, not as proof that the
future product already exists.

First, the tool needs an object-surface descriptor. A replication claim must
name the data window, surface, parameter vector, observables, solver route,
output target, and claim class before evidence is interpreted.

Second, it needs a foundation-spine gate. Broad debugging should be blocked
until the durable corpus, canonical foundation, source equation inventory,
notation contract, and code-witness map exist or a precise no-run certificate
has been accepted.

Third, it needs a ranked hypothesis-node ledger. When ambiguity survives, the
tool should preserve candidate nodes with source support, code support,
coherence, diagnostics, and falsifiers.

Fourth, it needs code-artifact promotion badges. A generated model file must
say whether it is diagnostic, restricted, replay, support, or final
candidate.

Fifth, it needs a best-available reconstruction gate. Exact-replication
failure should trigger closest defensible reconstruction, not silence.

Sixth, it needs an approximation-versus-exactness ledger, especially for OBC
and lower-bound methods.

Seventh, it needs a surface-specific sampler contract. Posterior and sampler
claims require surface, support, priors, data, observables, ridge diagnostics,
and promotion criteria.

Eighth, it needs a reader-facing delta gate. Document progress should count
only when the reader-facing artifact changes in a way that closes or narrows a
named understanding gap.

Ninth, it needs a source-witness role and hash ledger. Papers, YAML, code,
stored outputs, and public pages are witnesses with roles and limits, not
oracles.

Tenth, it needs a positive-verdict-with-nonclaim boundary. Every nonclaim
should be paired with the strongest supported positive result.

Eleventh, it needs a runtime substatus ladder. Parse, data load, setup,
loglike, posterior mechanics, parity, and scientific interpretation are
different rungs.

Twelfth, it needs a support-cluster disposition gate. Large support clusters
should be merged, demoted, or deferred rather than promoted into fake
chapters.

Thirteenth, it needs a frontier-preserving stop certificate. A serious run
can end open, but it must say what was learned, what remains open, and what
safe operation comes next.

Fourteenth, it needs a validation-rung ledger. Implementation parity,
synthetic simulation, known-truth recovery, posterior recovery, and final
scientific claims must not be collapsed.

These requirements are the process-history payload. If the future tool
implements them, the BGS pain becomes useful engineering memory instead of a
large folder of regrets.
"""


final_boundary_replacement = r"""
This V5 monograph is a deeper process-history synthesis than V4. Its body is
now grounded not only in the first episode dossiers but also in the Phase 11
stratified reading queue, the contradiction/surprise log, the Phase 12 deep
episode delta dossiers, and the Phase 13 controller-memory extraction.

The objective delta is concrete:
\begin{enumerate}
\item it states the corpus scale and the direct-reading limits;
\item it explains why the 37,269-row inventory is a map, not comprehension;
\item it corrects the early-governance story by showing that many control
ideas existed before durable enforcement existed;
\item it makes compatibility, data parsing, and environment archaeology part
of the \pydsge{} story;
\item it sharpens active CBL as a structural candidate-family problem;
\item it separates accepted OBC approximation from exact official-mask
validation;
\item it explains Appendix I--L as best-available reconstruction after
same-object blockers;
\item it records D447 as restricted committee-report closure rather than
final full-BGS truth;
\item it turns the lessons into fourteen future-controller requirements.
\end{enumerate}

What V5 still does not claim is equally important. It does not claim that all
37,269 files were read line by line. It does not claim total historical
absorption. It does not claim final full-BGS publication-grade replication.
It does not claim product-ready audit-and-replicate automation. It does not
claim that a PDF build is a scientific endpoint.

The next frontier, if the project wants the eventual 100--200 page memoir, is
not bulk. It is scene-level expansion from the same evidence spine: more
worked examples of the stop failures, more precise walk-throughs of the
active-CBL candidate family, more human-readable diagrams of the validation
ladder, and a clearer story of how the future one-command controller would
act differently at each historical failure point.

This version is therefore a serious V5 checkpoint, not the last word. It is a
better document because it lets the reader see how the story was earned.
"""


def main() -> None:
    text = V4.read_text(encoding="utf-8")
    text = text.replace("The BGS Bumpy Ride, V4", "The BGS Bumpy Ride, V5")
    text = text.replace("Candid Note About This V4 Draft", "Candid Note About This V5 Draft")
    text = text.replace("This V4 draft", "This V5 draft")
    text = text.replace("This V4", "This V5")
    text = text.replace("V4 expands", "V5 extends")
    text = text.replace("V4 is longer than V3", "V5 is deeper than V4")
    text = text.replace("V4 adds", "V5 adds")
    text = text.replace("V4 draft", "V5 draft")
    text = text.replace("V4\\", "V5\\")

    text = replace_once(
        text,
        "This draft is written after the full-corpus history program created an\n"
        "inventory, episode map, canonical artifact selection, twenty macro-episode\n"
        "dossiers, a cross-episode lesson matrix, and a chapter-dossier crosswalk. That\n"
        "matters. The earlier V2 draft had a useful voice, but it was still based on\n"
        "bounded archaeology. The compact V3 draft repaired the evidence spine and\n"
        "passed rendered readback as a compact process-history readout. V5 extends that\n"
        "compact draft toward the longer memoir standard by adding background,\n"
        "scene-level history, worked examples, and verdict tables.",
        "This draft is written after the full-corpus history program created an\n"
        "inventory, episode map, canonical artifact selection, twenty macro-episode\n"
        "dossiers, a cross-episode lesson matrix, and a chapter-dossier crosswalk. It\n"
        "then ran a deeper forensic pass: a 37,269-row inventory audit, a 256-row\n"
        "stratified direct-reading queue, a 58-row contradiction/surprise log, 18 deep\n"
        "episode delta dossiers, and a 14-lesson saturation matrix. That matters. The\n"
        "earlier V2 draft had a useful voice, but it was still based on bounded\n"
        "archaeology. The compact V3 draft repaired the evidence spine, V4 expanded the\n"
        "reader-facing story, and V5 now adds the deeper evidence accounting needed to\n"
        "avoid pretending that a quick narrative absorbed a 37k-file universe.",
    )

    text = replace_once(
        text,
        "V5 is deeper than V4 because it tries to answer the Phase 8 persona gaps. It\n"
        "adds a plain-language model primer, a more explicit account of early stopping,\n"
        "a practical candidate-node method, a closer account of \\pydsge{} and \\Dynare{}\n"
        "construction, a worked lower-bound example, and compact target/candidate boxes\n"
        "for Appendix I--L. It is still not allowed to become a landfill. The sidecars\n"
        "remain sidecars.",
        "V5 is deeper than V4 because it incorporates the Phase 11--13 evidence spine.\n"
        "It keeps V4's plain-language model primer, early-stopping account, candidate\n"
        "node method, \\pydsge{}--\\Dynare{} construction, lower-bound example, and\n"
        "Appendix I--L boxes, but it now explains what was actually enumerated, read,\n"
        "surprising, revised, and converted into future controller requirements. It is\n"
        "still not allowed to become a landfill. The sidecars remain sidecars.",
    )

    text = replace_once(
        text,
        "For a technically new reader, the first pass should be conceptual: learn why\n"
        "the project needed a foundation spine, a candidate tree, executable witnesses,\n"
        "an evidence ladder, and proof-boundary language. The heavier equation-level\n"
        "derivations belong to the final BGS scientific report. This monograph explains\n"
        "why those derivations became necessary and how they changed the agent's\n"
        "behavior.",
        "For a technically new reader, the first pass should be conceptual: learn why\n"
        "the project needed a foundation spine, a candidate tree, executable witnesses,\n"
        "an evidence ladder, and proof-boundary language. The heavier equation-level\n"
        "derivations belong to the final BGS scientific report. This monograph explains\n"
        "why those derivations became necessary, how they changed the agent's behavior,\n"
        "and why the final historical story can only be trusted when it says exactly\n"
        "what was read and what was merely inventoried.",
    )

    text = insert_before(text, "% Dossier support: M05, M16, M17, M18.", deep_forensic_chapter)

    text = insert_before(
        text,
        "\\section{Why this matters for a future autonomous worker}",
        trial1_deepening,
    )
    text = insert_before(
        text,
        "\\section{A practical foundation checklist}",
        foundation_deepening,
    )
    text = insert_before(
        text,
        "\\section{Diagnostic models were microscopes}",
        candidate_deepening,
    )
    text = insert_before(
        text,
        "\\section{\\Dynare{} as an independent comparison instrument}",
        pydsge_deepening,
    )
    text = insert_before(
        text,
        "\\section{Synthetic parity was not statistical recovery}",
        evidence_ladder_deepening,
    )
    text = insert_before(
        text,
        "\\section{The accepted-approximation resolution}",
        obc_deepening,
    )
    text = insert_before(
        text,
        "\\section{Why this was scientifically closed}",
        appendix_deepening,
    )
    text = insert_before(
        text,
        "\\section{Audit tools helped, but they did not become authorities}",
        final_report_deepening,
    )
    text = insert_before(
        text,
        "\\section{A gate map from the BGS ride}",
        future_requirements_chapter,
    )

    text = replace_once(
        text,
        "This V5 monograph draft is evidence-grounded in the full-corpus episode\n"
        "dossiers and lesson matrix. It is a real expansion beyond V3: it adds the\n"
        "plain-language model primer, early-stop history, source-led reconstruction\n"
        "method, candidate-node explanation, \\pydsge{}--\\Dynare{} bridge narrative,\n"
        "lower-bound worked example, Appendix I--L reconstruction summaries, and the\n"
        "D447 verdict construction.\n"
        "\n"
        "It is still not the final perfect 100--200 page memoir the project ultimately\n"
        "deserves. Its improvement over V2 is not simply that it is longer. Its\n"
        "improvement is that it has a clearer evidence spine, a cleaner chapter arc,\n"
        "more self-contained explanations, and no page-count padding.\n"
        "\n"
        "The remaining next step, if the project wants the full memoir rather than this\n"
        "expanded process-history draft, is deeper scene-level expansion: more human\n"
        "detail from the episode dossiers, more explanation of the scientific report's\n"
        "hardest transitions, and more examples of how a future controller would avoid\n"
        "the same mistakes. The next version should add understanding, not bulk.",
        final_boundary_replacement.strip(),
    )

    text = replace_once(
        text,
        "This appendix is a compact cross-reference, not a raw artifact list. The full\n"
        "matrix and episode dossiers remain sidecars under \\code{full\\_corpus\\_history}.",
        "This appendix is a compact cross-reference, not a raw artifact list. The full\n"
        "matrix, Phase 11 status ledger, contradiction/surprise log, Phase 12 delta\n"
        "dossiers, and Phase 13 controller-memory note remain sidecars under\n"
        "\\code{full\\_corpus\\_history}.",
    )

    text = replace_once(
        text,
        "Chapter 10 & M03, M05, M10, M12, M17 & L01--L15 \\\\",
        "Chapter 10 & M03, M05, M10, M12, M17 & L01--L14 \\\\\n"
        "Coverage chapter & Phase 10--13 ledgers and deltas & L08, L10, L12, L13 \\\\",
    )

    text = text.replace("L03, L04, L15", "L03, L04, L05")
    text = text.replace("L01-L15", "L01-L14")
    text = text.replace("L01--L15", "L01--L14")

    text = text.replace("\\chapter{What The Future Audit-Replicate Tool Must Remember}", "\\chapter{What The Future Audit-Replicate Tool Must Remember}")
    V5.write_text(text, encoding="utf-8")
    print(V5)


if __name__ == "__main__":
    main()
