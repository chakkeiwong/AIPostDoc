
        # Source Packet: Measurement, Data, And Likelihood Target

        Date: 2026-05-16T14:51:04+08:00
        Dossier ID: `measurement_data_likelihood`

        ## Witnesses

        - 00_sources/BGS_est_data.csv
- 00_sources/projectlib_qe_bgs_load_data.m
- 03_dynaremcp/data_contract_draft.json
- 03_dynaremcp/data_contract_approved_or_blocked.json
- 07_process_logs/data_contract_iteration_9_row_level_addendum.md

        ## Reliability Grades

        - Paper/PDF and rendered page crops: primary paper witness when page-image reviewed; OCR/text extraction alone is lower reliability.
        - YAML/source files: primary implementation-spec witness, not economic ground truth.
        - Branch reports and diagnostic `.mod` files: diagnostic evidence only.
        - Data CSV and `load_data.m`: final-data/source-script witnesses, not raw-source transform proof.
        - Learning notes and process logs: tool-design evidence, not model proof.

        ## Missing Evidence

        - raw-source transform parity
- source/vintage documentation
- missing-data policy
- measurement covariance and observation equation proof
- observable ordering tied to a solved model state vector

        ## Source-Use Rule

        Every later chapter may use this packet only with the dossier admission status `blocked_pending_evidence` and integration mode `blocked_docket_only`.
