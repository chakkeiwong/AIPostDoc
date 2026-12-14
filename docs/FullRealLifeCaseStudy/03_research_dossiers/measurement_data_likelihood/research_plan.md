
        # Research Plan: Measurement, Data, And Likelihood Target

        Date: 2026-05-16T14:51:04+08:00
        Dossier ID: `measurement_data_likelihood`

        ## Schema Snapshot

        ```text
        dossier_id: measurement_data_likelihood
title: Measurement, Data, And Likelihood Target
objective_class: research_salvage
objective_rationale: A plausible model is not empirically usable without explicit date, source, scaling, transform, missingness, observable-order, and covariance contracts.
research_question: What measurement equations and data semantics are known, and what blocks likelihood/filter validation?
economic_object: Appendix A observables, author final CSV, load_data.m transformation hints, observable ordering, missing data, and likelihood target.
reader_prerequisites: graduate macroeconomics, DSGE notation, log-linearization, and basic state-space/likelihood concepts.
admission_status: blocked_pending_evidence
target_chapters: Measurement and data construction; likelihood readiness; TFP contract.
allowed_integration_mode: blocked_docket_only
critic_decision: veto_production_data_or_likelihood_claims
        ```

        ## Phase 10a Question

        What measurement equations and data semantics are known, and what blocks likelihood/filter validation?

        ## Why This Is In Scope

        A plausible model is not empirically usable without explicit date, source, scaling, transform, missingness, observable-order, and covariance contracts.

        ## Required Witnesses

        - 00_sources/BGS_est_data.csv
- 00_sources/projectlib_qe_bgs_load_data.m
- 03_dynaremcp/data_contract_draft.json
- 03_dynaremcp/data_contract_approved_or_blocked.json
- 07_process_logs/data_contract_iteration_9_row_level_addendum.md

        ## Known Results Entering The Dossier

        - Final CSV row count, date range, columns, hash, and blank-cell count were recorded.
- Formula-level measurement mappings are useful but not a production data pipeline.

        ## Required Work To Admit As Full Thesis Chapter

        - raw-source transform parity
- source/vintage documentation
- missing-data policy
- measurement covariance and observation equation proof
- observable ordering tied to a solved model state vector

        ## Next Research/Proof/Evidence Action

        Build a row-level transform parity dossier from load_data.m, source metadata, and final CSV, then link observables to a closed state-space ordering.

        ## Forbidden Local Optimization

        - Do not claim real-data likelihood/filter validation or TFP data readiness from final CSV inspection alone.
