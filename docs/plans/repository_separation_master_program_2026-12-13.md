# DynareMCP and AIPostDoc separation program

13 December 2026 · Local repository migration

## Baseline and purpose

DynareMCP owns macro model development, execution, comparisons, static replication triage, and MCP. AIPostDoc owns AI Junior PI, paper audits, scholarly authoring, the research corpus and the case studies. Preserve both main branches. Import the working snapshot with provenance to the source commit. Earlier history stays accessible in DynareMCP.

| Checkout | Fetched main and local HEAD | Pre-existing local work |
| --- | --- | --- |
| DynareMCP | `329cf431de690ebd06227f146cdb0191a399c73d` | Nine modified files and two new DynareOBC files |
| AIPostDoc | `0d64a66216b81b8509eccc4448b940149d254dce` | Initial README |

Fetching showed zero divergence. Use the working CLI to preserve the user's local solver arguments. Keep the two Git histories separate. Publication and commits require explicit permission under the project instructions.

## Inventory and decisions

[The inventory](repository_separation_inventory_2026-12-13.jsonl) records each original file's status, mode, type, SHA-256, byte count, owner, path and disposition. A symlink hash covers its target string. The inventory is a pre-edit snapshot. The target path for a split row is the AIPostDoc path, with the DynareMCP part at the source path. Run `python3 scripts/build_repository_separation_inventory.py --source ../DynareMCP --output /tmp/before.jsonl` against the original working tree to reproduce the classification. A clean checkout lacks the local edits and caches.

| Original paths | Disposition and rationale |
| --- | --- |
| `docs/AIpostdoc/`, `docs/FullRealLifeCaseStudy/`, BGS source PDFs, `.localsources/`, reviews | Move complete scholarly projects and source material with their relative links and exact-byte Git attributes. |
| `docs/plans/` | Keep the DynareMCP development and release plans and the two April reset memos referenced by the project. Move all research plans and their entire nested trees. The DynareMCP-prefixed BGS master explicitly assigns that case study to AI PostDoc. The RTX handoff covers research compute for the adjacent DSGE work. |
| `src/dynaremcp/` | Move research controllers, decision kernel, document checks, persistence, mission control, audit and scholarly harness. Use `src/aipostdoc/` for the maintained package. Keep the small standalone static package analyzer for both its existing consumers. Keep historical Phase 4/G1 replay modules and exact dependency snapshots in their original paths outside the installed package. |
| `scripts/`, `tests/`, `examples/` | Move tests, fixtures, research scripts and C harness with their implementations. Keep all model examples, release scripts, MCP and model tests. Split the shared test support. |
| Root files | Research instructions and memory follow the corpus. Adapt project instructions, README, package configuration, ignores and CLI to each project. The original design, log, PDF and bibliography stay with DynareMCP. |
| Ignored files | Preserve local caches and retained run data in place. Git metadata and workspace management mounts are outside the project inventory. |

## Review before execution

The first draft used a filename rule that separated nested plans from their programs and missed six Phase 5 tests. It also misplaced the April reset memos and described an archived symlink as excluded. Classification now uses the owning directory and includes the tracked symlink exactly, with its existing external target. The revised inventory covers 33,835 project files under 4,592 directories including the root and 955 ignored local files. All original paths and hashes match the pre-reload inventory. The review found 33,647 moves, 184 retained paths and four split files, with zero destination collisions. The inventory includes all 11 local changes. Inspecting Python imports across the proposed split identified the CLI and static source diagnostics as the two shared implementation points.

Installing two distributions that both provide `dynaremcp.cli` would cause conflicts. The revised plan uses distinct packages and console scripts. Historical replay files, protocol identifiers and archived records preserve the old names where required. The V38 test currently reads an old source blob from Git. Store the exact blob with its fixture, retain its SHA-256 check, and verify its original Git object ID. The destination ignores some tracked evidence. Stage the exact paths from the reviewed inventory, including those exceptions, and compare the index with the working copy.

## Execution and acceptance

1. Fetch, inventory and review the assignments and cross-project imports. Check for stale commits, overlapping edits and target collisions.
2. Copy the selected originals first. Verify each byte count, digest, executable mode and link before adapting current code. Keep the source available until verification succeeds.
3. Split the CLI, packages and tests. Preserve entry points for the model workflow and move the two research commands to AIPostDoc. Verify all three mission validators and command help. Stage only the split work, keeping pre-existing DynareOBC edits separate.
4. Move verified originals out of the DynareMCP working tree. Stop on a changed source, unexpected target or missing file. Git retains every moved original at the recorded source commit. Recover individual paths from that commit only after checking for newer edits.
5. Run `CUDA_VISIBLE_DEVICES=-1 python3 -B -m pytest -q` in each checkout using the local tfgpu Python with GPUs intentionally hidden. Check independently built wheels and joint installation in temporary environments. Compare collected cases to the baseline and reconcile the two trees against the file inventory. Investigate failures using focused reruns and record any unresolved dependency or baseline issue.

The pass criteria are complete path coverage, intact archived evidence, preserved local work, independent packages, working commands, passing structural validators and regression suites. Missing tests, package conflicts or unaccounted file changes require repair. Counts, disk size and compilation alone are descriptive. The checks concern software and file integrity. Scientific results, survey acceptance and runtime campaigns are outside this change. Record the outcome in [the result note](repository_separation_result_2026-12-13.md).
