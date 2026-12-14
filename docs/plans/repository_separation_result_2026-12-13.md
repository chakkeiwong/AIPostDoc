# Repository separation result

Completed locally on 14 December 2026 under the [13 December program](repository_separation_master_program_2026-12-13.md). Both local branches started at their fetched remote heads. DynareMCP remains based on `329cf431` and AIPostDoc on its own initial commit `0d64a66`. The owner authorized both pushes. The split reached main at `d542dd43` in DynareMCP and `06de828` in AIPostDoc. GitHub accepted the 94.79 MB BGS evidence archive with a large-file warning. The older research history remains in DynareMCP.

## Inventory reconciliation

The [pre-migration inventory](repository_separation_inventory_2026-12-13.jsonl) has SHA-256 `8b038138b6bce5b2adaf8b9b31610ec953d08b4c655063430159cb54e72d3851`. Automated path and content checks covered 33,833 tracked files, two untracked source files and 955 ignored local files. The review examined directory assignments, ambiguous plans, Python imports, commands, fixtures and current documentation. It did not evaluate every research document for scientific content.

| Disposition | Files | Verification |
| --- | ---: | --- |
| Moved to AIPostDoc | 33,647 | All copied hashes, modes and link targets matched before adaptation. The final index contains 33,535 exact original Git blobs and 112 adapted files. |
| Retained in DynareMCP | 184 | Includes two untracked local DynareOBC files. The README and triage import received migration edits. |
| Split across both | 4 | CLI, project metadata, test fixtures and ignore rules. |
| Local state | 955 | All original ignored paths remain present. |

The 112 adapted files comprise 61 source files, 44 tests, two instruction files and five operational documents or validators. All other research documents and the literature corpus preserve their original bytes. Git ignored 9,195 of the copied paths by default. Explicit path staging retained those files. The external symlink in the archived August 12 BGS baseline still refers to the original author's unavailable CIP literature directory. The AIPostDoc staged diff reports inherited whitespace in imported sources, fixtures and archived evidence. Preserving their bytes protects existing hash checks.

The new DynareMCP index has 189 files. The working changes still show the original nine modified paths with 132 additions and 24 deletions plus two untracked paths. For the two overlapping files, the unstaged added and removed lines match the original local changes exactly. The remaining pre-existing edits matched their snapshot hashes.

The AIPostDoc index has 33,668 paths including this note. The maintained package uses `aipostdoc`. Two repository-relative links under `src/dynaremcp` keep existing audit and scholarly references valid. That source-only directory also holds the original G1 and Phase 4/5 replay dependencies. The V38 fixture includes its historical Git blob and checks both its Git object ID and SHA-256. Both wheels contain their own copy of the small static package analyzer. The AIPostDoc wheel excludes the historical `dynaremcp` package. Run document-dependent commands from the matching AIPostDoc checkout. For simultaneous use, install the wheels so the checkout's replay package cannot shadow DynareMCP on `PYTHONPATH`.

## Verification

The tfgpu environment used Python 3.13 with GPUs intentionally hidden. The test commands used `CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1`. Test discovery used `python3 -B -m pytest --collect-only -q -p no:cacheprovider`. The two lists cover the original 1,957 test IDs once each, including the local DynareOBC tests.

| Check | Outcome |
| --- | --- |
| DynareMCP working tree, `python3 -B -m pytest -q -ra --tb=short` | 272 passed and one stdio test skipped in the sandbox. The skipped test passed under trusted local execution with `DYNAREMCP_REQUIRE_STDIO=1 python3 -B -m pytest -q tests/test_mcp_server.py::test_mcp_server_stdio_subprocess_client_smoke`. |
| DynareMCP staged-only extraction | 247 passed and the same conditional stdio skip. The user's unstaged DynareOBC work accounts for the difference in collection. |
| AIPostDoc, same full-suite command | Final run passed all 1,684 collected tests in 252.86 seconds. An additional optional module skipped at collection because the external scholarly surface audit skill is absent. |
| AIPostDoc validators | `python3 -B` accepted `docs/AIpostdoc/validate_mission_control.py`, `docs/AIpostdoc/validate_scholarly_readability_mission_control.py` and `docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py`. |
| Wheels | Built each from staged sources with `python3 -m pip wheel --no-deps --no-build-isolation --no-index .`. Installed both offline in one temporary environment. Their file sets are disjoint. Dynare model analysis, static triage, AI Junior PI mission status, audit and scholarly command help, BGS seed discovery and both legacy CLI forwards passed. |

The first AIPostDoc run found 60 failures. Historical audit fixtures and one data witness referenced the former package paths, and renaming paths in the H7 manifest invalidated its hash. Restoring the original manifests and adding the two internal links resolved all 60 on the focused retry. Seven representative tests also passed against staged files extracted to a separate directory. The full rerun passed after the final package and documentation updates.

Temporary recovery copies and test logs are under `/tmp/dynare-separation-IBNJAb9F/` on this machine. Git and the inventory provide the durable pre-split provenance.
