
        # Source Packet: Dynare .mod Candidate Portfolio And Promotion Ladder

        Date: 2026-05-16T14:51:04+08:00
        Dossier ID: `dynare_candidate_portfolio`

        ## Witnesses

        - 05_dynare_model/mod_candidate_portfolio.md
- 05_dynare_model/branches/*/branch_report.md
- 05_dynare_model/branches/*/diagnostic_candidate_mod.mod
- 05_dynare_model/branch_scorecard*.md
- 05_dynare_model/blocked_dynare_status.md

        ## Reliability Grades

        - Paper/PDF and rendered page crops: primary paper witness when page-image reviewed; OCR/text extraction alone is lower reliability.
        - YAML/source files: primary implementation-spec witness, not economic ground truth.
        - Branch reports and diagnostic `.mod` files: diagnostic evidence only.
        - Data CSV and `load_data.m`: final-data/source-script witnesses, not raw-source transform proof.
        - Learning notes and process logs: tool-design evidence, not model proof.

        ## Missing Evidence

        - None recorded.

        ## Source-Use Rule

        Every later chapter may use this packet only with the dossier admission status `admitted` and integration mode `full_chapter_input`.
