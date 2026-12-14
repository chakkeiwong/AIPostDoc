from __future__ import annotations

"""Small, source-preserving diagnostics for replication packages.

These checks are intentionally static. They identify missing declared
dependencies and likely artifact-emission routes, but do not import third-party
packages, execute author code, or certify a paper/code match.
"""

import ast
from collections.abc import Iterable, Mapping
from pathlib import Path
import re
import sys
from typing import Any


SCHEMA_VERSION = "audit_source_diagnostics.v1"
_REQ_NAME = re.compile(r"^([A-Za-z0-9_.-]+)")
_WRITER_METHODS = {
    "mkdir",
    "write_text",
    "write_bytes",
    "to_csv",
    "to_latex",
    "savefig",
}
_DIR_CREATORS = {"mkdir", "makedirs"}
_IMPORT_NODE = getattr(ast, "Import")


def _module_name(value: str) -> str:
    return value.split(".", 1)[0].replace("-", "_").lower()


def _requirements(path: Path | None) -> set[str]:
    if path is None or not path.is_file():
        return set()
    result: set[str] = set()
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line or line.startswith(("-", "git+", "http:" , "https:")):
            continue
        match = _REQ_NAME.match(line)
        if match:
            result.add(_module_name(match.group(1)))
    return result


def _imports_and_writes(
    path: Path, *, display_path: str | None = None
) -> tuple[set[str], list[dict[str, Any]], list[str]]:
    try:
        tree = ast.parse(
            path.read_text(encoding="utf-8", errors="replace"), filename=str(path)
        )
    except SyntaxError as exc:
        return set(), [], [f"syntax_error:{path}:{exc.lineno}"]
    imports: set[str] = set()
    writes: list[dict[str, Any]] = []
    errors: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, _IMPORT_NODE):
            imports.update(_module_name(alias.name) for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.add(_module_name(node.module))
        elif isinstance(node, ast.Call):
            name = _call_name(node.func)
            method = name.rsplit(".", 1)[-1]
            if method in _WRITER_METHODS:
                writes.append(
                    {
                        "path": display_path or str(path),
                        "line": node.lineno,
                        "operation": method,
                        "directory_creator": method in _DIR_CREATORS,
                        "status": "static_observation",
                    }
                )
    return imports, writes, errors


def _call_name(node: ast.AST) -> str:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        prefix = _call_name(node.value)
        return f"{prefix}.{node.attr}" if prefix else node.attr
    return "<dynamic>"


def analyze_source_package(
    root: Path,
    *,
    entry_paths: Iterable[str] | None = None,
    requirements_path: str | None = None,
) -> dict[str, Any]:
    """Return static dependency and artifact-emission diagnostics."""

    root = root.expanduser().resolve()
    if not root.is_dir() or root.is_symlink():
        return {
            "schema_version": SCHEMA_VERSION,
            "status": "invalid_input",
            "accepted": False,
            "root": str(root),
            "errors": ["source_root_must_be_regular_directory"],
            "diagnostics": [],
            "nonclaims": ["static_diagnostics_are_not_runtime_success"],
        }
    if entry_paths is None:
        paths = sorted(root.rglob("*.py"))
    else:
        paths = [root / Path(value) for value in entry_paths]
    paths = [path for path in paths if path.is_file() and not path.is_symlink()]
    requirement_file = (
        root / requirements_path
        if requirements_path is not None
        else next(iter(sorted(root.glob("requirements*.txt"))), None)
    )
    declared = _requirements(requirement_file)
    local_modules = _local_module_names(root)
    imports: set[str] = set()
    writers: list[dict[str, Any]] = []
    errors: list[str] = []
    for path in paths:
        found, observed_writes, parse_errors = _imports_and_writes(
            path, display_path=path.relative_to(root).as_posix()
        )
        imports.update(found)
        writers.extend(observed_writes)
        errors.extend(parse_errors)
    stdlib = {_module_name(name) for name in getattr(sys, "stdlib_module_names", ())}
    undeclared = sorted(imports - declared - local_modules - stdlib)
    diagnostics: list[dict[str, Any]] = []
    diagnostics.extend(
        {
            "kind": "undeclared_import",
            "name": name,
            "status": "requires_review",
            "evidence_class": "diagnostic_only",
        }
        for name in undeclared
    )
    diagnostics.append(
        {
            "kind": "artifact_emission_route",
            "status": "observed" if writers else "not_observed",
            "evidence_class": "diagnostic_only",
            "operations": writers,
            "next_check": "run_bounded_entry_point_smoke_test",
        }
    )
    return {
        "schema_version": SCHEMA_VERSION,
        "status": "accepted" if not errors else "partial",
        "accepted": True,
        "root": str(root),
        "requirements_path": None if requirement_file is None else str(requirement_file),
        "imports": sorted(imports),
        "declared_requirements": sorted(declared),
        "undeclared_imports": undeclared,
        "diagnostics": diagnostics,
        "errors": errors,
        "nonclaims": [
            "static_diagnostics_are_not_runtime_success",
            "undeclared_import_is_not_proof_of_unrunnable_environment",
            "writer_route_is_not_proof_of_successful_artifact_emission",
        ],
    }


def _local_module_names(root: Path) -> set[str]:
    modules: set[str] = set()
    for path in root.rglob("*.py"):
        if not path.is_file() or path.is_symlink():
            continue
        relative = path.relative_to(root)
        modules.add(_module_name(path.stem))
        if len(relative.parts) > 1:
            modules.add(_module_name(relative.parts[0]))
    return modules
