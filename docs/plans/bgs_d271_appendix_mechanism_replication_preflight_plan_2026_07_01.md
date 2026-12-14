# BGS D271 Appendix Mechanism Replication Preflight Plan

Date: 2026-07-01

## Objective

Continue the D270 final-scientific-replication goal by attacking the next
published-object blocker: Appendix E--H and Appendix M mechanism objects. The
phase objective is not to claim full appendix replication. It is to determine,
with source/code evidence, which benchmark-mechanism appendix objects can be
generated from the captured author package and which are source-blocked.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | Official RES appendix text and captured author witnesses are the baseline; D270 posterior-table success does not imply mechanism figures are reproduced. |
| proxy metric | A generated graph is not enough. Each object needs source item, shock/object mapping, code path, input requirements, artifact or blocker, and nonclaim. |
| stale context | D270 closed Table D.1 and produced Appendix N trace dossiers; D271 must not redo sampler-table work. |
| hidden assumption | Author `irfs1.py` and `irfs2.py` may support only main Figures 4--5, not all Appendix E/H figures. Treat reuse as a hypothesis. |
| environment mismatch | Any pydsge run must use the historical Python 3.8 environment and package-local caches/shims if needed. |
| meaningless artifact risk | Do not write prose-only progress. Produce a machine-readable object map and, if feasible, bounded generated figures with explicit nonclaims. |

Audit verdict: proceed with a source/code preflight before any runtime figure
generation.

## Evidence Contract

Scientific question:

Which Appendix E--H/M benchmark-mechanism objects can be replicated or
meaningfully bounded from the captured official RES appendix text, author code
witnesses, and D270 sampler outputs?

Baseline/comparator:

- official RES appendix text extracted in D266/D264;
- captured author witnesses: `irfs1.py`, `irfs2.py`, `shock_decomposition.py`,
  `counterfactuals.py`, `estimation_summary.py`;
- D270 exact sampler package and generated Figure 4--5 diagnostics.

Primary criterion:

Produce a source/code appendix-mechanism object map with one row per object
E.1--E.3, F.4--F.5, G.6, H.7--H.8, and M. Each row must classify:
`author_style_executable`, `candidate_executable_with_unverified_mapping`, or
`source_blocked`, with evidence.

Veto diagnostics:

- object mapped to the wrong shock or policy experiment;
- author code path missing a required input object;
- generated figure presented as exact published reproduction without rendered
  comparison;
- OBC-related object treated as structural evidence despite open OBC boundary.

Explanatory diagnostics:

- shock name and scaling formula;
- available author script/function;
- required stored object and whether present;
- bounded generated artifact path when attempted.

Nonclaims:

- this phase does not close exact OBC validation;
- it does not select final full-BGS;
- it does not validate robustness appendix models I--L;
- author-style generation is not independent Dynare replication.

## Execution

1. Create D271 package-local directory.
2. Parse official appendix text anchors for E--H/M captions and nearby prose.
3. Inspect captured author scripts for available shock paths and output
   requirements.
4. Write object map and generation decision.
5. If a source-backed generation route exists for any E/H IRF object, run a
   bounded sampler-backed diagnostic using D270 sampler draws and record
   nonclaims.
6. Update D270/D176 report only if the phase produces new scientific evidence.

