# Claude Persona Review Prompt: Russian-Doll Proposal With BGS Proof

You are a read-only reviewer. Do not edit files. Review the rendered text of a layered AI-PostDoc
Workbench proposal.

Review target:

```text
docs/AIpostdoc/reviews/russian_doll_proposal_with_bgs_proof_2026_06_11/rendered_artifact/ai_postdoc_workbench_russian_doll_proposal.txt
```

Plan:

```text
docs/plans/ai_postdoc_russian_doll_proposal_with_bgs_proof_2026-06-11.md
```

Context:

The user corrected a recurring agent failure: the agent tends to produce short few-page PDFs, but the
actual proposal should be a serious Russian-doll proposal/dossier. A short front door may be useful,
but it is not the whole proposal. The current draft tries to create a layered proposal with:

- Layer 1 front door;
- Layer 2 adoption case;
- Layer 3 build/test plan;
- Layer 4 evidence dossier;
- Layer 5 due-diligence appendices;
- Trial A, Trial C, supervised PI-facing pilot, restart validator, and BGS no-run controller proof;
- explicit non-claims.

Please review with these personas:

```text
skeptical PI
builder / technical lead
funder or panel reviewer
hostile anti-hype reviewer
junior postdoc / end user
```

For each persona answer:

1. What is the proposal asking for?
2. Is the Russian-doll structure useful, or just long?
3. Which layer is strongest?
4. Which layer is weakest?
5. What claim is actually supported?
6. What overclaim or confusion would block meeting use?
7. What one repair would most improve fit to the goal?

Then give a top-level verdict using exactly one of:

```text
ACCEPT_FOR_RUSSIAN_DOLL_MEETING_USE
ACCEPT_WITH_REPAIRS_FOR_RUSSIAN_DOLL_MEETING_USE
BLOCK_RUSSIAN_DOLL_PROPOSAL_REPAIR_REQUIRED
```

Block if:

- the artifact is still basically a compressed short pitch;
- layers are named but not used;
- evidence is an unstructured dump;
- BGS proof is overclaimed as BGS correctness, product capability, or implementation readiness;
- product/build path implies readiness without the product gates;
- personas cannot identify the proposal decision.

Do not require funding-panel readiness. The artifact is allowed to be a serious meeting/proposal
draft with explicit non-claims, not a final fundable submission.
