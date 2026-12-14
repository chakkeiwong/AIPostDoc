
        # Research Plan: Original-Model Atlas And Economic Mechanism

        Date: 2026-05-16T14:51:04+08:00
        Dossier ID: `model_atlas`

        ## Schema Snapshot

        ```text
        dossier_id: model_atlas
title: Original-Model Atlas And Economic Mechanism
objective_class: research_salvage
objective_rationale: A self-contained atlas is required before any annotated paper or implementation claim; it also tests whether the tool stack can summarize an unreliable model without treating one witness as truth.
research_question: What is the full economic object the BGS artifacts appear to describe, and which model blocks are currently witnessed, derived, diagnostic, or missing?
economic_object: Households, production, capital, banking, QE/policy, data/measurement, and state-space targets.
reader_prerequisites: graduate macroeconomics, DSGE notation, log-linearization, and basic state-space/likelihood concepts.
admission_status: blocked_pending_derivation
target_chapters: Original model overview; annotated candidate specification; implementation readiness.
allowed_integration_mode: blocked_docket_only
critic_decision: veto_full_chapter_input
        ```

        ## Phase 10a Question

        What is the full economic object the BGS artifacts appear to describe, and which model blocks are currently witnessed, derived, diagnostic, or missing?

        ## Why This Is In Scope

        A self-contained atlas is required before any annotated paper or implementation claim; it also tests whether the tool stack can summarize an unreliable model without treating one witness as truth.

        ## Required Witnesses

        - BGS paper PDF and Phase 3b transcription note
- projectlib_yamls/bgs_rnk_exo.yaml
- problem_cards.json
- phase4_auto_subset/model_block_status.json
- monograph_work/model_atlas_status.md

        ## Known Results Entering The Dossier

        - The pilot has source witnesses for many Appendix C.5 equations and a raw YAML model file.
- Phase 3d proved several paper/YAML mappings under explicit conventions and rejected several literal mappings.
- The current atlas is not sufficient for a reader to rebuild the full model.

        ## Required Work To Admit As Full Thesis Chapter

        - complete block-level model exposition
- complete equation inventory with status for every implementation-relevant equation
- primitive derivations for household, real-side, and banking blocks
- state-space closure and calibration/status map

        ## Next Research/Proof/Evidence Action

        Construct a model-atlas table from Appendix C.5, YAML blocks, and branch ledgers, then derive or block each implementation-relevant equation.

        ## Forbidden Local Optimization

        - Do not call the current atlas a corrected BGS model.
- Do not infer Dynare readiness from equation counts or YAML coverage.
