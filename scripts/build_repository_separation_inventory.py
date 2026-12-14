from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess


AI_PLAN_PREFIXES = (
    "ai_",
    "ai-",
    "audit_",
    "bgs_",
    "bgs-",
    "industry_",
    "scholarly_",
    "maliar_",
    "researchassistant_",
    "aipostdoc_",
    "fixable_blockers",
    "reviews",
    "rtx_",
    "neutra_reset",
    "closest_known_answer",
    "dynaremcp_bgs_",
)

AI_MODULE_NAMES = {
    "decision_kernel.py",
    "document_substance.py",
    "execution_persistence.py",
    "mission_control.py",
}

# Frozen G1 and Phase 4 replay scripts bind these modules to their original
# import paths. Only the active aipostdoc package goes into the wheel.
REPLAY_MODULES = {
    "ai_junior_pi_g1_bundle.py",
    "ai_junior_pi_phase4.py",
    "ai_junior_pi_phase4c.py",
}

SPLIT_FILES = {
    ".gitignore",
    "pyproject.toml",
    "src/dynaremcp/cli.py",
    "tests/conftest.py",
}

AI_SCRIPT_PREFIXES = (
    "apply_bgs_",
    "audit_bgs_",
    "build_bgs_",
    "build_maliar_",
    "finalize_bgs_",
    "integrate_bgs_",
    "phase4_",
    "phase5c_",
    "run_maliar_",
    "scholarly_",
)


def run_git(root: Path, *arguments: str) -> bytes:
    return subprocess.run(
        ["git", "-C", str(root), *arguments],
        check=True,
        capture_output=True,
    ).stdout


def project_for(path: str) -> tuple[str, str]:
    parts = Path(path).parts
    name = Path(path).name
    if path in SPLIT_FILES:
        return "both", "Separate project-specific configuration, command or test support"
    if path == ".gitattributes":
        return "AIPostDoc", "Exact bytes of archived research sources and evidence"
    if path in {"AGENTS.md", "CLAUDE.md", "memory.md"}:
        return "AIPostDoc", "AI research operating contract or session memory"
    if path.startswith(("docs/AIpostdoc/", "docs/FullRealLifeCaseStudy/", "docs/reviews/")):
        return "AIPostDoc", "AI research, scholarly work, or review evidence"
    if path.startswith("docs/plans/"):
        stem = parts[2].lower()
        if stem.startswith(AI_PLAN_PREFIXES):
            return "AIPostDoc", "AI research, scholarly, BGS, or audit-replicate program"
        return "DynareMCP", "DynareMCP product, model-tool, or environment program"
    if path.startswith("docs/") and name in {
        "A Structural Investigation of Quantitative Easing RES Appendix Boehl(24).pdf",
        "A Structural Investigation of Quantitative Easing RES Boehl(24).pdf",
    }:
        return "AIPostDoc", "Primary BGS research sources"
    if path.startswith(".localsources/"):
        return "AIPostDoc", "Local scholarly sources used by the research corpus"
    if path.startswith("src/dynaremcp/"):
        top = parts[2] if len(parts) > 2 else ""
        if (
            top in {"audit", "scholarly_harness"}
            or top.startswith(("ai_junior_pi_", "ai_postdoc_", "audit_replicate"))
            or top in AI_MODULE_NAMES
        ):
            return "AIPostDoc", "AI Junior PI, audit-replication, or scholarly-authoring code"
    if path.startswith("tests/"):
        top = parts[1] if len(parts) > 1 else ""
        if (
            top == "scholarly_harness"
            or top.startswith(("test_ai_", "test_audit_", "test_phase4", "test_phase5"))
            or top in {
                "test_decision_kernel.py",
                "test_document_substance.py",
                "test_execution_persistence.py",
                "test_mission_control.py",
            }
            or (top == "fixtures" and len(parts) > 2 and parts[2].startswith(("audit_", "scholarly_")))
            or top == "phase4_network_relay_harness.c"
        ):
            return "AIPostDoc", "AI, audit-replication, or scholarly-authoring regression evidence"
    if path.startswith("scripts/") and name.startswith(AI_SCRIPT_PREFIXES):
        return "AIPostDoc", "AI, BGS, Maliar, or scholarly-authoring program script"
    return "DynareMCP", "Dynare model tooling, product documentation, or shared project configuration"


def main() -> int:
    parser = argparse.ArgumentParser(description="Inventory project ownership for the repository split.")
    parser.add_argument("--source", type=Path, default=Path(__file__).resolve().parents[2] / "DynareMCP")
    parser.add_argument("--output", type=Path, required=True, help="New JSONL snapshot to create")
    args = parser.parse_args()
    source = args.source.expanduser().resolve()
    output = args.output.expanduser().resolve()

    tracked = set(run_git(source, "ls-files", "-z").decode().split("\0")) - {""}
    visible_untracked = set(
        run_git(source, "ls-files", "--others", "--exclude-standard", "-z").decode().split("\0")
    ) - {""}
    ignored_untracked = set(
        run_git(source, "ls-files", "--others", "--ignored", "--exclude-standard", "-z").decode().split("\0")
    ) - {""}
    statuses: dict[str, str] = {}
    status_lines = run_git(
        source, "status", "--porcelain=v1", "--no-renames", "-z", "--untracked-files=all"
    ).split(b"\0")
    for record in status_lines:
        if len(record) < 4:
            continue
        status = record[:2].decode("ascii", errors="replace").strip() or "clean"
        path = record[3:].decode("utf-8", errors="surrogateescape")
        statuses[path] = status

    output.parent.mkdir(parents=True, exist_ok=True)
    counts = {"AIPostDoc": 0, "DynareMCP": 0, "both": 0}
    excluded_counts = dict.fromkeys(counts, 0)
    with output.open("x", encoding="utf-8", newline="\n") as stream:
        for path in sorted(tracked | visible_untracked | ignored_untracked):
            project, reason = project_for(path)
            source_path = source / path
            source_stat = source_path.lstat()
            is_ignored = path in ignored_untracked
            if is_ignored:
                excluded_counts[project] += 1
                action = "exclude_existing_ignored_local_state"
                source_status = "ignored"
            else:
                counts[project] += 1
                action = {"AIPostDoc": "move", "DynareMCP": "retain", "both": "split"}[project]
                source_status = statuses.get(path, "clean" if path in tracked else "untracked")
            content = (
                os.fsencode(source_path.readlink())
                if source_path.is_symlink()
                else source_path.read_bytes()
            )
            destination = path
            if (
                project in {"AIPostDoc", "both"}
                and path.startswith("src/dynaremcp/")
                and source_path.name not in REPLAY_MODULES
            ):
                destination = path.replace("src/dynaremcp/", "src/aipostdoc/", 1)
            row = {
                "source_path": path,
                "source_status": source_status,
                "source_kind": "symlink" if source_path.is_symlink() else "file",
                "size_bytes": source_stat.st_size,
                "mode_octal": format(stat.S_IMODE(source_stat.st_mode), "04o"),
                "sha256": hashlib.sha256(content).hexdigest(),
                "destination_project": project,
                "destination_path": destination,
                "action": action,
                "ownership_reason": reason,
            }
            stream.write(json.dumps(row, ensure_ascii=True, sort_keys=True) + "\n")

    print(json.dumps({
        "source": str(source),
        "output": str(output),
        "file_count": sum(counts.values()),
        "ownership_counts": counts,
        "excluded_ignored_file_count": sum(excluded_counts.values()),
        "excluded_ignored_counts": excluded_counts,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
