from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pytest


REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = REPO_ROOT / "scripts/phase5c_source_discovery.py"
PACKET_ROOT = REPO_ROOT / (
    "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase5/"
    "candidate_task_construction"
)


def _load_module():
    spec = importlib.util.spec_from_file_location("phase5c_source_discovery", SCRIPT_PATH)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def discovery_fixture(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    module = _load_module()
    packet = tmp_path / module.PACKET_ROOT
    packet.mkdir(parents=True)
    contract = json.loads((PACKET_ROOT / "source_search_contract.json").read_text())
    schema = json.loads(
        (PACKET_ROOT / "source_search_access_record_schema.json").read_text()
    )
    inventory_schema = json.loads(
        (PACKET_ROOT / "source_search_inventory_schema.json").read_text()
    )
    run_schema = json.loads(
        (PACKET_ROOT / "source_search_run_manifest_schema.json").read_text()
    )
    (packet / "source_search_contract.json").write_bytes(
        module._canonical_bytes(contract)
    )
    (packet / "source_search_access_record_schema.json").write_bytes(
        module._canonical_bytes(schema)
    )
    (packet / "source_search_inventory_schema.json").write_bytes(
        module._canonical_bytes(inventory_schema)
    )
    (packet / "source_search_run_manifest_schema.json").write_bytes(
        module._canonical_bytes(run_schema)
    )
    monkeypatch.setattr(module, "REPO_ROOT", tmp_path)
    authorization = {"issued_at": "2026-07-13T00:00:00+00:00"}
    monkeypatch.setattr(
        module, "MANIFEST_PATH", module.PACKET_ROOT / "manifest.json"
    )
    monkeypatch.setattr(
        module, "AUTHORIZATION_PATH", module.PACKET_ROOT / "authorization.json"
    )
    (packet / "manifest.json").write_text("{}\n")
    (packet / "authorization.json").write_text("{}\n")
    snapshot = {
        "manifest_binding": module._binding(module.MANIFEST_PATH),
        "authorization_binding": module._binding(module.AUTHORIZATION_PATH),
        "authorization": authorization,
        "contract": contract,
        "access_schema": schema,
        "inventory_schema": inventory_schema,
        "run_schema": run_schema,
    }
    monkeypatch.setattr(
        module, "_validate_packet_and_authorization", lambda: snapshot
    )

    run_root = tmp_path / module.RUN_ROOT
    access_root = run_root / "access_records"
    response_root = run_root / "responses"
    access_root.mkdir(parents=True)
    response_root.mkdir()
    access_bindings = []
    response_bindings = []
    total = 0
    previous_end = 1000
    for ordinal, row in enumerate(contract["closed_query_ledger"], start=1):
        response = module._canonical_bytes({"query_id": row["query_id"]})
        response_path = response_root / f"{row['query_id']}.json"
        response_path.write_bytes(response)
        response_relative = response_path.relative_to(tmp_path)
        response_bindings.append(module._binding(response_relative))
        started = previous_end + 1
        ended = started + 1
        previous_end = ended
        url = module._build_query_url(contract, row)
        record = {
            "schema_version": "ai_junior_pi_phase5c_source_discovery_access_record.v2",
            "access_id": f"SSR-{ordinal:03d}",
            "request_ordinal": ordinal,
            "query_id": row["query_id"],
            "family_search_stratum": row["family_search_stratum"],
            "engine": row["engine"],
            "method": "GET",
            "requested_url": url,
            "final_url": url,
            "requested_host": module.urlsplit(url).hostname,
            "resolved_ips": ["8.8.8.8"],
            "redirect_count": 0,
            "started_monotonic_ns": started,
            "ended_monotonic_ns": ended,
            "http_status": 200,
            "media_type": "application/json",
            "content_encoding": "identity",
            "observed_bytes": len(response),
            "sha256": module._sha256(response),
            "local_path": response_relative.as_posix(),
            "access_status": "captured_metadata",
            "error_code": None,
            "credential_cookie_or_private_access_used": False,
            "selection_or_task_material_created": False,
            "non_claims": module.NON_CLAIMS,
        }
        access_path = access_root / f"{row['query_id']}.json"
        access_path.write_bytes(module._canonical_bytes(record))
        access_bindings.append(module._binding(access_path.relative_to(tmp_path)))
        total += len(response)

    manifest = {
        "schema_version": "ai_junior_pi_phase5c_source_discovery_run.v1",
        "status": "completed",
        "blocker": None,
        "packet_manifest": module._binding(module.MANIFEST_PATH),
        "authorization_record": module._binding(module.AUTHORIZATION_PATH),
        "authorization_issued_at": authorization["issued_at"],
        "authorization_file_mtime_ns": 1,
        "run_root_created_wall_ns": 2,
        "finished_wall_ns": 3,
        "started_at": "2026-07-13T00:00:01+00:00",
        "started_monotonic_ns": 1000,
        "finished_monotonic_ns": previous_end + 1,
        "attempted_request_count": 16,
        "captured_response_count": 16,
        "total_observed_bytes": total,
        "access_records": access_bindings,
        "source_capture_performed": False,
        "source_selection_performed": False,
        "task_or_evaluator_material_created": False,
        "model_actions": 0,
        "non_claims": contract["non_claims"],
    }
    inventory = {
        "schema_version": "ai_junior_pi_phase5c_source_discovery_inventory.v1",
        "status": "completed",
        "query_response_bindings": response_bindings,
        "source_capture_performed": False,
        "source_selection_performed": False,
        "task_construction_authorized": False,
        "task_or_evaluator_material_created": False,
        "evaluator_anchor_creation_authorized": False,
        "custody_operation_authorized": False,
        "model_actions": 0,
        "maximum_claim": "public_metadata_only_for_later_exclusion_review",
        "non_claims": module.INVENTORY_NON_CLAIMS,
    }
    (run_root / "run_manifest.json").write_bytes(module._canonical_bytes(manifest))
    (run_root / "source_discovery_inventory.json").write_bytes(
        module._canonical_bytes(inventory)
    )
    return module, run_root, contract


def _read(path: Path) -> dict:
    return json.loads(path.read_text())


def _write(module, path: Path, value: dict) -> None:
    path.write_bytes(module._canonical_bytes(value))


def _rebind_access(module, run_root: Path, ordinal: int) -> None:
    manifest_path = run_root / "run_manifest.json"
    manifest = _read(manifest_path)
    access_path = run_root / "access_records" / Path(
        manifest["access_records"][ordinal - 1]["path"]
    ).name
    manifest["access_records"][ordinal - 1] = module._binding(
        access_path.relative_to(module.REPO_ROOT)
    )
    _write(module, manifest_path, manifest)


def test_source_discovery_set_validator_accepts_exact_fixture(discovery_fixture) -> None:
    module, run_root, _ = discovery_fixture
    result = module.validate_run(run_root)
    assert result["accepted"] is True, result["errors"]
    assert result["errors"] == []


@pytest.mark.parametrize(
    ("field", "value", "error_fragment"),
    [
        ("requested_host", "api.github.com", "url_host_mismatch"),
        ("final_url", "https://api.openalex.org/other", "exact_url_mismatch"),
        ("request_ordinal", 2, "ordinal_mismatch"),
        ("media_type", "text/html", "access_schema_error"),
        ("started_monotonic_ns", 1, "chronology_mismatch"),
    ],
)
def test_source_discovery_set_validator_rejects_access_mutations(
    discovery_fixture, field: str, value, error_fragment: str
) -> None:
    module, run_root, _ = discovery_fixture
    manifest = _read(run_root / "run_manifest.json")
    access_path = run_root / "access_records" / Path(
        manifest["access_records"][0]["path"]
    ).name
    access = _read(access_path)
    access[field] = value
    _write(module, access_path, access)
    _rebind_access(module, run_root, 1)
    result = module.validate_run(run_root)
    assert result["accepted"] is False
    assert any(error_fragment in error for error in result["errors"])


def test_source_discovery_set_validator_rejects_aggregate_byte_overflow(
    discovery_fixture,
) -> None:
    module, run_root, contract = discovery_fixture
    contract["network_limits"]["maximum_total_observed_bytes"] = 1
    _write(module, module.REPO_ROOT / module.CONTRACT_PATH, contract)
    result = module.validate_run(run_root)
    assert result["accepted"] is False
    assert "aggregate_byte_mismatch" in result["errors"]


def test_source_discovery_set_validator_rejects_selection_flag(discovery_fixture) -> None:
    module, run_root, _ = discovery_fixture
    manifest_path = run_root / "run_manifest.json"
    manifest = _read(manifest_path)
    manifest["source_selection_performed"] = True
    _write(module, manifest_path, manifest)
    result = module.validate_run(run_root)
    assert result["accepted"] is False
    assert "source_capture_or_selection_forbidden" in result["errors"]


def test_source_discovery_set_validator_rejects_run_authority_extra(
    discovery_fixture,
) -> None:
    module, run_root, _ = discovery_fixture
    manifest_path = run_root / "run_manifest.json"
    manifest = _read(manifest_path)
    manifest["task_construction_authorized"] = True
    _write(module, manifest_path, manifest)
    result = module.validate_run(run_root)
    assert result["accepted"] is False
    assert any("run_schema_error" in error for error in result["errors"])


def test_source_discovery_set_validator_rejects_inventory_binding_drift(
    discovery_fixture,
) -> None:
    module, run_root, _ = discovery_fixture
    inventory_path = run_root / "source_discovery_inventory.json"
    inventory = _read(inventory_path)
    inventory["query_response_bindings"] = inventory["query_response_bindings"][:-1]
    _write(module, inventory_path, inventory)
    result = module.validate_run(run_root)
    assert result["accepted"] is False
    assert "inventory_response_binding_mismatch" in result["errors"]


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("source_capture_authorized", True),
        ("model_actions_authorized", 1),
        ("maximum_claim", "source_selection_complete"),
    ],
)
def test_source_discovery_set_validator_rejects_inventory_claim_or_authority_extra(
    discovery_fixture, field: str, value
) -> None:
    module, run_root, _ = discovery_fixture
    inventory_path = run_root / "source_discovery_inventory.json"
    inventory = _read(inventory_path)
    inventory[field] = value
    _write(module, inventory_path, inventory)
    result = module.validate_run(run_root)
    assert result["accepted"] is False
    assert any("inventory_schema_error" in error for error in result["errors"])


def test_source_discovery_set_validator_rejects_authorization_binding_drift(
    discovery_fixture,
) -> None:
    module, run_root, _ = discovery_fixture
    manifest_path = run_root / "run_manifest.json"
    manifest = _read(manifest_path)
    manifest["authorization_issued_at"] = "2026-07-12T00:00:00+00:00"
    _write(module, manifest_path, manifest)
    result = module.validate_run(run_root)
    assert result["accepted"] is False
    assert "run_authorization_issued_at_mismatch" in result["errors"]


def test_source_discovery_set_validator_rejects_access_path_substitution(
    discovery_fixture,
) -> None:
    module, run_root, _ = discovery_fixture
    manifest_path = run_root / "run_manifest.json"
    manifest = _read(manifest_path)
    original = module.REPO_ROOT / manifest["access_records"][0]["path"]
    substitute = run_root / "substitute_access.json"
    substitute.write_bytes(original.read_bytes())
    manifest["access_records"][0] = module._binding(
        substitute.relative_to(module.REPO_ROOT)
    )
    _write(module, manifest_path, manifest)
    result = module.validate_run(run_root)
    assert result["accepted"] is False
    assert "access_record_path_mismatch:1" in result["errors"]


def test_source_discovery_set_validator_rejects_response_path_substitution(
    discovery_fixture,
) -> None:
    module, run_root, _ = discovery_fixture
    manifest_path = run_root / "run_manifest.json"
    manifest = _read(manifest_path)
    access_path = module.REPO_ROOT / manifest["access_records"][0]["path"]
    access = _read(access_path)
    original = module.REPO_ROOT / access["local_path"]
    substitute = run_root / "responses" / "substitute.json"
    substitute.write_bytes(original.read_bytes())
    access["local_path"] = substitute.relative_to(module.REPO_ROOT).as_posix()
    _write(module, access_path, access)
    _rebind_access(module, run_root, 1)
    result = module.validate_run(run_root)
    assert result["accepted"] is False
    assert any(
        "access_schema_error" in error or "response_path_mismatch" in error
        for error in result["errors"]
    )


@pytest.mark.parametrize(
    ("exc", "expected"),
    [
        (ValueError("secret-bearing text"), "unexpected_local_failure"),
        (OSError("private path text"), "local_or_network_os_error"),
        (RuntimeError("provider-controlled text"), "unexpected_local_failure"),
    ],
)
def test_error_codes_do_not_persist_exception_text(exc: Exception, expected: str) -> None:
    module = _load_module()
    assert module._error_code(exc) == expected
    assert str(exc) not in module._error_code(exc)


def test_source_discovery_run_stops_before_network_without_authorization(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    module = _load_module()
    monkeypatch.setattr(module, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(module, "MANIFEST_PATH", Path("missing_manifest.json"))
    network_called = False

    def forbidden_network(*args, **kwargs):
        nonlocal network_called
        network_called = True
        raise AssertionError("network must not run")

    monkeypatch.setattr(module, "_fetch_json", forbidden_network)
    with pytest.raises(module.DiscoveryError, match="missing_file"):
        module.run_discovery()
    assert network_called is False


def test_packet_validator_rejects_authorization_binding_path_substitution(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    module = _load_module()
    monkeypatch.setattr(module, "REPO_ROOT", tmp_path)
    packet_root = tmp_path / module.PACKET_ROOT
    packet_root.mkdir(parents=True)
    for relative in module.PACKET_ARTIFACT_PATHS:
        path = tmp_path / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("{}\n")
    request = tmp_path / module.REQUEST_PATH
    request.write_text("Authorize Phase 5C source-discovery packet x\n")
    manifest = {
        "schema_version": "ai_junior_pi_phase5c_source_discovery_packet.v1",
        "artifacts": [module._binding(path) for path in sorted(module.PACKET_ARTIFACT_PATHS)],
    }
    (tmp_path / module.MANIFEST_PATH).write_bytes(module._canonical_bytes(manifest))
    substitute = packet_root / "substitute_request.md"
    substitute.write_text(request.read_text())
    authorization = {
        "issued_at": "2026-07-13T00:00:00+00:00",
        "authorization_line": request.read_text().strip(),
        "authorization_request": module._binding(substitute.relative_to(tmp_path)),
        "packet_manifest": module._binding(module.MANIFEST_PATH),
        "source_search_contract": module._binding(module.CONTRACT_PATH),
    }
    (tmp_path / module.AUTHORIZATION_PATH).write_bytes(
        module._canonical_bytes(authorization)
    )
    class Validator:
        def iter_errors(self, value):
            return []
    monkeypatch.setattr(module, "Draft202012Validator", lambda schema: Validator())
    with pytest.raises(
        module.DiscoveryError,
        match="authorization_binding_path_mismatch:authorization_request",
    ):
        module._validate_packet_and_authorization()
