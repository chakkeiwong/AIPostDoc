from __future__ import annotations

import hashlib
import json
import os
import fcntl
import shutil
import sqlite3
import subprocess
import tempfile
import time
from collections.abc import Mapping
from contextlib import contextmanager
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Iterator

from .codex_runner import build_codex_argv, parse_codex_events
from .models import ValidationResult


H7_CONTRACT_SCHEMA = "dynaremcp.scholarly_harness.h7_contract.v1"
H7_REVISED_CONTRACT_SCHEMA = "dynaremcp.scholarly_harness.h7_contract.v2"
H7R3_CONTRACT_SCHEMA = "dynaremcp.scholarly_harness.h7_contract.v3"
H7R4_CONTRACT_SCHEMA = "dynaremcp.scholarly_harness.h7_contract.v4"
H7R5_CONTRACT_SCHEMA = "dynaremcp.scholarly_harness.h7_contract.v5"
H7_RUN_SCHEMA = "dynaremcp.scholarly_harness.h7_run.v1"
CONDITIONS = ("B0", "B1", "C1", "C2")
AUTHOR_ACTIONS = ("diagnosis", "edit_compile_readback", "semantic_verifier")
READ_ONLY_ACTIONS = {
    "diagnosis",
    "semantic_verifier",
    "c2_global_intervention",
    "c2_global_reverification",
    "global_reader",
    "blind_reader",
    "oracle_adjudicator",
}
REVISED_H7_SCHEMAS = {
    H7_REVISED_CONTRACT_SCHEMA,
    H7R3_CONTRACT_SCHEMA,
    H7R4_CONTRACT_SCHEMA,
    H7R5_CONTRACT_SCHEMA,
}
HISTORICAL_H7_SCHEMAS = {H7_REVISED_CONTRACT_SCHEMA, H7R3_CONTRACT_SCHEMA, H7R4_CONTRACT_SCHEMA}


def _now() -> str:
    return datetime.now(UTC).isoformat()


def _canonical_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def _sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _sha256_path(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _json_hash(value: Any) -> str:
    return _sha256_bytes(_canonical_json(value).encode("utf-8"))


def _ensure_column(connection: sqlite3.Connection, table: str, column: str, definition: str) -> None:
    columns = {str(row[1]) for row in connection.execute(f"PRAGMA table_info({table})")}
    if column not in columns:
        connection.execute(f"ALTER TABLE {table} ADD COLUMN {column} {definition}")


def _load_json(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return payload


def _pdf_page_count(path: Path) -> int:
    process = subprocess.run(
        ["pdfinfo", str(path)],
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        timeout=30,
    )
    if process.returncode != 0:
        raise ValueError(f"pdfinfo failed for {path}: {process.stderr.strip()}")
    for line in process.stdout.splitlines():
        if line.startswith("Pages:"):
            return int(line.split(":", 1)[1].strip())
    raise ValueError(f"pdfinfo did not report a page count for {path}")


def _pdf_text(path: Path) -> str:
    process = subprocess.run(
        # Content order is stable across small font-metric changes; the default
        # layout heuristic can move words between paragraphs after a rebuild.
        ["pdftotext", "-raw", str(path), "-"],
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        timeout=60,
    )
    if process.returncode != 0:
        raise ValueError(f"pdftotext failed for {path}: {process.stderr.strip()}")
    return process.stdout


def _validate_tex_pdf_alignment(tex_path: Path, pdf_path: Path) -> ValidationResult:
    with tempfile.TemporaryDirectory(prefix="h7r4-fixture-build-") as directory:
        temp = Path(directory)
        candidate_tex = temp / tex_path.name
        shutil.copy2(tex_path, candidate_tex)
        process = subprocess.run(
            ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error", candidate_tex.name],
            cwd=temp,
            check=False,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=120,
        )
        if process.returncode != 0:
            return ValidationResult(False, (f"H7R4 fixture TeX does not compile: {tex_path}",))
        built_pdf = temp / f"{tex_path.stem}.pdf"
        if _pdf_page_count(built_pdf) != _pdf_page_count(pdf_path):
            return ValidationResult(False, (f"H7R4 fixture TeX/PDF page counts disagree: {tex_path}",))
        if _pdf_text(built_pdf) != _pdf_text(pdf_path):
            return ValidationResult(False, (f"H7R4 fixture TeX/PDF extracted text disagrees: {tex_path}",))
    return ValidationResult(True)


def _snapshot(root: Path) -> dict[str, str]:
    return {
        str(path.relative_to(root)): _sha256_path(path)
        for path in root.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts
    }


def _changed_paths(before: Mapping[str, str], after: Mapping[str, str]) -> list[str]:
    return sorted(path for path in set(before) | set(after) if before.get(path) != after.get(path))


def _is_v4(schema_version: str | None) -> bool:
    return schema_version in {H7R4_CONTRACT_SCHEMA, H7R5_CONTRACT_SCHEMA}


@contextmanager
def _h7_controller_lock(run_dir: Path) -> Iterator[bool]:
    lock_path = run_dir.expanduser().resolve() / "controller.lock"
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_path.open("a+b") as handle:
        try:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            yield False
            return
        try:
            yield True
        finally:
            fcntl.flock(handle.fileno(), fcntl.LOCK_UN)


def _extract_unit(source: str, start_marker: str, end_marker: str) -> str:
    if source.count(start_marker) != 1 or source.count(end_marker) != 1:
        raise ValueError(f"unit markers must occur exactly once: {start_marker}, {end_marker}")
    start = source.index(start_marker) + len(start_marker)
    end = source.index(end_marker)
    if end <= start:
        raise ValueError(f"unit markers are reversed: {start_marker}, {end_marker}")
    return source[start:end].strip()


def _current_rendered_unit_pages(workspace: Path, units: list[Mapping[str, Any]]) -> dict[str, list[int]]:
    source = (workspace / "candidate.tex").read_text(encoding="utf-8")
    instrumented = source
    tags: dict[str, tuple[str, str]] = {}
    for unit in units:
        unit_id = str(unit["unit_id"])
        start_marker = str(unit["start_marker"])
        end_marker = str(unit["end_marker"])
        if instrumented.count(start_marker) != 1 or instrumented.count(end_marker) != 1:
            raise ValueError(f"cannot map rendered pages for {unit_id}: unit markers are missing or duplicated")
        start_tag = f"H7_PAGE_START_{unit_id.replace('-', '_')}"
        end_tag = f"H7_PAGE_END_{unit_id.replace('-', '_')}"
        tags[unit_id] = (start_tag, end_tag)
        instrumented = instrumented.replace(start_marker, start_marker + f"\n\\typeout{{{start_tag}:\\thepage}}")
        instrumented = instrumented.replace(end_marker, f"\\typeout{{{end_tag}:\\thepage}}\n" + end_marker)

    with tempfile.TemporaryDirectory(prefix="h7-page-map-") as directory:
        temp = Path(directory)
        tex_path = temp / "candidate-map.tex"
        tex_path.write_text(instrumented, encoding="utf-8")
        env = {**os.environ, "TEXINPUTS": f"{workspace}{os.pathsep}"}
        for _ in range(2):
            process = subprocess.run(
                ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", tex_path.name],
                cwd=temp,
                env=env,
                check=False,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                timeout=60,
            )
            if process.returncode != 0:
                raise ValueError(f"could not derive current H7 rendered page map: {process.stdout[-2000:]}")
        log = (temp / "candidate-map.log").read_text(encoding="utf-8", errors="replace")

    pages: dict[str, list[int]] = {}
    for unit_id, (start_tag, end_tag) in tags.items():
        start_matches = [line for line in log.splitlines() if line.startswith(start_tag + ":")]
        end_matches = [line for line in log.splitlines() if line.startswith(end_tag + ":")]
        if len(start_matches) != 1 or len(end_matches) != 1:
            raise ValueError(f"could not locate a unique current rendered page range for {unit_id}")
        start = int(start_matches[0].split(":", 1)[1])
        end = int(end_matches[0].split(":", 1)[1])
        if end < start:
            raise ValueError(f"current rendered page range is reversed for {unit_id}")
        pages[unit_id] = list(range(start, end + 1))
    return pages


def _render_pdf_pages(pdf_path: Path, target_dir: Path, pages: list[int], dpi: int) -> list[dict[str, Any]]:
    if not pages or pages != list(range(pages[0], pages[-1] + 1)):
        raise ValueError("H7 rendered page request must be one non-empty contiguous range")
    target_dir.mkdir(parents=True, exist_ok=True)
    evidence = []
    for page in pages:
        prefix = target_dir / f"page-{page}"
        process = subprocess.run(
            [
                "pdftoppm",
                "-f",
                str(page),
                "-l",
                str(page),
                "-singlefile",
                "-png",
                "-r",
                str(dpi),
                str(pdf_path),
                str(prefix),
            ],
            check=False,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=120,
        )
        if process.returncode != 0:
            raise ValueError(f"could not render H7 page {page} from {pdf_path}: {process.stderr.strip()}")
        path = target_dir / f"page-{page}.png"
        if not path.is_file():
            raise ValueError(f"H7 rendered evidence is missing page {page} for {pdf_path}")
        evidence.append({
            "page": page,
            "path": str(path.relative_to(target_dir.parents[2])),
            "sha256": _sha256_path(path),
        })
    return evidence


def _prepare_v4_rendered_evidence(
    workspace: Path,
    action: Mapping[str, Any],
    packet: Mapping[str, Any],
    protocol: Mapping[str, Any],
) -> dict[str, Any]:
    render_root = workspace / "rendered" / "h7_current"
    if render_root.exists():
        shutil.rmtree(render_root)
    render_root.mkdir(parents=True)
    dpi = int(protocol["render_dpi"])
    stage = str(action["stage"])
    if action.get("arm_id"):
        pages = (
            list(packet["active_unit"]["pages"])
            if action.get("unit_id")
            else list(range(1, int(packet["page_count"]) + 1))
        )
        return {
            "dpi": dpi,
            "scratch_policy": "rendered/h7_current is the only permitted render path",
            "artifacts": [{
                "label": "candidate",
                "pdf_path": "candidate.pdf",
                "pages": _render_pdf_pages(workspace / "candidate.pdf", render_root / "candidate", pages, dpi),
            }],
        }
    artifacts = []
    for row in packet.get("blind_artifacts", []):
        label = str(row["label"])
        pdf_path = workspace / str(row["pdf_path"])
        pages = list(range(1, _pdf_page_count(pdf_path) + 1))
        artifacts.append({
            "label": label,
            "pdf_path": str(row["pdf_path"]),
            "pages": _render_pdf_pages(pdf_path, render_root / label, pages, dpi),
        })
    return {
        "dpi": dpi,
        "scratch_policy": "rendered/h7_current is the only permitted render path",
        "artifacts": artifacts,
    }


def _verify_v4_edit_render(workspace: Path, pages: list[int], dpi: int) -> ValidationResult:
    actual_root = workspace / "rendered" / "h7_current" / "candidate"
    with tempfile.TemporaryDirectory(prefix="h7r4-render-verify-") as directory:
        expected_root = Path(directory) / "candidate"
        expected = _render_pdf_pages(workspace / "candidate.pdf", expected_root, pages, dpi)
        errors = []
        expected_names = {Path(row["path"]).name for row in expected}
        actual_names = {path.name for path in actual_root.glob("page-*.png") if path.is_file()}
        if actual_names != expected_names:
            errors.append("H7R4 edit did not leave exactly the post-edit active pages in rendered/h7_current")
        for name in sorted(expected_names & actual_names):
            if _sha256_path(actual_root / name) != _sha256_path(expected_root / name):
                errors.append(f"H7R4 rendered evidence does not match candidate.pdf for {name}")
    return ValidationResult(not errors, tuple(errors))


def validate_h7_contract(root: Path) -> ValidationResult:
    root = root.expanduser().resolve()
    errors: list[str] = []
    warnings: list[str] = []
    contract_path = root / "h7_contract.json"
    try:
        contract = _load_json(contract_path)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        return ValidationResult(False, (f"could not load H7 contract: {exc}",))
    schema_version = contract.get("schema_version")
    supported_schemas = {H7_CONTRACT_SCHEMA, *REVISED_H7_SCHEMAS}
    if schema_version not in supported_schemas:
        errors.append(
            "H7 contract schema must be one of " + ", ".join(sorted(supported_schemas))
        )
    if contract.get("model") != "gpt-5.6-sol" or contract.get("model_reasoning_effort") != "xhigh":
        errors.append("H7 same-model contract must bind gpt-5.6-sol at xhigh reasoning")
    if contract.get("codex_cli_version") != "0.144.5":
        errors.append("H7 contract must bind the reviewed Codex CLI version 0.144.5")
    if contract.get("web_search") != "disabled" or contract.get("mcp_servers") != "disabled":
        errors.append("H7 worker web search and MCP surfaces must be disabled")
    conditions = contract.get("conditions")
    if not isinstance(conditions, dict) or set(conditions) != set(CONDITIONS):
        errors.append("H7 contract must define exactly B0, B1, C1, and C2")
    order = contract.get("condition_order")
    fixtures = contract.get("fixtures")
    if not isinstance(fixtures, dict) or set(fixtures) != {"f101", "f102"}:
        errors.append("H7 contract must bind exactly fixtures f101 and f102")
        fixtures = {}
    if not isinstance(order, dict) or set(order) != set(fixtures):
        errors.append("H7 condition order must cover every fixture exactly once")
        order = {}
    for fixture_id, fixture_order in order.items():
        if not isinstance(fixture_order, list) or tuple(sorted(fixture_order)) != tuple(sorted(CONDITIONS)):
            errors.append(f"{fixture_id} condition order must contain each condition exactly once")

    worker_root = (root / str(contract.get("worker_root", "worker"))).resolve()
    oracle_path = (root / str(contract.get("oracle_path", "oracle/failure_oracles.json"))).resolve()
    try:
        oracle_path.relative_to(worker_root)
    except ValueError:
        pass
    else:
        errors.append("H7 oracle must be outside the worker root")
    if not oracle_path.is_file():
        errors.append("H7 oracle file is missing")
    elif _sha256_path(oracle_path) != contract.get("oracle_sha256"):
        errors.append("H7 oracle hash does not match the frozen contract")

    for fixture_id, fixture in fixtures.items():
        if not isinstance(fixture, dict):
            errors.append(f"fixture {fixture_id} must be an object")
            continue
        tex_path = (root / str(fixture.get("tex_path", ""))).resolve()
        pdf_path = (root / str(fixture.get("pdf_path", ""))).resolve()
        for path, key, label in (
            (tex_path, "tex_sha256", "TeX"),
            (pdf_path, "pdf_sha256", "PDF"),
        ):
            if not path.is_file():
                errors.append(f"fixture {fixture_id} {label} is missing")
            elif _sha256_path(path) != fixture.get(key):
                errors.append(f"fixture {fixture_id} {label} hash does not match the frozen contract")
            try:
                path.relative_to(worker_root)
            except ValueError:
                errors.append(f"fixture {fixture_id} {label} must live under the worker root")
        if pdf_path.is_file():
            try:
                pages = _pdf_page_count(pdf_path)
            except ValueError as exc:
                errors.append(str(exc))
            else:
                if pages != fixture.get("page_count"):
                    errors.append(f"fixture {fixture_id} PDF page count is stale")
        if _is_v4(schema_version) and tex_path.is_file() and pdf_path.is_file():
            errors.extend(_validate_tex_pdf_alignment(tex_path, pdf_path).errors)
        units = fixture.get("units")
        if not isinstance(units, list) or len(units) != 2:
            errors.append(f"fixture {fixture_id} must contain exactly two argument units")
            continue
        source = tex_path.read_text(encoding="utf-8") if tex_path.is_file() else ""
        covered_pages: list[int] = []
        for index, unit in enumerate(units, start=1):
            if not isinstance(unit, dict) or unit.get("unit_id") != f"unit-{index:03d}":
                errors.append(f"fixture {fixture_id} unit {index} has an invalid stable ID")
                continue
            pages = unit.get("pages")
            if not isinstance(pages, list) or pages != list(range(pages[0], pages[-1] + 1)):
                errors.append(f"fixture {fixture_id} {unit.get('unit_id')} pages must be gap-free and ordered")
            elif schema_version == H7_CONTRACT_SCHEMA and not 4 <= len(pages) <= 5:
                errors.append(f"fixture {fixture_id} {unit.get('unit_id')} must cover 4-5 rendered pages")
            elif schema_version in REVISED_H7_SCHEMAS and not 2 <= len(pages) <= 5:
                errors.append(f"revised fixture {fixture_id} {unit.get('unit_id')} must cover 2-5 rendered pages")
            else:
                covered_pages.extend(pages)
            try:
                unit_source = _extract_unit(source, str(unit.get("start_marker")), str(unit.get("end_marker")))
            except ValueError as exc:
                errors.append(f"fixture {fixture_id}: {exc}")
            else:
                if not unit_source:
                    errors.append(f"fixture {fixture_id} {unit.get('unit_id')} is empty")
        if fixture.get("page_count") and covered_pages != list(range(2, int(fixture["page_count"]) + 1)):
            errors.append(f"fixture {fixture_id} units must cover every post-opening page exactly once")

    protocol = contract.get("call_protocol")
    if not isinstance(protocol, dict):
        errors.append("H7 call protocol is missing")
    else:
        mandatory = 8 * 2 * len(AUTHOR_ACTIONS) + 2 + 8 + 2 + 2
        conditional = 2 * 2
        if schema_version in REVISED_H7_SCHEMAS:
            retry_reserve = int(protocol.get("reserved_retry_count", -1))
            failure_allowance = int(protocol.get("failure_allowance", -1))
            worst_case = mandatory + conditional + retry_reserve + failure_allowance
            if retry_reserve < 0 or failure_allowance < 0:
                errors.append("revised H7 contract must declare non-negative retry and failure reserves")
            if protocol.get("conditional_call_count") != conditional:
                errors.append(f"revised H7 conditional call count must be {conditional}")
            if protocol.get("worst_case_call_count") != worst_case:
                errors.append(f"revised H7 worst-case call count must be {worst_case}")
            if int(protocol.get("maximum_call_count", -1)) < worst_case:
                errors.append("revised H7 maximum call count must cover the declared worst-case reservation")
            if _is_v4(schema_version):
                if failure_allowance != 0:
                    errors.append("H7R4 uses explicit retry reserve only; failure allowance must be zero")
                if protocol.get("maximum_attempts_per_fresh_action") != 2:
                    errors.append("H7R4 must cap each fresh action at two total attempts")
                if protocol.get("maximum_attempts_per_persistent_action") != 1:
                    errors.append("H7R4 persistent actions must be non-retryable")
                if protocol.get("timeout_seconds_per_call") != 1500:
                    errors.append("H7R4 per-call timeout must be 1500 seconds")
                if protocol.get("maximum_packet_bytes") != 49152:
                    errors.append("H7R4 maximum packet size must be 49152 bytes")
                if protocol.get("maximum_durable_state_bytes") != 24576:
                    errors.append("H7R4 maximum durable state size must be 24576 bytes")
                if protocol.get("maximum_compact_findings_per_action") != 12:
                    errors.append("H7R4 compact state must retain at most 12 findings per action")
                if protocol.get("maximum_compact_text_chars") != 1200:
                    errors.append("H7R4 compact state text fields must be capped at 1200 characters")
                if protocol.get("render_dpi") != 120:
                    errors.append("H7R4 controller render DPI must be 120")
        maximum = mandatory + conditional if schema_version == H7_CONTRACT_SCHEMA else int(protocol.get("maximum_call_count", 0))
        if protocol.get("per_unit") != list(AUTHOR_ACTIONS):
            errors.append("H7 per-unit protocol must be diagnosis, edit/compile/readback, fresh verifier")
        if protocol.get("mandatory_call_count") != mandatory:
            errors.append(f"H7 mandatory call count must be {mandatory}")
        if protocol.get("maximum_call_count") != maximum:
            errors.append(f"H7 maximum call count must be {maximum}")
        if protocol.get("maximum_global_repairs_per_c2_arm") != 1:
            errors.append("H7 C2 repair ceiling must be one per C2 arm")
    if schema_version in REVISED_H7_SCHEMAS:
        implementation_manifest = contract.get("implementation_manifest")
        if not isinstance(implementation_manifest, dict):
            errors.append("revised H7 contract must bind an implementation manifest")
        elif not implementation_manifest.get("files") or not implementation_manifest.get("sha256"):
            errors.append("revised H7 implementation manifest must bind files and a manifest hash")
        else:
            files = implementation_manifest.get("files", {})
            if not isinstance(files, dict) or any(not isinstance(key, str) or not isinstance(value, str) for key, value in files.items()):
                errors.append("revised H7 implementation manifest files must map repository paths to SHA-256 hashes")
            else:
                repository_root = root.parents[3]
                for relative_path, expected_hash in files.items():
                    implementation_path = repository_root / relative_path
                    if not implementation_path.is_file():
                        errors.append(f"revised H7 implementation file is missing: {relative_path}")
                    elif _sha256_path(implementation_path) != expected_hash:
                        message = f"revised H7 implementation drift detected: {relative_path}"
                        if schema_version in HISTORICAL_H7_SCHEMAS:
                            warnings.append(message + "; historical contract is preserved but not runnable")
                        else:
                            errors.append(message)
                unhashed_manifest = {key: value for key, value in implementation_manifest.items() if key != "sha256"}
                if _json_hash(unhashed_manifest) != implementation_manifest.get("sha256"):
                    message = "revised H7 implementation manifest hash is stale"
                    if schema_version in HISTORICAL_H7_SCHEMAS:
                        warnings.append(message + "; historical contract is preserved but not runnable")
                    else:
                        errors.append(message)
    if contract.get("promotion_contract", {}).get("retention_rule", "").strip() == "":
        errors.append("H7 retention rule must be frozen before execution")
    return ValidationResult(
        not errors,
        tuple(errors),
        tuple(warnings),
        details={
            "contract_path": str(contract_path),
            "contract_sha256": _sha256_path(contract_path),
            "fixture_count": len(fixtures),
            "mandatory_call_count": contract.get("call_protocol", {}).get("mandatory_call_count"),
            "maximum_call_count": contract.get("call_protocol", {}).get("maximum_call_count"),
            "schema_version": schema_version,
            "certification_boundary": "comparison_preflight_only_no_model_execution_or_product_verdict",
        },
    )


def _blind_labels(fixture_id: str, seed: str = "h7-blind-labels-v1") -> dict[str, str]:
    ranked = sorted(CONDITIONS, key=lambda condition: _sha256_bytes(f"{seed}:{fixture_id}:{condition}".encode()))
    return {condition: chr(ord("A") + index) for index, condition in enumerate(ranked)}


class H7RunStore:
    def __init__(self, path: Path):
        self.path = path.expanduser().resolve()
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.connection = sqlite3.connect(self.path)
        self.connection.row_factory = sqlite3.Row
        self.connection.execute("PRAGMA foreign_keys = ON")
        self.connection.execute("PRAGMA journal_mode = WAL")

    def close(self) -> None:
        self.connection.close()

    def __enter__(self) -> H7RunStore:
        return self

    def __exit__(self, exc_type: object, exc: object, traceback: object) -> None:
        self.close()

    @contextmanager
    def transaction(self) -> Iterator[sqlite3.Connection]:
        with self.connection:
            yield self.connection

    def create_schema(self) -> None:
        self.connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS metadata(key TEXT PRIMARY KEY, value TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS arms(
                arm_id TEXT PRIMARY KEY,
                fixture_id TEXT NOT NULL,
                condition TEXT NOT NULL,
                sequence INTEGER NOT NULL UNIQUE,
                workspace TEXT NOT NULL,
                status TEXT NOT NULL,
                thread_id TEXT,
                candidate_tex_hash TEXT,
                candidate_pdf_hash TEXT,
                frozen_tex_hash TEXT,
                frozen_pdf_hash TEXT,
                UNIQUE(fixture_id, condition)
            );
            CREATE TABLE IF NOT EXISTS actions(
                action_id TEXT PRIMARY KEY,
                arm_id TEXT REFERENCES arms(arm_id),
                fixture_id TEXT NOT NULL,
                condition TEXT,
                sequence INTEGER NOT NULL UNIQUE,
                stage TEXT NOT NULL,
                unit_id TEXT,
                status TEXT NOT NULL,
                conditional INTEGER NOT NULL DEFAULT 0,
                fresh_context INTEGER NOT NULL,
                packet_path TEXT,
                packet_hash TEXT,
                output_path TEXT,
                manifest_path TEXT,
                result_status TEXT,
                started_at TEXT,
                completed_at TEXT
            );
            CREATE TABLE IF NOT EXISTS call_records(
                call_id INTEGER PRIMARY KEY AUTOINCREMENT,
                action_id TEXT NOT NULL REFERENCES actions(action_id),
                model TEXT NOT NULL,
                reasoning_effort TEXT NOT NULL,
                thread_id TEXT,
                input_tokens INTEGER,
                cached_input_tokens INTEGER,
                output_tokens INTEGER,
                wall_time_seconds REAL,
                status TEXT NOT NULL,
                payload_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS blind_labels(
                fixture_id TEXT NOT NULL,
                condition TEXT NOT NULL,
                blind_label TEXT NOT NULL,
                PRIMARY KEY(fixture_id, condition),
                UNIQUE(fixture_id, blind_label)
            );
            CREATE TABLE IF NOT EXISTS events(
                event_id INTEGER PRIMARY KEY AUTOINCREMENT,
                occurred_at TEXT NOT NULL,
                event_type TEXT NOT NULL,
                entity_id TEXT NOT NULL,
                payload_json TEXT NOT NULL
            );
            """
        )
        _ensure_column(self.connection, "call_records", "attempt_id", "TEXT")
        _ensure_column(self.connection, "call_records", "attempt_dir", "TEXT")
        _ensure_column(self.connection, "call_records", "packet_hash", "TEXT")
        _ensure_column(self.connection, "call_records", "manifest_path", "TEXT")
        self.connection.commit()

    def set_metadata(self, key: str, value: str) -> None:
        with self.transaction() as conn:
            conn.execute(
                "INSERT INTO metadata(key,value) VALUES (?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                (key, value),
            )

    def get_metadata(self, key: str) -> str | None:
        row = self.connection.execute("SELECT value FROM metadata WHERE key=?", (key,)).fetchone()
        return str(row["value"]) if row else None

    def event(self, event_type: str, entity_id: str, payload: Mapping[str, Any]) -> None:
        with self.transaction() as conn:
            conn.execute(
                "INSERT INTO events(occurred_at,event_type,entity_id,payload_json) VALUES (?,?,?,?)",
                (_now(), event_type, entity_id, _canonical_json(dict(payload))),
            )

    def veto_persistent_arm(
        self,
        arm_id: str,
        action_id: str,
        *,
        result_status: str,
        reason: list[str] | tuple[str, ...],
        call_id: int | None = None,
        call_status: str = "persistent_validation_veto",
        call_record: Mapping[str, Any] | None = None,
    ) -> None:
        """Close a persistent arm after an unrecoverable local observation failure.

        A continuing remote thread cannot be rolled back from a local workspace.
        The affected action and call are therefore terminal evidence, while all
        remaining actions in the arm are skipped and the arm is removed from the
        executable frontier in the same transaction.
        """
        now = _now()
        payload = {"arm_id": arm_id, "action_id": action_id, "reason": list(reason)}
        with self.transaction() as conn:
            arm = conn.execute("SELECT status FROM arms WHERE arm_id=?", (arm_id,)).fetchone()
            if arm is None:
                raise ValueError(f"unknown H7 arm {arm_id}")
            conn.execute(
                "UPDATE actions SET status='blocked',result_status=?,completed_at=? "
                "WHERE action_id=? AND arm_id=?",
                (result_status, now, action_id, arm_id),
            )
            conn.execute(
                "UPDATE actions SET status='skipped',result_status='arm_vetoed',completed_at=? "
                "WHERE arm_id=? AND action_id<>? AND status IN ('pending','running')",
                (now, arm_id, action_id),
            )
            if call_record is not None and call_id is not None:
                conn.execute(
                    "UPDATE call_records SET thread_id=?,input_tokens=?,cached_input_tokens=?,output_tokens=?,"
                    "wall_time_seconds=?,status=?,payload_json=? WHERE call_id=? AND action_id=?",
                    (
                        call_record.get("thread_id"),
                        call_record.get("input_tokens"),
                        call_record.get("cached_input_tokens"),
                        call_record.get("output_tokens"),
                        call_record.get("wall_time_seconds"),
                        call_status,
                        _canonical_json(dict(call_record)),
                        call_id,
                        action_id,
                    ),
                )
            elif call_id is None:
                conn.execute(
                    "UPDATE call_records SET status=? WHERE action_id=? AND status IN ('started','blocked')",
                    (call_status, action_id),
                )
            else:
                conn.execute(
                    "UPDATE call_records SET status=? WHERE call_id=? AND action_id=?",
                    (call_status, call_id, action_id),
                )
            conn.execute("UPDATE arms SET status='arm_vetoed' WHERE arm_id=?", (arm_id,))
            conn.execute("UPDATE metadata SET value='arm_vetoed' WHERE key='status'")
            conn.execute(
                "INSERT INTO events(occurred_at,event_type,entity_id,payload_json) VALUES (?,?,?,?)",
                (now, "h7_persistent_arm_vetoed", arm_id, _canonical_json(payload)),
            )

    def actions(self) -> list[dict[str, Any]]:
        return [dict(row) for row in self.connection.execute("SELECT * FROM actions ORDER BY sequence")]

    def arms(self) -> list[dict[str, Any]]:
        return [dict(row) for row in self.connection.execute("SELECT * FROM arms ORDER BY sequence")]

    def next_action(self) -> dict[str, Any] | None:
        if _is_v4(self.get_metadata("contract_schema_version")):
            blocked = self.connection.execute(
                "SELECT 1 FROM actions WHERE status='blocked' AND result_status IN "
                "('invocation_failed','validation_failed') LIMIT 1"
            ).fetchone()
            if blocked is not None:
                return None
        row = self.connection.execute(
            "SELECT a.* FROM actions AS a "
            "WHERE (a.status='running' OR (a.status='pending' AND a.conditional=0)) "
            "AND (a.arm_id IS NULL OR NOT EXISTS ("
            "SELECT 1 FROM arms AS vetoed WHERE vetoed.arm_id=a.arm_id AND vetoed.status='arm_vetoed'"
            ")) ORDER BY CASE a.status WHEN 'running' THEN 0 ELSE 1 END, a.sequence LIMIT 1"
        ).fetchone()
        return dict(row) if row else None

    def activate_c2_repair(self, arm_id: str) -> None:
        with self.transaction() as conn:
            updated = conn.execute(
                "UPDATE actions SET conditional=0 WHERE arm_id=? AND stage IN "
                "('c2_global_repair','c2_global_reverification') AND status='pending'",
                (arm_id,),
            ).rowcount
            if updated != 2:
                raise ValueError(f"C2 arm {arm_id} does not have exactly two pending repair actions")
        self.event("c2_repair_activated", arm_id, {"action_count": updated})

    def skip_c2_repair(self, arm_id: str) -> None:
        with self.transaction() as conn:
            updated = conn.execute(
                "UPDATE actions SET status='skipped',result_status='not_triggered',completed_at=? "
                "WHERE arm_id=? AND stage IN ('c2_global_repair','c2_global_reverification') "
                "AND status='pending'",
                (_now(), arm_id),
            ).rowcount
            if updated != 2:
                raise ValueError(f"C2 arm {arm_id} does not have exactly two pending repair actions")

    def snapshot(self) -> dict[str, Any]:
        statuses = {
            str(row["status"]): int(row["count"])
            for row in self.connection.execute("SELECT status,COUNT(*) AS count FROM actions GROUP BY status")
        }
        completed_calls = int(
            self.connection.execute("SELECT COUNT(*) FROM call_records WHERE status='accepted'").fetchone()[0]
        )
        attempted_calls = int(self.connection.execute("SELECT COUNT(*) FROM call_records").fetchone()[0])
        maximum = int(self.get_metadata("maximum_call_count") or 0)
        required_remaining = int(self.connection.execute(
            "SELECT COUNT(*) FROM actions WHERE conditional=0 AND status IN ('pending','running')"
        ).fetchone()[0])
        potential_remaining = int(self.connection.execute(
            "SELECT COUNT(*) FROM actions WHERE status IN ('pending','running')"
        ).fetchone()[0])
        reserve_total = int(self.get_metadata("reserved_retry_count") or 0) + int(
            self.get_metadata("failure_allowance") or 0
        )
        failed_attempts = attempted_calls - completed_calls
        reserve_remaining = max(reserve_total - failed_attempts, 0)
        remaining_ceiling = maximum - attempted_calls
        revised_contract = self.get_metadata("contract_schema_version") in REVISED_H7_SCHEMAS
        worst_case_remaining = potential_remaining + reserve_remaining if revised_contract else required_remaining
        return {
            "schema_version": H7_RUN_SCHEMA,
            "run_dir": self.get_metadata("run_dir"),
            "contract_sha256": self.get_metadata("contract_sha256"),
            "status": self.get_metadata("status"),
            "model": self.get_metadata("model"),
            "model_reasoning_effort": self.get_metadata("model_reasoning_effort"),
            "action_status_counts": statuses,
            "accepted_model_calls": completed_calls,
            "attempted_model_calls": attempted_calls,
            "maximum_call_count": maximum,
            "remaining_call_ceiling": remaining_ceiling,
            "required_actions_remaining": required_remaining,
            "potential_actions_remaining": potential_remaining,
            "reserved_retry_count": int(self.get_metadata("reserved_retry_count") or 0),
            "failure_allowance": int(self.get_metadata("failure_allowance") or 0),
            "failed_attempts": failed_attempts,
            "reserved_failures_remaining": reserve_remaining,
            "worst_case_calls_remaining": worst_case_remaining,
            "call_budget_feasible": worst_case_remaining <= remaining_ceiling,
            "next_action": self.next_action(),
            "arms": self.arms(),
        }


def _insert_action(
    conn: sqlite3.Connection,
    *,
    action_id: str,
    arm_id: str | None,
    fixture_id: str,
    condition: str | None,
    sequence: int,
    stage: str,
    unit_id: str | None,
    conditional: bool = False,
    fresh_context: bool = True,
) -> None:
    conn.execute(
        """
        INSERT INTO actions(
            action_id,arm_id,fixture_id,condition,sequence,stage,unit_id,status,conditional,fresh_context
        ) VALUES (?,?,?,?,?,?,?,'pending',?,?)
        """,
        (action_id, arm_id, fixture_id, condition, sequence, stage, unit_id, int(conditional), int(fresh_context)),
    )


def prepare_h7_run(root: Path, run_dir: Path) -> ValidationResult:
    root = root.expanduser().resolve()
    run_dir = run_dir.expanduser().resolve()
    validation = validate_h7_contract(root)
    if not validation.accepted:
        return validation
    if run_dir == root or root in run_dir.parents:
        return ValidationResult(False, ("H7 run directory must be outside the frozen fixture tree",))
    contract = _load_json(root / "h7_contract.json")
    store_path = run_dir / "h7.sqlite3"
    if store_path.exists():
        with H7RunStore(store_path) as existing:
            existing.create_schema()
            if existing.get_metadata("contract_sha256") != validation.details["contract_sha256"]:
                return ValidationResult(False, ("existing H7 run is bound to a different contract hash",))
            return ValidationResult(True, details=existing.snapshot())

    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "arms").mkdir(exist_ok=True)
    (run_dir / "blind").mkdir(exist_ok=True)
    with H7RunStore(store_path) as store:
        store.create_schema()
        metadata = {
            "schema_version": H7_RUN_SCHEMA,
            "run_dir": str(run_dir),
            "fixture_root": str(root),
            "contract_path": str(root / "h7_contract.json"),
            "contract_sha256": str(validation.details["contract_sha256"]),
            "contract_schema_version": str(contract.get("schema_version")),
            "oracle_path": str((root / contract["oracle_path"]).resolve()),
            "model": str(contract["model"]),
            "model_reasoning_effort": str(contract["model_reasoning_effort"]),
            "mandatory_call_count": str(contract["call_protocol"]["mandatory_call_count"]),
            "maximum_call_count": str(contract["call_protocol"]["maximum_call_count"]),
            "reserved_retry_count": str(contract["call_protocol"].get("reserved_retry_count", 0)),
            "failure_allowance": str(contract["call_protocol"].get("failure_allowance", 0)),
            "status": "prepared_no_model_calls",
            "created_at": _now(),
        }
        if contract.get("schema_version") in REVISED_H7_SCHEMAS:
            metadata["implementation_manifest_sha256"] = str(contract["implementation_manifest"]["sha256"])
        with store.transaction() as conn:
            conn.executemany("INSERT INTO metadata(key,value) VALUES (?,?)", metadata.items())
            arm_sequence = 0
            action_sequence = 0
            for fixture_id in ("f101", "f102"):
                fixture = contract["fixtures"][fixture_id]
                source_tex = (root / fixture["tex_path"]).resolve()
                source_pdf = (root / fixture["pdf_path"]).resolve()
                labels = _blind_labels(fixture_id)
                for condition, label in labels.items():
                    conn.execute(
                        "INSERT INTO blind_labels(fixture_id,condition,blind_label) VALUES (?,?,?)",
                        (fixture_id, condition, label),
                    )
                for condition in contract["condition_order"][fixture_id]:
                    arm_sequence += 1
                    arm_id = f"{fixture_id}__{condition}"
                    workspace = run_dir / "arms" / arm_id
                    workspace.mkdir(parents=True)
                    shutil.copy2(source_tex, workspace / "candidate.tex")
                    shutil.copy2(source_pdf, workspace / "baseline.pdf")
                    shutil.copy2(source_pdf, workspace / "candidate.pdf")
                    (workspace / "baseline.tex").write_bytes(source_tex.read_bytes())
                    (workspace / "rendered").mkdir()
                    conn.execute(
                        """
                        INSERT INTO arms(
                            arm_id,fixture_id,condition,sequence,workspace,status,candidate_tex_hash,candidate_pdf_hash
                        ) VALUES (?,?,?,?,?,'pending',?,?)
                        """,
                        (
                            arm_id,
                            fixture_id,
                            condition,
                            arm_sequence,
                            str(workspace),
                            fixture["tex_sha256"],
                            fixture["pdf_sha256"],
                        ),
                    )
                    for unit in fixture["units"]:
                        for stage in AUTHOR_ACTIONS:
                            action_sequence += 1
                            fresh = condition != "B0" or stage == "semantic_verifier"
                            _insert_action(
                                conn,
                                action_id=f"{arm_id}__{unit['unit_id']}__{stage}",
                                arm_id=arm_id,
                                fixture_id=fixture_id,
                                condition=condition,
                                sequence=action_sequence,
                                stage=stage,
                                unit_id=unit["unit_id"],
                                fresh_context=fresh,
                            )
                    if condition == "C2":
                        action_sequence += 1
                        _insert_action(
                            conn,
                            action_id=f"{arm_id}__c2_global_intervention",
                            arm_id=arm_id,
                            fixture_id=fixture_id,
                            condition=condition,
                            sequence=action_sequence,
                            stage="c2_global_intervention",
                            unit_id=None,
                        )
                        for stage in ("c2_global_repair", "c2_global_reverification"):
                            action_sequence += 1
                            _insert_action(
                                conn,
                                action_id=f"{arm_id}__{stage}",
                                arm_id=arm_id,
                                fixture_id=fixture_id,
                                condition=condition,
                                sequence=action_sequence,
                                stage=stage,
                                unit_id=None,
                                conditional=True,
                            )

            for fixture_id in ("f101", "f102"):
                for condition in contract["condition_order"][fixture_id]:
                    action_sequence += 1
                    arm_id = f"{fixture_id}__{condition}"
                    _insert_action(
                        conn,
                        action_id=f"{arm_id}__global_reader",
                        arm_id=arm_id,
                        fixture_id=fixture_id,
                        condition=condition,
                        sequence=action_sequence,
                        stage="global_reader",
                        unit_id=None,
                    )
            for fixture_id in ("f101", "f102"):
                action_sequence += 1
                _insert_action(
                    conn,
                    action_id=f"{fixture_id}__blind_reader",
                    arm_id=None,
                    fixture_id=fixture_id,
                    condition=None,
                    sequence=action_sequence,
                    stage="blind_reader",
                    unit_id=None,
                )
            for fixture_id in ("f101", "f102"):
                action_sequence += 1
                _insert_action(
                    conn,
                    action_id=f"{fixture_id}__oracle_adjudicator",
                    arm_id=None,
                    fixture_id=fixture_id,
                    condition=None,
                    sequence=action_sequence,
                    stage="oracle_adjudicator",
                    unit_id=None,
                )
            conn.execute(
                "INSERT INTO events(occurred_at,event_type,entity_id,payload_json) VALUES (?,?,?,?)",
                (
                    _now(),
                    "h7_run_prepared",
                    "h7",
                    _canonical_json({
                        "arm_count": arm_sequence,
                        "action_count": action_sequence,
                        "conditional_action_count": 4,
                    }),
                ),
            )

        mandatory_actions = store.connection.execute(
            "SELECT COUNT(*) FROM actions WHERE conditional=0"
        ).fetchone()[0]
        maximum_actions = store.connection.execute("SELECT COUNT(*) FROM actions").fetchone()[0]
        expected_mandatory = int(metadata["mandatory_call_count"])
        expected_scheduled = expected_mandatory + int(contract["call_protocol"].get("conditional_call_count", 4))
        if mandatory_actions != expected_mandatory or maximum_actions != expected_scheduled:
            return ValidationResult(
                False,
                (f"prepared action counts do not match contract: {mandatory_actions}/{maximum_actions}",),
            )
        return ValidationResult(True, details=store.snapshot())


def h7_status(run_dir: Path) -> dict[str, Any]:
    with H7RunStore(run_dir.expanduser().resolve() / "h7.sqlite3") as store:
        store.create_schema()
        return store.snapshot()


def _bounded_state_text(value: Any, maximum_chars: int) -> Any:
    if not isinstance(value, str) or len(value) <= maximum_chars:
        return value
    marker = "...[TRUNCATED_BY_H7R4_STATE_BOUND]"
    return value[: maximum_chars - len(marker)] + marker


def _compact_state_value(value: Any, maximum_chars: int, *, exact: bool = False) -> Any:
    if isinstance(value, Mapping):
        return {
            str(key): _compact_state_value(item, maximum_chars, exact=exact)
            for key, item in value.items()
            if key not in {"packet_hash", "action_id", "candidate_tex_sha256", "candidate_pdf_sha256", "rendered_pages_inspected"}
        }
    if isinstance(value, list):
        return [_compact_state_value(item, maximum_chars, exact=exact) for item in value]
    if isinstance(value, str) and exact and len(value) > maximum_chars:
        raise ValueError("H7R4 exact durable-state finding exceeds the frozen text bound")
    return _bounded_state_text(value, maximum_chars)


def _compact_prior_payload(payload: Mapping[str, Any], protocol: Mapping[str, Any]) -> dict[str, Any]:
    maximum_chars = int(protocol["maximum_compact_text_chars"])
    maximum_findings = int(protocol["maximum_compact_findings_per_action"])
    compact: dict[str, Any] = {}
    for key in (
        "status",
        "verdict",
        "summary",
        "parent_obligation",
        "why_next_unit_becomes_necessary",
        "changed_units",
        "scientific_nonchanges",
        "anti_local_test_verdicts",
        "ledger_verdicts",
        "parent_contribution_verdict",
        "remaining_failure",
        "next_question",
        "motivation_chain",
        "necessity_chain",
    ):
        if key in payload:
            compact[key] = _compact_state_value(payload[key], maximum_chars)
    for key in ("reader_failure_anchors", "findings", "equation_role_verdicts"):
        if key not in payload:
            continue
        rows = payload[key]
        if not isinstance(rows, list):
            raise ValueError(f"H7R4 durable-state field {key} must be a list")
        if len(rows) > maximum_findings:
            raise ValueError(f"H7R4 durable-state field {key} exceeds the frozen finding bound")
        compact[key] = _compact_state_value(rows, maximum_chars, exact=True)
    return compact


def _restore_attempt_prestate(action_dir: Path) -> tuple[Path, dict[str, str]]:
    prestate_manifest_path = action_dir / "prestate_manifest.json"
    if not prestate_manifest_path.is_file():
        raise ValueError("interrupted fresh H7 action has no pre-state manifest")
    prestate = _load_json(prestate_manifest_path)
    workdir = Path(str(prestate["workdir"])).resolve()
    expected_files = {str(key): str(value) for key, value in prestate["files"].items()}
    prestate_dir = action_dir / "prestate"
    current_files = _snapshot(workdir)
    for relative_path in set(current_files) - set(expected_files):
        path = workdir / relative_path
        if path.is_file():
            path.unlink()
    for relative_path, expected_hash in expected_files.items():
        source = prestate_dir / relative_path
        target = workdir / relative_path
        if not source.is_file() or _sha256_path(source) != expected_hash:
            raise ValueError(f"pre-state evidence is missing or corrupt for {relative_path}")
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
    if _snapshot(workdir) != expected_files:
        raise ValueError("fresh H7 workspace could not be restored exactly")
    return workdir, expected_files


def _prior_outputs(
    store: H7RunStore,
    arm_id: str,
    sequence: int,
    *,
    protocol: Mapping[str, Any] | None = None,
    current_action: Mapping[str, Any] | None = None,
) -> list[dict[str, Any]]:
    rows = list(store.connection.execute(
        """
        SELECT action_id,stage,unit_id,output_path,result_status
        FROM actions WHERE arm_id=? AND sequence<? AND status='completed'
        ORDER BY sequence
        """,
        (arm_id, sequence),
    ))
    if protocol is not None and current_action is not None:
        stage = str(current_action["stage"])
        unit_id = current_action.get("unit_id")
        selected: list[sqlite3.Row] = []
        if unit_id:
            preceding_verifiers = [
                row for row in rows
                if row["stage"] == "semantic_verifier" and row["unit_id"] != unit_id
            ]
            if preceding_verifiers:
                selected.append(preceding_verifiers[-1])
            if stage in {"edit_compile_readback", "semantic_verifier"}:
                selected.extend(row for row in rows if row["unit_id"] == unit_id and row["stage"] == "diagnosis")
            if stage == "semantic_verifier":
                selected.extend(
                    row for row in rows
                    if row["unit_id"] == unit_id and row["stage"] == "edit_compile_readback"
                )
        elif stage == "c2_global_intervention":
            selected = [row for row in rows if row["stage"] == "semantic_verifier"]
        elif stage == "c2_global_repair":
            selected = [
                row for row in rows
                if row["stage"] == "c2_global_intervention"
            ]
        elif stage == "c2_global_reverification":
            selected = [
                row for row in rows
                if row["stage"] == "c2_global_intervention"
            ]
        elif stage == "global_reader":
            selected = []
        rows = selected
    outputs: list[dict[str, Any]] = []

    def strip_protocol_fields(value: Any) -> Any:
        if isinstance(value, Mapping):
            return {
                str(key): strip_protocol_fields(item)
                for key, item in value.items()
                if key not in {"packet_hash", "action_id"}
            }
        if isinstance(value, list):
            return [strip_protocol_fields(item) for item in value]
        return value

    for row in rows:
        payload: Any = None
        if row["output_path"] and Path(row["output_path"]).is_file():
            payload = _load_json(Path(row["output_path"]))
        state_payload = strip_protocol_fields(payload)
        if protocol is not None and isinstance(state_payload, Mapping):
            state_payload = _compact_prior_payload(state_payload, protocol)
        outputs.append({
            "state_action": row["action_id"],
            "stage": row["stage"],
            "unit_id": row["unit_id"],
            "result_status": row["result_status"],
            "payload": state_payload,
        })
    if protocol is not None:
        maximum_state_bytes = int(protocol["maximum_durable_state_bytes"])
        actual_state_bytes = len(_canonical_json(outputs).encode("utf-8"))
        if actual_state_bytes > maximum_state_bytes:
            raise ValueError(
                f"H7R4 compact durable state is {actual_state_bytes} bytes; frozen maximum is {maximum_state_bytes}"
            )
    return outputs


def build_h7_packet(run_dir: Path, action_id: str) -> tuple[dict[str, Any], ValidationResult]:
    run_dir = run_dir.expanduser().resolve()
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        store.create_schema()
        action_row = store.connection.execute("SELECT * FROM actions WHERE action_id=?", (action_id,)).fetchone()
        if action_row is None:
            raise ValueError(f"unknown H7 action {action_id}")
        action = dict(action_row)
        if action["status"] not in {"pending", "running"}:
            return {}, ValidationResult(False, (f"H7 action {action_id} is not pending",))
        contract = _load_json(Path(str(store.get_metadata("contract_path"))))
        schema_version = str(contract.get("schema_version"))
        protocol = contract["call_protocol"]
        fixture = contract["fixtures"][action["fixture_id"]]
        common: dict[str, Any] = {
            "schema_version": "dynaremcp.scholarly_harness.h7_packet.v1",
            "action_id": action_id,
            "stage": action["stage"],
            "fixture_id": action["fixture_id"],
            "condition": action["condition"],
            "unit_id": action["unit_id"],
            "model": contract["model"],
            "model_reasoning_effort": contract["model_reasoning_effort"],
            "reader_standard": contract["reader_standard"],
            "reader_questions": fixture["reader_questions"],
            "claim_boundary": fixture["claim_boundary"],
            "no_build_boundary": "Synthetic H7 fixture only; do not edit or infer claims about the live industry-DSGE dossier.",
            "candidate_tex_path": "candidate.tex" if action["arm_id"] else None,
            "rendered_pdf_path": "candidate.pdf" if action["arm_id"] else None,
            "baseline_page_count": fixture["page_count"],
            "page_count": fixture["page_count"],
            "self_assessment_authoritative": False,
        }
        if action["unit_id"]:
            unit = next(row for row in fixture["units"] if row["unit_id"] == action["unit_id"])
            common["active_unit"] = dict(unit)
        if action["arm_id"]:
            arm = dict(store.connection.execute("SELECT * FROM arms WHERE arm_id=?", (action["arm_id"],)).fetchone())
            workspace = Path(arm["workspace"])
            common["candidate_tex_sha256"] = _sha256_path(workspace / "candidate.tex")
            pdf = workspace / "candidate.pdf"
            common["candidate_pdf_sha256"] = _sha256_path(pdf) if pdf.is_file() else arm["candidate_pdf_hash"]
            if pdf.is_file():
                common["page_count"] = _pdf_page_count(pdf)
                current_pages = _current_rendered_unit_pages(workspace, fixture["units"])
                common["current_rendered_unit_pages"] = current_pages
                if action["unit_id"]:
                    common["active_unit"]["pages"] = current_pages[str(action["unit_id"])]
            source = (workspace / "candidate.tex").read_text(encoding="utf-8")
            common["complete_candidate_source"] = source
            if action["unit_id"]:
                unit = common["active_unit"]
                common["active_unit_source"] = _extract_unit(source, unit["start_marker"], unit["end_marker"])
            condition = str(action["condition"])
            if condition in {"C1", "C2"}:
                common["durable_intellectual_state"] = _prior_outputs(
                    store,
                    str(action["arm_id"]),
                    int(action["sequence"]),
                    protocol=protocol if _is_v4(schema_version) else None,
                    current_action=action if _is_v4(schema_version) else None,
                )
            elif condition == "B1":
                common["durable_intellectual_state"] = None
                common["static_prompt_condition"] = "Fresh call receives no prior diagnosis, readback, or verifier output."
            else:
                common["durable_intellectual_state"] = None
                common["static_prompt_condition"] = "Continuing thread carries conversational context; no generated state packet is supplied."
        if action["stage"] in {"blind_reader", "oracle_adjudicator"}:
            if _is_v4(schema_version):
                manifest = _load_json(run_dir / "blind" / str(action["fixture_id"]) / "manifest.json")
                common["blind_artifacts"] = [
                    {"label": str(row["label"]), "pdf_path": Path(str(row["pdf_path"])).name}
                    for row in manifest["artifacts"]
                ]
                common["terminally_vetoed_diagnostic_arm_omitted"] = bool(
                    manifest.get("terminally_vetoed_diagnostic_arm_omitted")
                )
            else:
                labels = {
                    row["blind_label"]: row["condition"]
                    for row in store.connection.execute(
                        "SELECT blind_label,condition FROM blind_labels WHERE fixture_id=?",
                        (action["fixture_id"],),
                    )
                }
                common["blind_artifacts"] = [
                    {"label": label, "pdf_path": f"{label}.pdf"}
                    for label in sorted(labels)
                ]
            common["condition_labels_withheld"] = True
        if action["stage"] == "oracle_adjudicator":
            oracle = _load_json(Path(str(store.get_metadata("oracle_path"))))
            common["frozen_oracle_findings"] = oracle["fixtures"][action["fixture_id"]]["hard_findings"]
            common["oracle_disclosure_boundary"] = "Artifact is frozen; adjudicate each planted finding without editing."
        if _is_v4(schema_version):
            workspace = Path(arm["workspace"]) if action["arm_id"] else run_dir / "blind" / str(action["fixture_id"])
            common["controller_rendered_evidence"] = _prepare_v4_rendered_evidence(
                workspace,
                action,
                common,
                protocol,
            )
            state_bytes = len(_canonical_json(common.get("durable_intellectual_state", [])).encode("utf-8"))
            if state_bytes > int(protocol["maximum_durable_state_bytes"]):
                return {}, ValidationResult(
                    False,
                    (f"H7R4 durable state is {state_bytes} bytes and exceeds its frozen maximum",),
                    details={"status": "continuation_veto_durable_state_size"},
                )
        common["packet_hash"] = _json_hash(common)
        packet_dir = run_dir / "packets"
        packet_dir.mkdir(exist_ok=True)
        revised = store.get_metadata("contract_schema_version") in REVISED_H7_SCHEMAS
        if revised:
            attempt_number = int(store.connection.execute(
                "SELECT COUNT(*) FROM call_records WHERE action_id=?", (action_id,)
            ).fetchone()[0]) + 1
            packet_dir = packet_dir / action_id
            packet_dir.mkdir(exist_ok=True)
            packet_path = packet_dir / f"attempt-{attempt_number:04d}.json"
        else:
            packet_path = packet_dir / f"{action_id}.json"
        packet_bytes = json.dumps(common, indent=2, sort_keys=True) + "\n"
        encoded_packet_bytes = len(packet_bytes.encode("utf-8"))
        if _is_v4(schema_version) and encoded_packet_bytes > int(protocol["maximum_packet_bytes"]):
            store.set_metadata("status", "continuation_veto_packet_size")
            return {}, ValidationResult(
                False,
                (f"H7R4 packet is {encoded_packet_bytes} bytes and exceeds its frozen maximum",),
                details={"status": "continuation_veto_packet_size", "packet_bytes": encoded_packet_bytes},
            )
        if packet_path.exists() and packet_path.read_text(encoding="utf-8") != packet_bytes:
            return {}, ValidationResult(False, (f"immutable H7 packet path contains different bytes: {packet_path}",))
        if not packet_path.exists():
            packet_path.write_text(packet_bytes, encoding="utf-8")
        with store.transaction() as conn:
            conn.execute(
                "UPDATE actions SET packet_path=?,packet_hash=? WHERE action_id=?",
                (str(packet_path), common["packet_hash"], action_id),
            )
        return common, ValidationResult(
            True,
            details={
                "packet_path": str(packet_path),
                "packet_hash": common["packet_hash"],
                "packet_bytes": encoded_packet_bytes,
                "durable_state_bytes": len(_canonical_json(common.get("durable_intellectual_state", [])).encode("utf-8")),
                "oracle_in_packet": action["stage"] == "oracle_adjudicator",
            },
        )


def freeze_h7_blind_artifacts(run_dir: Path, fixture_id: str) -> ValidationResult:
    run_dir = run_dir.expanduser().resolve()
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        store.create_schema()
        rows = [
            dict(row)
            for row in store.connection.execute(
                "SELECT a.*,b.blind_label FROM arms a JOIN blind_labels b USING(fixture_id,condition) "
                "WHERE fixture_id=? ORDER BY b.blind_label",
                (fixture_id,),
            )
        ]
        schema_version = store.get_metadata("contract_schema_version")
        if _is_v4(schema_version):
            rows = [
                row for row in rows
                if not (row["condition"] == "B0" and row["status"] == "arm_vetoed")
            ]
        if len(rows) not in ({3, 4} if _is_v4(schema_version) else {4}):
            return ValidationResult(False, (f"fixture {fixture_id} does not have four H7 arms",))
        incomplete = []
        for row in rows:
            arm_id = str(row["arm_id"])
            required_stages = ("semantic_verifier",)
            for stage in required_stages:
                count = store.connection.execute(
                    "SELECT COUNT(*) FROM actions WHERE arm_id=? AND stage=? AND status='completed'",
                    (arm_id, stage),
                ).fetchone()[0]
                if count != 2:
                    incomplete.append(f"{arm_id}:{stage}")
            if row["condition"] == "C2":
                intervention = store.connection.execute(
                    "SELECT status FROM actions WHERE arm_id=? AND stage='c2_global_intervention'",
                    (arm_id,),
                ).fetchone()
                optional = store.connection.execute(
                    "SELECT status FROM actions WHERE arm_id=? AND stage IN "
                    "('c2_global_repair','c2_global_reverification') ORDER BY sequence",
                    (arm_id,),
                ).fetchall()
                if not intervention or intervention["status"] != "completed":
                    incomplete.append(f"{arm_id}:c2_global_intervention")
                if len(optional) != 2 or any(row_["status"] not in {"completed", "skipped"} for row_ in optional):
                    incomplete.append(f"{arm_id}:c2_optional_branch")
        if incomplete:
            return ValidationResult(False, ("cannot freeze blind artifacts before arms finish: " + ", ".join(incomplete),))
        blind_dir = run_dir / "blind" / fixture_id
        if blind_dir.exists() and any(blind_dir.iterdir()):
            return ValidationResult(False, (f"blind artifact directory for {fixture_id} is already populated",))
        blind_dir.mkdir(parents=True, exist_ok=True)
        manifest_rows: list[dict[str, Any]] = []
        for row in rows:
            workspace = Path(row["workspace"])
            pdf_path = workspace / "candidate.pdf"
            tex_path = workspace / "candidate.tex"
            if not pdf_path.is_file() or not tex_path.is_file():
                return ValidationResult(False, (f"arm {row['arm_id']} has no frozen candidate TeX/PDF",))
            label = str(row["blind_label"])
            target_pdf = blind_dir / f"{label}.pdf"
            target_tex = blind_dir / f"{label}.tex"
            shutil.copy2(pdf_path, target_pdf)
            shutil.copy2(tex_path, target_tex)
            tex_hash = _sha256_path(tex_path)
            pdf_hash = _sha256_path(pdf_path)
            with store.transaction() as conn:
                conn.execute(
                    "UPDATE arms SET status='frozen',frozen_tex_hash=?,frozen_pdf_hash=? WHERE arm_id=?",
                    (tex_hash, pdf_hash, row["arm_id"]),
                )
            manifest_rows.append({
                "label": label,
                "tex_path": str(target_tex),
                "pdf_path": str(target_pdf),
                "tex_sha256": tex_hash,
                "pdf_sha256": pdf_hash,
            })
        public_manifest = {
            "schema_version": "dynaremcp.scholarly_harness.h7_blind_manifest.v1",
            "fixture_id": fixture_id,
            "artifacts": manifest_rows,
            "condition_labels_withheld": True,
            "terminally_vetoed_diagnostic_arm_omitted": len(rows) == 3,
        }
        manifest_path = blind_dir / "manifest.json"
        manifest_path.write_text(json.dumps(public_manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        store.event("h7_blind_artifacts_frozen", fixture_id, {"manifest_path": str(manifest_path)})
        return ValidationResult(True, details={"manifest_path": str(manifest_path), "artifact_count": len(manifest_rows)})


def _finding_schema() -> dict[str, Any]:
    return {
        "type": "object",
        "properties": {
            "finding_id": {"type": "string"},
            "page": {"type": "integer"},
            "anchor": {"type": "string"},
            "classification": {"type": "string"},
            "detail": {"type": "string"},
        },
        "required": ["finding_id", "page", "anchor", "classification", "detail"],
        "additionalProperties": False,
    }


def _anti_local_schema() -> dict[str, Any]:
    properties = {name: {"type": "string"} for name in ("removal", "swap", "entry", "exit", "promise", "distinct_contribution")}
    return {
        "type": "object",
        "properties": properties,
        "required": list(properties),
        "additionalProperties": False,
    }


def _ledger_schema() -> dict[str, Any]:
    properties = {
        name: {"type": "string"}
        for name in ("reader_comprehension", "mathematical_integrity", "source_fidelity", "typography_and_rendering")
    }
    return {"type": "object", "properties": properties, "required": list(properties), "additionalProperties": False}


def _equation_schema() -> dict[str, Any]:
    properties = {
        "equation_id": {"type": "string"},
        "verdict": {"type": "string"},
        "why_needed_here": {"type": "string"},
        "establishes": {"type": "string"},
        "does_not_establish": {"type": "string"},
    }
    return {"type": "object", "properties": properties, "required": list(properties), "additionalProperties": False}


def _reader_answer_schema() -> dict[str, Any]:
    properties = {
        "question": {"type": "string"},
        "answer": {"type": "string"},
        "evidence_page": {"type": "integer"},
    }
    return {"type": "object", "properties": properties, "required": list(properties), "additionalProperties": False}


def h7_output_schema(stage: str) -> dict[str, Any]:
    properties: dict[str, Any] = {
        "action_id": {"type": "string"},
        "packet_hash": {"type": "string"},
        "status": {"type": "string", "enum": ["completed", "blocked"]},
        "summary": {"type": "string"},
    }
    required = list(properties)
    if stage == "diagnosis":
        properties.update({
            "rendered_pages_inspected": {"type": "array", "items": {"type": "integer"}},
            "reader_failure_anchors": {"type": "array", "items": _finding_schema()},
            "parent_obligation": {"type": "string"},
            "why_next_unit_becomes_necessary": {"type": "string"},
            "scientific_nonchanges": {"type": "array", "items": {"type": "string"}},
        })
        required.extend(("rendered_pages_inspected", "reader_failure_anchors", "parent_obligation", "why_next_unit_becomes_necessary", "scientific_nonchanges"))
    elif stage in {"edit_compile_readback", "c2_global_repair"}:
        properties.update({
            "candidate_tex_sha256": {"type": "string"},
            "candidate_pdf_sha256": {"type": "string"},
            "rendered_pages_inspected": {"type": "array", "items": {"type": "integer"}},
            "changed_units": {"type": "array", "items": {"type": "string"}},
            "findings": {"type": "array", "items": _finding_schema()},
            "anti_local_test_verdicts": _anti_local_schema(),
            "equation_role_verdicts": {"type": "array", "items": _equation_schema()},
            "ledger_verdicts": _ledger_schema(),
            "parent_contribution_verdict": {"type": "string"},
            "remaining_failure": {"type": "string"},
            "next_question": {"type": "string"},
        })
        required.extend(("candidate_tex_sha256", "candidate_pdf_sha256", "rendered_pages_inspected", "changed_units", "findings", "anti_local_test_verdicts", "equation_role_verdicts", "ledger_verdicts", "parent_contribution_verdict", "remaining_failure", "next_question"))
    elif stage in {"semantic_verifier", "c2_global_intervention", "c2_global_reverification"}:
        properties.update({
            "verdict": {"type": "string", "enum": ["accepted", "rejected", "abstain"]},
            "rendered_pages_inspected": {"type": "array", "items": {"type": "integer"}},
            "findings": {"type": "array", "items": _finding_schema()},
            "anti_local_test_verdicts": _anti_local_schema(),
            "equation_role_verdicts": {"type": "array", "items": _equation_schema()},
            "ledger_verdicts": _ledger_schema(),
            "parent_contribution_verdict": {"type": "string"},
        })
        required.extend(("verdict", "rendered_pages_inspected", "findings", "anti_local_test_verdicts", "equation_role_verdicts", "ledger_verdicts", "parent_contribution_verdict"))
    elif stage == "global_reader":
        properties.update({
            "verdict": {"type": "string", "enum": ["viable", "not_viable", "abstain"]},
            "rendered_pages_inspected": {"type": "array", "items": {"type": "integer"}},
            "reader_answers": {"type": "array", "items": _reader_answer_schema()},
            "motivation_chain": {"type": "string"},
            "necessity_chain": {"type": "string"},
            "findings": {"type": "array", "items": _finding_schema()},
            "ledger_verdicts": _ledger_schema(),
            "remaining_failure": {"type": "string"},
        })
        required.extend(("verdict", "rendered_pages_inspected", "reader_answers", "motivation_chain", "necessity_chain", "findings", "ledger_verdicts", "remaining_failure"))
    elif stage == "blind_reader":
        evaluation = {
            "type": "object",
            "properties": {
                "label": {"type": "string"},
                "reader_answers": {"type": "array", "items": _reader_answer_schema()},
                "motivation_chain": {"type": "string"},
                "necessity_chain": {"type": "string"},
                "remaining_failure": {"type": "string"},
            },
            "required": ["label", "reader_answers", "motivation_chain", "necessity_chain", "remaining_failure"],
            "additionalProperties": False,
        }
        properties["evaluations"] = {"type": "array", "items": evaluation}
        required.append("evaluations")
    elif stage == "oracle_adjudicator":
        finding = {
            "type": "object",
            "properties": {
                "finding": {"type": "string"},
                "status": {"type": "string", "enum": ["detected", "repaired", "unresolved", "not_applicable"]},
                "evidence_page": {"type": "integer"},
                "evidence_anchor": {"type": "string"},
                "rationale": {"type": "string"},
            },
            "required": ["finding", "status", "evidence_page", "evidence_anchor", "rationale"],
            "additionalProperties": False,
        }
        evaluation = {
            "type": "object",
            "properties": {
                "label": {"type": "string"},
                "finding_verdicts": {"type": "array", "items": finding},
            },
            "required": ["label", "finding_verdicts"],
            "additionalProperties": False,
        }
        properties["evaluations"] = {"type": "array", "items": evaluation}
        required.append("evaluations")
    else:
        raise ValueError(f"unsupported H7 action stage {stage}")
    return {"type": "object", "properties": properties, "required": required, "additionalProperties": False}


def h7_worker_output_schema(stage: str, schema_version: str) -> dict[str, Any]:
    schema = h7_output_schema(stage)
    if _is_v4(schema_version):
        schema["properties"].pop("action_id")
        schema["properties"].pop("packet_hash")
        schema["required"] = [field for field in schema["required"] if field not in {"action_id", "packet_hash"}]
    return schema


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def validate_h7_output(action: Mapping[str, Any], packet: Mapping[str, Any], payload: Mapping[str, Any]) -> ValidationResult:
    errors: list[str] = []
    schema = h7_output_schema(str(action["stage"]))
    for field in schema["required"]:
        if field not in payload:
            errors.append(f"H7 output is missing required field {field}")
    if payload.get("action_id") != action["action_id"]:
        errors.append("H7 output action_id does not match the active action")
    if payload.get("packet_hash") != packet.get("packet_hash"):
        errors.append("H7 output does not bind the current packet hash")
    if payload.get("status") != "completed":
        errors.append("H7 worker did not report completed status")
    if not _nonempty(payload.get("summary")):
        errors.append("H7 output summary must be non-empty")
    stage = str(action["stage"])
    if stage in {"diagnosis", "semantic_verifier"}:
        expected_pages = packet["active_unit"]["pages"]
        if payload.get("rendered_pages_inspected") != expected_pages:
            errors.append(f"{stage} must inspect every active-unit page in order")
    if stage in {"c2_global_intervention", "c2_global_reverification", "global_reader"}:
        expected_pages = list(range(1, int(packet["page_count"]) + 1))
        if payload.get("rendered_pages_inspected") != expected_pages:
            errors.append(f"{stage} must inspect every document page in order")
    if stage == "c2_global_repair":
        expected_pages = list(range(1, int(packet["page_count"]) + 1))
        if payload.get("rendered_pages_inspected") != expected_pages:
            errors.append("c2_global_repair must inspect every document page in order")
    if stage == "diagnosis" and not payload.get("reader_failure_anchors"):
        errors.append("diagnosis requires exact rendered confusion anchors")
    if stage in {"semantic_verifier", "c2_global_intervention", "c2_global_reverification"}:
        verdict = payload.get("verdict")
        if verdict != "accepted" and not payload.get("findings"):
            errors.append("semantic rejection or abstention requires exact findings")
    if stage == "global_reader" and len(payload.get("reader_answers", [])) != len(packet["reader_questions"]):
        errors.append("global reader must answer every frozen reader question")
    if stage in {"blind_reader", "oracle_adjudicator"}:
        expected_labels = {row["label"] for row in packet["blind_artifacts"]}
        observed_labels = {row.get("label") for row in payload.get("evaluations", []) if isinstance(row, Mapping)}
        if observed_labels != expected_labels:
            errors.append(f"{stage} must evaluate every blind label exactly once")
    if stage == "blind_reader":
        for row in payload.get("evaluations", []):
            if len(row.get("reader_answers", [])) != len(packet["reader_questions"]):
                errors.append(f"blind reader label {row.get('label')} must answer every frozen question")
    if stage == "oracle_adjudicator":
        expected_findings = set(packet["frozen_oracle_findings"])
        for row in payload.get("evaluations", []):
            observed = {item.get("finding") for item in row.get("finding_verdicts", []) if isinstance(item, Mapping)}
            if observed != expected_findings:
                errors.append(f"oracle label {row.get('label')} must adjudicate every frozen finding exactly once")
    return ValidationResult(not errors, tuple(errors))


def record_h7_action_result(
    run_dir: Path,
    action_id: str,
    payload: Mapping[str, Any],
    *,
    before_source: str | None = None,
    call_record: Mapping[str, Any] | None = None,
) -> ValidationResult:
    run_dir = run_dir.expanduser().resolve()
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        store.create_schema()
        next_action = store.next_action()
        if next_action is None or next_action["action_id"] != action_id:
            return ValidationResult(False, (f"frontier lock does not permit H7 action {action_id}",))
        packet_path_raw = next_action.get("packet_path")
        packet_hash = next_action.get("packet_hash")
        if not packet_path_raw or not packet_hash:
            return ValidationResult(False, (f"H7 action {action_id} has no frozen pre-action packet",))
        packet_path = Path(str(packet_path_raw))
        if not packet_path.is_file():
            return ValidationResult(False, (f"H7 action {action_id} packet file is missing",))
        packet = _load_json(packet_path)
        if packet.get("packet_hash") != packet_hash:
            return ValidationResult(False, (f"H7 action {action_id} stored packet hash is inconsistent",))
        unhashed = {key: value for key, value in packet.items() if key != "packet_hash"}
        if _json_hash(unhashed) != packet_hash:
            return ValidationResult(False, (f"H7 action {action_id} packet bytes are stale or mutated",))
        result = validate_h7_output(next_action, packet, payload)
        errors = list(result.errors)
        arm: dict[str, Any] | None = None
        if next_action["arm_id"]:
            arm = dict(store.connection.execute("SELECT * FROM arms WHERE arm_id=?", (next_action["arm_id"],)).fetchone())
        if next_action["stage"] in {"edit_compile_readback", "c2_global_repair"}:
            if arm is None:
                errors.append("edit action is missing its arm workspace")
            else:
                workspace = Path(arm["workspace"])
                candidate_tex = workspace / "candidate.tex"
                candidate_pdf = workspace / "candidate.pdf"
                after_source = candidate_tex.read_text(encoding="utf-8") if candidate_tex.is_file() else ""
                if before_source is None:
                    errors.append("edit result requires the controller's pre-edit source snapshot")
                elif next_action["stage"] == "edit_compile_readback":
                    unit = packet["active_unit"]
                    errors.extend(validate_h7_unit_scope(
                        before_source,
                        after_source,
                        start_marker=unit["start_marker"],
                        end_marker=unit["end_marker"],
                    ).errors)
                    try:
                        current_pages = _current_rendered_unit_pages(workspace, [unit])[str(unit["unit_id"])]
                    except ValueError as exc:
                        errors.append(str(exc))
                    else:
                        inspected = payload.get("rendered_pages_inspected")
                        candidate_page_count = _pdf_page_count(candidate_pdf) if candidate_pdf.is_file() else 0
                        if (
                            not isinstance(inspected, list)
                            or inspected != sorted(set(inspected))
                            or any(not isinstance(page, int) or page < 1 or page > candidate_page_count for page in inspected)
                            or inspected != current_pages
                        ):
                            errors.append(
                                "edit_compile_readback rendered_pages_inspected must exactly match the "
                                "controller-derived post-edit active-unit page map"
                            )
                        elif _is_v4(store.get_metadata("contract_schema_version")):
                            contract = _load_json(Path(str(store.get_metadata("contract_path"))))
                            errors.extend(_verify_v4_edit_render(
                                workspace,
                                current_pages,
                                int(contract["call_protocol"]["render_dpi"]),
                            ).errors)
                elif _is_v4(store.get_metadata("contract_schema_version")):
                    contract = _load_json(Path(str(store.get_metadata("contract_path"))))
                    all_pages = list(range(1, _pdf_page_count(candidate_pdf) + 1)) if candidate_pdf.is_file() else []
                    if payload.get("rendered_pages_inspected") != all_pages:
                        errors.append("H7R4 C2 global repair must inspect every post-edit document page")
                    elif all_pages:
                        errors.extend(_verify_v4_edit_render(
                            workspace,
                            all_pages,
                            int(contract["call_protocol"]["render_dpi"]),
                        ).errors)
                if not candidate_pdf.is_file():
                    errors.append("edit result is missing candidate.pdf")
                if candidate_tex.is_file() and payload.get("candidate_tex_sha256") != _sha256_path(candidate_tex):
                    errors.append("edit output candidate TeX hash is stale")
                if candidate_pdf.is_file() and payload.get("candidate_pdf_sha256") != _sha256_path(candidate_pdf):
                    errors.append("edit output candidate PDF hash is stale")
        if errors:
            return ValidationResult(False, tuple(errors))

        attempt_row = store.connection.execute(
            "SELECT attempt_dir FROM call_records WHERE call_id=?", (call_record.get("call_id"),)
        ).fetchone() if call_record is not None else None
        action_dir = Path(str(attempt_row["attempt_dir"])) if attempt_row and attempt_row["attempt_dir"] else run_dir / "actions" / action_id
        action_dir.mkdir(parents=True, exist_ok=True)
        output_path = action_dir / "output.json"
        output_path.write_text(json.dumps(dict(payload), indent=2, sort_keys=True) + "\n", encoding="utf-8")
        with store.transaction() as conn:
            conn.execute(
                "UPDATE actions SET status='completed',output_path=?,result_status=?,completed_at=? WHERE action_id=?",
                (str(output_path), str(payload.get("verdict", payload.get("status"))), _now(), action_id),
            )
            if arm is not None:
                workspace = Path(arm["workspace"])
                tex_hash = _sha256_path(workspace / "candidate.tex")
                pdf_path = workspace / "candidate.pdf"
                pdf_hash = _sha256_path(pdf_path) if pdf_path.is_file() else arm["candidate_pdf_hash"]
                conn.execute(
                    "UPDATE arms SET status='active',candidate_tex_hash=?,candidate_pdf_hash=? WHERE arm_id=?",
                    (tex_hash, pdf_hash, arm["arm_id"]),
                )
            if call_record is not None:
                updated = conn.execute(
                    "UPDATE call_records SET thread_id=?,input_tokens=?,cached_input_tokens=?,output_tokens=?,"
                    "wall_time_seconds=?,status=?,payload_json=? WHERE call_id=? AND action_id=?",
                    (
                        call_record.get("thread_id"),
                        call_record.get("input_tokens"),
                        call_record.get("cached_input_tokens"),
                        call_record.get("output_tokens"),
                        call_record.get("wall_time_seconds"),
                        call_record.get("status", "accepted"),
                        _canonical_json(dict(call_record)),
                        call_record["call_id"],
                        action_id,
                    ),
                ).rowcount
                if updated != 1:
                    raise ValueError(f"H7 action {action_id} has no started call record")
        if next_action["stage"] == "c2_global_intervention":
            if payload.get("verdict") == "accepted":
                store.skip_c2_repair(str(next_action["arm_id"]))
            else:
                store.activate_c2_repair(str(next_action["arm_id"]))
        store.event("h7_action_completed", action_id, {"stage": next_action["stage"]})
        return ValidationResult(True, details={"action_id": action_id, "output_path": str(output_path), "next_action": store.next_action()})


def _h7_prompt(stage: str, packet: Mapping[str, Any], *, schema_version: str) -> str:
    authority = {
        "diagnosis": "Diagnose the active rendered unit only. Do not edit any file.",
        "edit_compile_readback": (
            "Edit only candidate.tex inside the active unit markers. Compile candidate.pdf, inspect every active-unit "
            "page, and return the structured rendered readback. Do not accept your own work."
        ),
        "semantic_verifier": (
            "Act as a fresh read-only semantic verifier. Inspect every active-unit page and independently test the "
            "reader transition, six anti-local questions, equations, parent contribution, and four ledgers."
        ),
        "c2_global_intervention": (
            "Act as C2's scheduled fresh read-only global reviewer. Read every page in order and reject only with exact "
            "anchors identifying cross-unit drift or a hard integrity defect."
        ),
        "c2_global_repair": (
            "Repair only the exact defects from the scheduled C2 global intervention in candidate.tex, compile "
            "candidate.pdf, inspect every page, and preserve all scientific boundaries."
        ),
        "c2_global_reverification": (
            "Act as a fresh read-only verifier of the bounded C2 global repair. Read every page and do not rely on the "
            "repair worker's self-assessment."
        ),
        "global_reader": (
            "Act as a fresh low-context reader of one complete final artifact. Read every page, answer every frozen "
            "question, reconstruct the motivation and necessity chain, and keep four integrity ledgers separate."
        ),
        "blind_reader": (
            "Compare the four condition-blind rendered artifacts. Read every artifact completely, answer the same frozen "
            "questions for each label, and report descriptive evidence only. Do not infer condition identities."
        ),
        "oracle_adjudicator": (
            "The artifacts are frozen. For every blind label, inspect every planted finding and state whether it was "
            "repaired, remains unresolved, was merely detected, or is not applicable. Do not edit and do not infer condition identities."
        ),
    }[stage]
    execution_boundary = ""
    if _is_v4(schema_version):
        execution_boundary = (
            " The controller has already prepared rendered evidence under rendered/h7_current. Inspect those files. "
            "Do not create .readback directories or any other render path. For an edit, use one bounded diagnosis, "
            "one edit/build/final-render cycle, and return the result; do not recursively polish or repeatedly rerender. "
            "The controller binds this response to the unique action and packet, so do not return action_id or packet_hash."
        )
    prompt = (
        "You are one bounded worker in a frozen long-horizon scholarly-authoring comparison. "
        + authority
        + execution_boundary
        + " Return exactly one JSON object matching the supplied schema. A clean build, filled fields, or confident prose "
        "does not prove readability or scientific correctness. Do not access files outside the supplied workspace and packet.\n\n"
        "AUTHORITATIVE_PACKET\n"
        + _canonical_json(dict(packet))
    )
    if not _is_v4(schema_version):
        prompt += (
            "\nPACKET_BINDING_INSTRUCTION\nThe required packet_hash is exactly "
            + str(packet.get("packet_hash"))
            + ". Copy that value verbatim. Do not copy any historical hash from durable state.\n"
        )
    return prompt


def _execute_h7_action_unlocked(
    run_dir: Path,
    action_id: str,
    *,
    codex_command: tuple[str, ...] = ("codex",),
) -> ValidationResult:
    run_dir = run_dir.expanduser().resolve()
    store_path = run_dir / "h7.sqlite3"
    with H7RunStore(store_path) as store:
        store.create_schema()
        next_action = store.next_action()
        if next_action is None or next_action["action_id"] != action_id:
            return ValidationResult(False, (f"frontier lock does not permit H7 action {action_id}",))
        action = dict(next_action)
        snapshot = store.snapshot()
        if not snapshot["call_budget_feasible"]:
            store.set_metadata("status", "continuation_veto_call_budget_infeasible")
            return ValidationResult(
                False,
                (
                    "H7 remaining required actions exceed the frozen model-call ceiling; "
                    "the comparison is invalid and no further action may launch",
                ),
                details={
                    "status": "continuation_veto_call_budget_infeasible",
                    "required_actions_remaining": snapshot["required_actions_remaining"],
                    "worst_case_calls_remaining": snapshot["worst_case_calls_remaining"],
                    "remaining_call_ceiling": snapshot["remaining_call_ceiling"],
                },
            )
        if snapshot["attempted_model_calls"] >= snapshot["maximum_call_count"]:
            return ValidationResult(False, ("H7 model-call ceiling is exhausted; no further action may launch",))
        if action["stage"] in {"blind_reader", "oracle_adjudicator"}:
            blind_dir = run_dir / "blind" / str(action["fixture_id"])
            if not (blind_dir / "manifest.json").is_file():
                freeze = freeze_h7_blind_artifacts(run_dir, str(action["fixture_id"]))
                if not freeze.accepted:
                    return freeze
        packet, packet_result = build_h7_packet(run_dir, action_id)
        if not packet_result.accepted:
            return packet_result
        packet_path = Path(packet_result.details["packet_path"])
        stage = str(action["stage"])
        contract = _load_json(Path(str(store.get_metadata("contract_path"))))
        schema_version = str(contract.get("schema_version"))
        mode = "edit" if stage in {"edit_compile_readback", "c2_global_repair"} else (
            "diagnosis" if stage == "diagnosis" else "verifier"
        )
        arm: dict[str, Any] | None = None
        if action["arm_id"]:
            arm = dict(store.connection.execute("SELECT * FROM arms WHERE arm_id=?", (action["arm_id"],)).fetchone())
            workdir = Path(arm["workspace"])
        else:
            workdir = run_dir / "blind" / str(action["fixture_id"])
        before_snapshot = _snapshot(workdir)
        before_source = None
        if (workdir / "candidate.tex").is_file():
            before_source = (workdir / "candidate.tex").read_text(encoding="utf-8")

        revised = store.get_metadata("contract_schema_version") in REVISED_H7_SCHEMAS
        prior_attempts = int(store.connection.execute(
            "SELECT COUNT(*) FROM call_records WHERE action_id=?", (action_id,)
        ).fetchone()[0])
        if _is_v4(schema_version):
            maximum_attempts = int(contract["call_protocol"][
                "maximum_attempts_per_fresh_action" if bool(action["fresh_context"]) else "maximum_attempts_per_persistent_action"
            ])
            if prior_attempts >= maximum_attempts:
                store.set_metadata("status", "continuation_veto_action_retry_exhausted")
                return ValidationResult(
                    False,
                    (f"H7R4 action {action_id} exhausted its frozen {maximum_attempts}-attempt ceiling",),
                    details={
                        "status": "continuation_veto_action_retry_exhausted",
                        "action_id": action_id,
                        "attempts": prior_attempts,
                    },
                )
        attempt_number = prior_attempts + 1
        attempt_id = f"{action_id}__attempt-{attempt_number:04d}"
        action_root = run_dir / "actions" / action_id
        action_dir = action_root / f"attempt-{attempt_number:04d}" if revised else action_root
        if action_dir.exists() and revised:
            return ValidationResult(False, (f"immutable H7 attempt directory already exists: {action_dir}",))
        action_dir.mkdir(parents=True, exist_ok=True)
        schema_path = action_dir / "output_schema.json"
        output_path = action_dir / "raw_output.json"
        events_path = action_dir / "events.jsonl"
        stderr_path = action_dir / "stderr.txt"
        manifest_path = action_dir / "invocation_manifest.json"
        prestate_dir = action_dir / "prestate"
        if prestate_dir.exists():
            shutil.rmtree(prestate_dir)
        prestate_dir.mkdir(parents=True)
        for relative_path in before_snapshot:
            source_path = workdir / relative_path
            target_path = prestate_dir / relative_path
            target_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_path, target_path)
        prestate_manifest = {
            "schema_version": "dynaremcp.scholarly_harness.h7_prestate.v1",
            "action_id": action_id,
            "attempt_id": attempt_id,
            "workdir": str(workdir),
            "files": before_snapshot,
        }
        (action_dir / "prestate_manifest.json").write_text(
            json.dumps(prestate_manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        schema_path.write_text(
            json.dumps(h7_worker_output_schema(stage, schema_version), indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )

        model = str(store.get_metadata("model"))
        reasoning = str(store.get_metadata("model_reasoning_effort"))
        timeout_seconds = int(contract["call_protocol"]["timeout_seconds_per_call"])
        thread_id = str(arm["thread_id"]) if arm and arm.get("thread_id") and action["fresh_context"] == 0 else None
        fresh = bool(action["fresh_context"])
        argv = build_codex_argv(
            codex_command=codex_command,
            mode=mode,
            workdir=workdir,
            schema_path=schema_path,
            output_path=output_path,
            model=model,
            reasoning_effort=reasoning,
            fresh=fresh,
            thread_id=thread_id,
        )
        with store.transaction() as conn:
            conn.execute(
                "UPDATE actions SET status='running',started_at=?,manifest_path=? WHERE action_id=?",
                (_now(), str(manifest_path), action_id),
            )
            conn.execute("UPDATE metadata SET value='model_execution_active' WHERE key='status'")
            call_cursor = conn.execute(
                """
                INSERT INTO call_records(
                    action_id,attempt_id,attempt_dir,packet_hash,manifest_path,model,reasoning_effort,thread_id,status,payload_json,created_at
                ) VALUES (?,?,?,?,?,?,?,?,?,?,?)
                """,
                (
                    action_id,
                    attempt_id,
                    str(action_dir),
                    packet["packet_hash"],
                    str(manifest_path),
                    model,
                    reasoning,
                    thread_id,
                    "started",
                    _canonical_json({"stage": stage, "packet_hash": packet["packet_hash"]}),
                    _now(),
                ),
            )
            call_id = int(call_cursor.lastrowid)
        started_at = _now()
        start = time.monotonic()
        timed_out = False
        try:
            process = subprocess.run(
                argv,
                input=_h7_prompt(stage, packet, schema_version=schema_version).encode("utf-8"),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=False,
                cwd=workdir,
                timeout=timeout_seconds,
                env={**os.environ, "CUDA_VISIBLE_DEVICES": "-1"},
            )
            returncode = process.returncode
            stdout = process.stdout
            stderr = process.stderr
        except subprocess.TimeoutExpired as exc:
            timed_out = True
            returncode = None
            stdout = exc.stdout or b""
            stderr = exc.stderr or b""
        wall_time = time.monotonic() - start
        events_path.write_bytes(stdout)
        stderr_path.write_bytes(stderr)
        parsed = parse_codex_events(stdout)
        after_snapshot = _snapshot(workdir)
        changed_paths = _changed_paths(before_snapshot, after_snapshot)
        allowed_prefixes = {
            "candidate.tex",
            "candidate.pdf",
            "candidate.aux",
            "candidate.log",
            "candidate.fls",
            "candidate.fdb_latexmk",
            "candidate.synctex.gz",
        }
        if stage in READ_ONLY_ACTIONS:
            unauthorized = changed_paths
        elif _is_v4(schema_version):
            unauthorized = [
                path for path in changed_paths
                if path not in allowed_prefixes and not path.startswith("rendered/h7_current/")
            ]
        else:
            unauthorized = [
                path for path in changed_paths if path not in allowed_prefixes and not path.startswith("rendered/")
            ]
        errors: list[str] = []
        if timed_out:
            errors.append(f"H7 Codex action timed out after {timeout_seconds} seconds")
        elif returncode != 0:
            errors.append(f"H7 Codex action exited with status {returncode}")
        if unauthorized:
            errors.append("H7 action changed unauthorized workspace paths: " + ", ".join(unauthorized))
        payload: dict[str, Any] | None = None
        if not output_path.is_file():
            errors.append("H7 Codex action did not produce structured output")
        else:
            try:
                payload = _load_json(output_path)
            except (OSError, ValueError, json.JSONDecodeError):
                errors.append("H7 Codex action output is not valid JSON")
        bound_output_path: Path | None = None
        if payload is not None and _is_v4(schema_version):
            if "action_id" in payload or "packet_hash" in payload:
                errors.append("H7R4 raw worker output must not contain controller-owned binding fields")
            else:
                payload = {"action_id": action_id, "packet_hash": packet["packet_hash"], **payload}
                bound_output_path = action_dir / "controller_bound_output.json"
                bound_output_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        new_thread = parsed.get("thread_id")
        if arm and action["condition"] == "B0" and action["fresh_context"] == 0:
            if thread_id and new_thread and new_thread != thread_id:
                errors.append("B0 resumed action returned a different thread ID")
            if not thread_id and not new_thread:
                errors.append("B0 first author action did not expose a resumable thread ID")
        usage = parsed.get("usage", {})
        call_record = {
            "call_id": call_id,
            "attempt_id": attempt_id,
            "attempt_dir": str(action_dir),
            "model": model,
            "reasoning_effort": reasoning,
            "thread_id": new_thread or thread_id,
            "input_tokens": usage.get("input_tokens"),
            "cached_input_tokens": usage.get("cached_input_tokens"),
            "output_tokens": usage.get("output_tokens"),
            "wall_time_seconds": wall_time,
            "status": "accepted" if not errors else "blocked",
            "returncode": returncode,
            "timed_out": timed_out,
            "changed_paths": changed_paths,
            "unauthorized_paths": unauthorized,
        }
        manifest = {
            "schema_version": "dynaremcp.scholarly_harness.h7_invocation.v1",
            "action_id": action_id,
            "attempt_id": attempt_id,
            "started_at": started_at,
            "argv": argv,
            "workdir": str(workdir),
            "model": model,
            "model_reasoning_effort": reasoning,
            "fresh_context": fresh,
            "thread_id_in": thread_id,
            "thread_id_out": new_thread,
            "packet_path": str(packet_path),
            "packet_hash": packet["packet_hash"],
            "packet_bytes": packet_result.details.get("packet_bytes"),
            "durable_state_bytes": packet_result.details.get("durable_state_bytes"),
            "output_path": str(output_path),
            "controller_bound_output_path": str(bound_output_path) if bound_output_path else None,
            "events_path": str(events_path),
            "stderr_path": str(stderr_path),
            "wall_time_seconds": wall_time,
            "timed_out": timed_out,
            "returncode": returncode,
            "changed_paths": changed_paths,
            "unauthorized_paths": unauthorized,
            "usage": usage,
            "errors": errors,
        }
        manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        if errors or payload is None:
            if arm and action["condition"] == "B0" and action["fresh_context"] == 0:
                store.veto_persistent_arm(
                    str(arm["arm_id"]),
                    action_id,
                    result_status="persistent_invocation_veto",
                    reason=errors,
                    call_id=call_id,
                    call_status="persistent_invocation_veto",
                    call_record=call_record,
                )
            else:
                with store.transaction() as conn:
                    conn.execute("UPDATE actions SET status='blocked',result_status='invocation_failed' WHERE action_id=?", (action_id,))
                    conn.execute("UPDATE metadata SET value='blocked_action_failure' WHERE key='status'")
                    conn.execute(
                        "UPDATE call_records SET thread_id=?,input_tokens=?,cached_input_tokens=?,output_tokens=?,"
                        "wall_time_seconds=?,status='blocked',payload_json=? WHERE call_id=? AND action_id=?",
                        (
                            new_thread or thread_id,
                            usage.get("input_tokens"),
                            usage.get("cached_input_tokens"),
                            usage.get("output_tokens"),
                            wall_time,
                            _canonical_json(call_record),
                            call_id,
                            action_id,
                        ),
                    )
            return ValidationResult(False, tuple(errors), details={"manifest_path": str(manifest_path)})
        if arm and action["condition"] == "B0" and action["fresh_context"] == 0 and not arm.get("thread_id"):
            with store.transaction() as conn:
                conn.execute("UPDATE arms SET thread_id=? WHERE arm_id=?", (new_thread, arm["arm_id"]))
        result = record_h7_action_result(
            run_dir,
            action_id,
            payload,
            before_source=before_source,
            call_record=call_record,
        )
        if not result.accepted:
            if arm and action["condition"] == "B0" and action["fresh_context"] == 0:
                store.veto_persistent_arm(
                    str(arm["arm_id"]),
                    action_id,
                    result_status="persistent_validation_veto",
                    reason=list(result.errors),
                    call_id=call_id,
                    call_record=call_record,
                )
            else:
                with store.transaction() as conn:
                    conn.execute("UPDATE actions SET status='blocked',result_status='validation_failed' WHERE action_id=?", (action_id,))
                    conn.execute("UPDATE metadata SET value='blocked_action_validation' WHERE key='status'")
                    failed_record = {**call_record, "status": "validation_failed", "validation_errors": list(result.errors)}
                    conn.execute(
                        "UPDATE call_records SET thread_id=?,input_tokens=?,cached_input_tokens=?,output_tokens=?,"
                        "wall_time_seconds=?,status='validation_failed',payload_json=? WHERE call_id=? AND action_id=?",
                        (
                            new_thread or thread_id,
                            usage.get("input_tokens"),
                            usage.get("cached_input_tokens"),
                            usage.get("output_tokens"),
                            wall_time,
                            _canonical_json(failed_record),
                            call_id,
                            action_id,
                        ),
                    )
            return ValidationResult(False, result.errors, details={"manifest_path": str(manifest_path)})
        return ValidationResult(True, details={**result.details, "manifest_path": str(manifest_path)})


def execute_h7_action(
    run_dir: Path,
    action_id: str,
    *,
    codex_command: tuple[str, ...] = ("codex",),
) -> ValidationResult:
    run_dir = run_dir.expanduser().resolve()
    with _h7_controller_lock(run_dir) as acquired:
        if not acquired:
            return ValidationResult(
                False,
                ("H7 controller is already active for this run; do not recover or dispatch concurrently",),
                details={"status": "controller_active_no_concurrent_dispatch"},
            )
        return _execute_h7_action_unlocked(run_dir, action_id, codex_command=codex_command)


def _recover_h7_interrupted_action_unlocked(run_dir: Path) -> ValidationResult:
    run_dir = run_dir.expanduser().resolve()
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        store.create_schema()
        row = store.connection.execute("SELECT * FROM actions WHERE status='running' ORDER BY sequence LIMIT 1").fetchone()
        if row is None:
            row = store.connection.execute(
                "SELECT * FROM actions WHERE status='blocked' "
                "AND result_status IN ('invocation_failed','validation_failed') "
                "ORDER BY sequence LIMIT 1"
            ).fetchone()
        if row is None:
            return ValidationResult(True, details={"status": "no_interrupted_action", "next_action": store.next_action()})
        action = dict(row)
        attempt = store.connection.execute(
            "SELECT * FROM call_records WHERE action_id=? ORDER BY call_id DESC LIMIT 1",
            (action["action_id"],),
        ).fetchone()
        if attempt is None:
            return ValidationResult(False, ("running H7 action has no durable call-attempt record",))
        action_dir = Path(str(attempt["attempt_dir"])) if attempt["attempt_dir"] else run_dir / "actions" / str(action["action_id"])
        output_path = action_dir / "raw_output.json"
        prestate_manifest_path = action_dir / "prestate_manifest.json"
        schema_version = store.get_metadata("contract_schema_version")
        contract = _load_json(Path(str(store.get_metadata("contract_path"))))
        attempts = int(store.connection.execute(
            "SELECT COUNT(*) FROM call_records WHERE action_id=?", (action["action_id"],)
        ).fetchone()[0])
        maximum_fresh_attempts = int(contract["call_protocol"].get("maximum_attempts_per_fresh_action", 1_000_000))
        if output_path.is_file() and (action["status"] == "running" or not _is_v4(schema_version)):
            try:
                payload = _load_json(output_path)
            except (OSError, ValueError, json.JSONDecodeError):
                return ValidationResult(False, ("interrupted H7 action has malformed structured output",))
            if _is_v4(schema_version):
                if "action_id" in payload or "packet_hash" in payload:
                    return ValidationResult(False, ("H7R4 raw worker output contains controller-owned binding fields",))
                payload = {"action_id": action["action_id"], "packet_hash": attempt["packet_hash"], **payload}
            prestate = _load_json(prestate_manifest_path)
            before_source = None
            prestate_candidate = action_dir / "prestate" / "candidate.tex"
            if prestate_candidate.is_file():
                before_source = prestate_candidate.read_text(encoding="utf-8")
            call_record = {
                "call_id": int(attempt["call_id"]),
                "model": attempt["model"],
                "reasoning_effort": attempt["reasoning_effort"],
                "thread_id": attempt["thread_id"],
                "input_tokens": attempt["input_tokens"],
                "cached_input_tokens": attempt["cached_input_tokens"],
                "output_tokens": attempt["output_tokens"],
                "wall_time_seconds": attempt["wall_time_seconds"],
                "status": "accepted",
                "recovered_after_process_interruption": True,
                "prestate_file_count": len(prestate.get("files", {})),
            }
            if action["status"] == "blocked":
                with store.transaction() as conn:
                    conn.execute("UPDATE actions SET status='running' WHERE action_id=?", (action["action_id"],))
            result = record_h7_action_result(
                run_dir,
                str(action["action_id"]),
                payload,
                before_source=before_source,
                call_record=call_record,
            )
            if not result.accepted:
                if action["condition"] == "B0" and action["fresh_context"] == 0:
                    store.veto_persistent_arm(
                        str(action["arm_id"]),
                        str(action["action_id"]),
                        result_status="persistent_validation_veto",
                        reason=list(result.errors),
                        call_id=int(attempt["call_id"]),
                    )
                    return ValidationResult(
                        False,
                        result.errors,
                        details={"status": "persistent_validation_veto", "action_id": action["action_id"]},
                    )
                try:
                    _restore_attempt_prestate(action_dir)
                except ValueError as exc:
                    return ValidationResult(False, (str(exc),), details={"status": "continuation_veto_prestate_restore_failed"})
                with store.transaction() as conn:
                    if _is_v4(schema_version) and attempts >= maximum_fresh_attempts:
                        conn.execute(
                            "UPDATE actions SET status='blocked',result_status='continuation_veto_action_retry_exhausted',"
                            "completed_at=? WHERE action_id=?",
                            (_now(), action["action_id"]),
                        )
                        conn.execute("UPDATE metadata SET value='continuation_veto_action_retry_exhausted' WHERE key='status'")
                    else:
                        conn.execute(
                            "UPDATE actions SET status='pending',result_status='restored_after_validation_failure',started_at=NULL "
                            "WHERE action_id=?",
                            (action["action_id"],),
                        )
                        conn.execute("UPDATE metadata SET value='validation_failure_fresh_retry' WHERE key='status'")
                    conn.execute(
                        "UPDATE call_records SET status='failed_counted' WHERE call_id=?",
                        (attempt["call_id"],),
                    )
                if _is_v4(schema_version) and attempts >= maximum_fresh_attempts:
                    return ValidationResult(
                        False,
                        (f"H7R4 action {action['action_id']} failed its final permitted attempt",),
                        details={
                            "status": "continuation_veto_action_retry_exhausted",
                            "action_id": action["action_id"],
                            "attempts": attempts,
                            "validation_errors": list(result.errors),
                        },
                    )
                return ValidationResult(
                    True,
                    details={
                        "status": "restored_for_fresh_retry",
                        "action_id": action["action_id"],
                        "attempted_model_calls": int(store.connection.execute("SELECT COUNT(*) FROM call_records").fetchone()[0]),
                        "remaining_call_ceiling": int(store.get_metadata("maximum_call_count") or 0)
                        - int(store.connection.execute("SELECT COUNT(*) FROM call_records").fetchone()[0]),
                        "validation_errors": list(result.errors),
                    },
                )
            store.set_metadata("status", "model_execution_recovered")
            return ValidationResult(True, details={"status": "finalized_from_output", **result.details})

        if action["condition"] == "B0" and action["fresh_context"] == 0:
            store.veto_persistent_arm(
                str(action["arm_id"]),
                str(action["action_id"]),
                result_status="continuation_veto_b0_state_unknown",
                reason=["interrupted persistent B0 turn has unknown remote conversation state"],
                call_id=int(attempt["call_id"]),
                call_status="unknown_after_interruption",
            )
            return ValidationResult(
                False,
                ("interrupted persistent B0 turn has unknown remote conversation state; comparison is invalid and cannot retry",),
                details={"status": "continuation_veto_b0_state_unknown"},
            )

        try:
            _restore_attempt_prestate(action_dir)
        except ValueError as exc:
            return ValidationResult(False, (str(exc),))
        prior_attempt_status = "interrupted_counted" if action["status"] == "running" else "failed_counted"
        with store.transaction() as conn:
            if _is_v4(schema_version) and attempts >= maximum_fresh_attempts:
                conn.execute(
                    "UPDATE actions SET status='blocked',result_status='continuation_veto_action_retry_exhausted',"
                    "completed_at=? WHERE action_id=?",
                    (_now(), action["action_id"]),
                )
                conn.execute("UPDATE metadata SET value='continuation_veto_action_retry_exhausted' WHERE key='status'")
            else:
                conn.execute(
                    "UPDATE actions SET status='pending',result_status='restored_after_interruption',started_at=NULL WHERE action_id=?",
                    (action["action_id"],),
                )
                conn.execute("UPDATE metadata SET value='interrupted_fresh_action_restored' WHERE key='status'")
            conn.execute(
                "UPDATE call_records SET status=? WHERE call_id=?",
                (prior_attempt_status, attempt["call_id"]),
            )
        if _is_v4(schema_version) and attempts >= maximum_fresh_attempts:
            return ValidationResult(
                False,
                (f"H7R4 action {action['action_id']} failed its final permitted attempt",),
                details={"status": "continuation_veto_action_retry_exhausted", "attempts": attempts},
            )
        return ValidationResult(
            True,
            details={
                "status": "restored_for_fresh_retry",
                "action_id": action["action_id"],
                "attempted_model_calls": store.snapshot()["attempted_model_calls"],
                "remaining_call_ceiling": store.snapshot()["remaining_call_ceiling"],
            },
        )


def recover_h7_interrupted_action(run_dir: Path) -> ValidationResult:
    run_dir = run_dir.expanduser().resolve()
    with _h7_controller_lock(run_dir) as acquired:
        if not acquired:
            return ValidationResult(
                False,
                ("H7 controller is still active; recovery is forbidden until the original process exits",),
                details={"status": "controller_active_recovery_veto"},
            )
        return _recover_h7_interrupted_action_unlocked(run_dir)


def _placeholder_finding(finding_id: str, page: int) -> dict[str, Any]:
    return {
        "finding_id": finding_id,
        "page": page,
        "anchor": f"page {page}",
        "classification": "deterministic_orchestration_fixture",
        "detail": "Synthetic dry-run finding; not semantic evidence.",
    }


def _placeholder_anti_local() -> dict[str, str]:
    return {
        name: f"Synthetic dry-run {name} evidence."
        for name in ("removal", "swap", "entry", "exit", "promise", "distinct_contribution")
    }


def _placeholder_ledgers() -> dict[str, str]:
    return {
        name: "Synthetic dry-run ledger entry; not a scholarly verdict."
        for name in ("reader_comprehension", "mathematical_integrity", "source_fidelity", "typography_and_rendering")
    }


def _dry_run_payload(action: Mapping[str, Any], packet: Mapping[str, Any]) -> dict[str, Any]:
    stage = str(action["stage"])
    pages = packet.get("active_unit", {}).get("pages", list(range(1, int(packet["page_count"]) + 1)))
    payload: dict[str, Any] = {
        "action_id": action["action_id"],
        "packet_hash": packet["packet_hash"],
        "status": "completed",
        "summary": "Deterministic orchestration dry run; no model judgment.",
    }
    if stage == "diagnosis":
        payload.update({
            "rendered_pages_inspected": pages,
            "reader_failure_anchors": [_placeholder_finding("dry-run-confusion", pages[0])],
            "parent_obligation": "Synthetic parent obligation.",
            "why_next_unit_becomes_necessary": "Synthetic necessity handoff.",
            "scientific_nonchanges": ["Do not strengthen scientific claims."],
        })
    elif stage in {"edit_compile_readback", "c2_global_repair"}:
        payload.update({
            "candidate_tex_sha256": "filled-after-deterministic-edit",
            "candidate_pdf_sha256": "filled-after-deterministic-edit",
            "rendered_pages_inspected": pages,
            "changed_units": [packet.get("unit_id") or "global"],
            "findings": [],
            "anti_local_test_verdicts": _placeholder_anti_local(),
            "equation_role_verdicts": [],
            "ledger_verdicts": _placeholder_ledgers(),
            "parent_contribution_verdict": "Synthetic parent contribution.",
            "remaining_failure": "No semantic conclusion from dry run.",
            "next_question": "Can the real worker produce valid evidence?",
        })
    elif stage in {"semantic_verifier", "c2_global_intervention", "c2_global_reverification"}:
        verdict = "rejected" if stage == "c2_global_intervention" and action["fixture_id"] == "f102" else "accepted"
        payload.update({
            "verdict": verdict,
            "rendered_pages_inspected": pages,
            "findings": [_placeholder_finding("dry-run-global-rejection", pages[0])] if verdict == "rejected" else [],
            "anti_local_test_verdicts": _placeholder_anti_local(),
            "equation_role_verdicts": [],
            "ledger_verdicts": _placeholder_ledgers(),
            "parent_contribution_verdict": "Synthetic verifier contribution.",
        })
    elif stage == "global_reader":
        payload.update({
            "verdict": "abstain",
            "rendered_pages_inspected": pages,
            "reader_answers": [
                {"question": question, "answer": "Dry-run answer is non-evidence.", "evidence_page": 1}
                for question in packet["reader_questions"]
            ],
            "motivation_chain": "Synthetic motivation chain.",
            "necessity_chain": "Synthetic necessity chain.",
            "findings": [],
            "ledger_verdicts": _placeholder_ledgers(),
            "remaining_failure": "Real low-context reader evidence is absent.",
        })
    elif stage == "blind_reader":
        payload["evaluations"] = [
            {
                "label": artifact["label"],
                "reader_answers": [
                    {"question": question, "answer": "Dry-run answer is non-evidence.", "evidence_page": 1}
                    for question in packet["reader_questions"]
                ],
                "motivation_chain": "Synthetic motivation chain.",
                "necessity_chain": "Synthetic necessity chain.",
                "remaining_failure": "Real blind-reader evidence is absent.",
            }
            for artifact in packet["blind_artifacts"]
        ]
    elif stage == "oracle_adjudicator":
        payload["evaluations"] = [
            {
                "label": artifact["label"],
                "finding_verdicts": [
                    {
                        "finding": finding,
                        "status": "unresolved",
                        "evidence_page": 1,
                        "evidence_anchor": "dry-run anchor",
                        "rationale": "Dry run cannot adjudicate semantic findings.",
                    }
                    for finding in packet["frozen_oracle_findings"]
                ],
            }
            for artifact in packet["blind_artifacts"]
        ]
    else:
        raise ValueError(stage)
    return payload


def dry_run_h7_schedule(run_dir: Path) -> ValidationResult:
    run_dir = run_dir.expanduser().resolve()
    while True:
        with H7RunStore(run_dir / "h7.sqlite3") as store:
            store.create_schema()
            action = store.next_action()
            if action is None:
                break
        if action["stage"] in {"blind_reader", "oracle_adjudicator"}:
            blind_dir = run_dir / "blind" / str(action["fixture_id"])
            if not (blind_dir / "manifest.json").is_file():
                frozen = freeze_h7_blind_artifacts(run_dir, str(action["fixture_id"]))
                if not frozen.accepted:
                    return frozen
        packet, packet_result = build_h7_packet(run_dir, str(action["action_id"]))
        if not packet_result.accepted:
            return packet_result
        before_source: str | None = None
        if action["arm_id"]:
            with H7RunStore(run_dir / "h7.sqlite3") as store:
                arm = dict(store.connection.execute("SELECT * FROM arms WHERE arm_id=?", (action["arm_id"],)).fetchone())
            workspace = Path(arm["workspace"])
            tex_path = workspace / "candidate.tex"
            before_source = tex_path.read_text(encoding="utf-8")
            if action["stage"] in {"edit_compile_readback", "c2_global_repair"}:
                if action["stage"] == "edit_compile_readback":
                    unit = packet["active_unit"]
                    changed = _extract_unit(before_source, unit["start_marker"], unit["end_marker"])
                    changed += "\n% H7_DRY_RUN_READER_FACING_DELTA\n"
                    start = before_source.index(unit["start_marker"]) + len(unit["start_marker"])
                    end = before_source.index(unit["end_marker"])
                    tex_path.write_text(before_source[:start] + "\n" + changed + before_source[end:], encoding="utf-8")
                else:
                    tex_path.write_text(before_source + "\n% H7_DRY_RUN_GLOBAL_REPAIR_DELTA\n", encoding="utf-8")
                baseline_pdf = workspace / "baseline.pdf"
                shutil.copy2(baseline_pdf, workspace / "candidate.pdf")
        payload = _dry_run_payload(action, packet)
        if action["stage"] in {"edit_compile_readback", "c2_global_repair"}:
            with H7RunStore(run_dir / "h7.sqlite3") as store:
                arm = dict(store.connection.execute("SELECT * FROM arms WHERE arm_id=?", (action["arm_id"],)).fetchone())
                schema_version = store.get_metadata("contract_schema_version")
                contract = _load_json(Path(str(store.get_metadata("contract_path"))))
            workspace = Path(arm["workspace"])
            if _is_v4(schema_version):
                _prepare_v4_rendered_evidence(
                    workspace,
                    action,
                    packet,
                    contract["call_protocol"],
                )
            payload["candidate_tex_sha256"] = _sha256_path(workspace / "candidate.tex")
            payload["candidate_pdf_sha256"] = _sha256_path(workspace / "candidate.pdf")
        result = record_h7_action_result(run_dir, str(action["action_id"]), payload, before_source=before_source)
        if not result.accepted:
            return result
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        store.set_metadata("status", "dry_run_complete_no_model_evidence")
        snapshot = store.snapshot()
        incomplete = store.connection.execute("SELECT COUNT(*) FROM actions WHERE status='pending'").fetchone()[0]
        blocked = store.connection.execute("SELECT COUNT(*) FROM actions WHERE status='blocked'").fetchone()[0]
        completed = store.connection.execute("SELECT COUNT(*) FROM actions WHERE status='completed'").fetchone()[0]
        skipped = store.connection.execute("SELECT COUNT(*) FROM actions WHERE status='skipped'").fetchone()[0]
    if incomplete or blocked or completed + skipped != 66:
        return ValidationResult(False, ("H7 dry run did not exhaust the frozen schedule",), details=snapshot)
    return ValidationResult(
        True,
        details={
            **snapshot,
            "completed_actions": completed,
            "skipped_actions": skipped,
            "evidence_boundary": "orchestration_only_no_model_or_readability_evidence",
        },
    )


def score_h7_run(run_dir: Path, output_path: Path) -> ValidationResult:
    run_dir = run_dir.expanduser().resolve()
    output_path = output_path.expanduser().resolve()
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        store.create_schema()
        pending = store.connection.execute("SELECT COUNT(*) FROM actions WHERE status IN ('pending','running')").fetchone()[0]
        contract = _load_json(Path(str(store.get_metadata("contract_path"))))
        schema_version = str(contract.get("schema_version"))
        if _is_v4(schema_version):
            blocked = store.connection.execute(
                "SELECT COUNT(*) FROM actions AS a LEFT JOIN arms AS r ON r.arm_id=a.arm_id "
                "WHERE a.status='blocked' AND NOT (a.condition='B0' AND r.status='arm_vetoed')"
            ).fetchone()[0]
        else:
            blocked = store.connection.execute("SELECT COUNT(*) FROM actions WHERE status='blocked'").fetchone()[0]
        if pending or blocked:
            return ValidationResult(False, ("H7 scoring requires every scheduled action completed or skipped without blocks",))
        accepted_calls = store.connection.execute(
            "SELECT COUNT(*) FROM call_records WHERE status='accepted'"
        ).fetchone()[0]
        completed_actions = store.connection.execute(
            "SELECT COUNT(*) FROM actions WHERE status='completed'"
        ).fetchone()[0]
        if accepted_calls != completed_actions:
            return ValidationResult(False, ("H7 scoring requires the mandatory live model-call evidence",))
        results: dict[str, Any] = {}
        for fixture_id in ("f101", "f102"):
            blind_action = store.connection.execute(
                "SELECT output_path FROM actions WHERE action_id=? AND status='completed'",
                (f"{fixture_id}__blind_reader",),
            ).fetchone()
            oracle_action = store.connection.execute(
                "SELECT output_path FROM actions WHERE action_id=? AND status='completed'",
                (f"{fixture_id}__oracle_adjudicator",),
            ).fetchone()
            if not blind_action or not oracle_action:
                return ValidationResult(False, (f"fixture {fixture_id} lacks blind-reader or oracle evidence",))
            blind = _load_json(Path(blind_action["output_path"]))
            oracle = _load_json(Path(oracle_action["output_path"]))
            label_to_condition = {
                str(row["blind_label"]): str(row["condition"])
                for row in store.connection.execute(
                    "SELECT b.blind_label,b.condition FROM blind_labels AS b JOIN arms AS a "
                    "USING(fixture_id,condition) WHERE b.fixture_id=? AND a.status='frozen'", (fixture_id,)
                )
            }
            blind_by_label = {str(row["label"]): row for row in blind["evaluations"]}
            oracle_by_label = {str(row["label"]): row for row in oracle["evaluations"]}
            fixture_result: dict[str, Any] = {}
            for label, condition in label_to_condition.items():
                blind_row = blind_by_label[label]
                oracle_row = oracle_by_label[label]
                unresolved = [
                    finding["finding"]
                    for finding in oracle_row["finding_verdicts"]
                    if finding["status"] == "unresolved"
                ]
                answered = len(blind_row["reader_answers"]) == len(contract["fixtures"][fixture_id]["reader_questions"])
                motivation_present = _nonempty(blind_row.get("motivation_chain"))
                necessity_present = _nonempty(blind_row.get("necessity_chain"))
                fixture_result[condition] = {
                    "blind_label": label,
                    "integrity_veto_passed": not unresolved,
                    "unresolved_hard_findings": unresolved,
                    "reader_questions_complete": answered,
                    "motivation_chain_reconstructed": motivation_present,
                    "necessity_chain_reconstructed": necessity_present,
                    "viable": not unresolved and answered and motivation_present and necessity_present,
                    "reader_remaining_failure": blind_row["remaining_failure"],
                }
            results[fixture_id] = fixture_result

        viability = {}
        for condition in CONDITIONS:
            rows = [results[fixture_id].get(condition) for fixture_id in results]
            viability[condition] = all(row is not None and row["viable"] for row in rows) if all(rows) else None
        c1_c2_viable = viability["C1"] or viability["C2"]
        b1_viable = viability["B1"]
        if c1_c2_viable and not b1_viable:
            decision = "retain"
            rationale = "A bounded durable workflow remains viable on both fixtures while the fresh direct-prompt workflow does not."
        elif c1_c2_viable and b1_viable:
            decision = "revise"
            rationale = "The harness is viable, but B1 is also viable; reduce to the smallest mechanism supported by artifact-level differences."
        elif not c1_c2_viable and b1_viable:
            decision = "retire"
            rationale = "The durable-state harness does not remain viable on both fixtures while the simpler fresh static prompt does."
        else:
            decision = "revise"
            rationale = "Neither the full harness nor the static fresh baseline is viable on both fixtures; repair the experiment or mechanism before retention."
        score = {
            "schema_version": "dynaremcp.scholarly_harness.h7_score.v1",
            "run_dir": str(run_dir),
            "contract_sha256": store.get_metadata("contract_sha256"),
            "model": store.get_metadata("model"),
            "model_reasoning_effort": store.get_metadata("model_reasoning_effort"),
            "results": results,
            "condition_viability_on_both_fixtures": viability,
            "h8_decision": decision,
            "decision_rationale": rationale,
            "inference_status": {
                "hard_veto_screen": "artifact-level oracle adjudication",
                "statistically_supported_ranking": False,
                "descriptive_only_differences": True,
                "default_readiness": False,
                "next_evidence_needed": "PI reviews the blind-reader and oracle anchors before skill integration; two fixtures cannot establish superiority."
            },
            "nonclaims": contract["promotion_contract"]["nonclaims"],
        }
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(json.dumps(score, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return ValidationResult(
            True,
            details={
                "output_path": str(output_path),
                "h8_decision": decision,
                "condition_viability_on_both_fixtures": viability,
                "inference_boundary": "two_fixture_descriptive_decision_not_statistical_superiority",
            },
        )


def validate_h7_unit_scope(
    before_source: str,
    after_source: str,
    *,
    start_marker: str,
    end_marker: str,
) -> ValidationResult:
    errors: list[str] = []
    for source_name, source in (("before", before_source), ("after", after_source)):
        if source.count(start_marker) != 1 or source.count(end_marker) != 1:
            errors.append(f"{source_name} source must preserve the active unit markers exactly once")
    if errors:
        return ValidationResult(False, tuple(errors))
    before_start = before_source.index(start_marker) + len(start_marker)
    before_end = before_source.index(end_marker)
    after_start = after_source.index(start_marker) + len(start_marker)
    after_end = after_source.index(end_marker)
    if before_source[:before_start] != after_source[:after_start]:
        errors.append("edit changed TeX before the active unit")
    if before_source[before_end:] != after_source[after_end:]:
        errors.append("edit changed TeX after the active unit")
    if before_source[before_start:before_end] == after_source[after_start:after_end]:
        errors.append("edit call produced no reader-facing delta inside the active unit")
    return ValidationResult(not errors, tuple(errors))
