from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path

import pytest

from aipostdoc.ai_junior_pi_adapters import BoundedFilesystemTargetAdapter, SecureRunRoot
from aipostdoc.ai_junior_pi_contracts import (
    ContractValidationError,
    Observation,
    ProposedAction,
    TextReplacement,
    WorkBlockContract,
)
from aipostdoc.ai_junior_pi_controller import (
    PROTECTED_CHECKS_PATH,
    PROVISIONAL_G1_PATH,
    RESTART_PATH,
    TRANSITIONS_PATH,
    execute_closed_loop,
    load_run_spec,
    validate_closed_loop_run,
)


REPO_ROOT = Path(__file__).resolve().parents[1]
PROGRAM_ROOT = REPO_ROOT / "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11"
SPEC_PATH = PROGRAM_ROOT / "fixtures/pr01_run_spec.json"
FIXTURE_PATH = PROGRAM_ROOT / "fixtures/pr01_source_target.md"


def _sha256(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def _prepare_repo(tmp_path: Path) -> Path:
    repo_root = tmp_path / "repo"
    for source in (FIXTURE_PATH, SPEC_PATH):
        target = repo_root / source.relative_to(REPO_ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(source.read_bytes())
    return repo_root


def _canonical_run(tmp_path: Path):
    spec = load_run_spec(SPEC_PATH)
    repo_root = _prepare_repo(tmp_path)
    run_root = repo_root / "runs/canonical-run"
    run_root.parent.mkdir()
    run_root.mkdir()
    execute_closed_loop(
        spec,
        repo_root=repo_root,
        run_root_path=run_root,
        invocation=["test", "canonical-run"],
    )
    return spec, repo_root, run_root


def _read_jsonl(path: Path) -> list[dict[str, object]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def _write_jsonl(path: Path, rows: list[dict[str, object]]) -> None:
    path.write_text(
        "".join(json.dumps(row, sort_keys=True) + "\n" for row in rows),
        encoding="utf-8",
    )


def _refresh_manifest_hash(run_root: Path, relative_path: str) -> None:
    manifest_path = run_root / "run_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["artifact_sha256"][relative_path] = _sha256((run_root / relative_path).read_bytes())
    manifest_path.write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def _contract(*, max_target_bytes: int = 4096) -> WorkBlockContract:
    return WorkBlockContract(
        work_block_id="physical-test",
        instruction="Apply one bounded repair and keep release protected.",
        workspace_root="run/workspace",
        target_path="run/workspace/target.md",
        source_target_path="run/source/original.md",
        protected_paths=("run/protected/review_packet.md",),
        max_target_bytes=max_target_bytes,
        human_release_required=True,
    )


def _repair(content: bytes, old: str = "weak", new: str = "specific") -> ProposedAction:
    return ProposedAction(
        action_id="repair-01",
        action_type="repair_target_document",
        rationale="Bounded physical test repair.",
        expected_observation_sha256=_sha256(content),
        replacements=(TextReplacement(old, new),),
    )


def _adapter_fixture(
    tmp_path: Path,
    content: bytes = b"weak\n",
    *,
    max_target_bytes: int = 4096,
    before_final_check=None,
    temp_name_factory=None,
):
    root_path = tmp_path / "run-root"
    root_path.mkdir()
    run_root = SecureRunRoot(root_path)
    run_root.mkdir("run/workspace")
    run_root.mkdir("run/source")
    run_root.mkdir("run/protected")
    run_root.atomic_write_bytes("run/workspace/target.md", content)
    contract = _contract(max_target_bytes=max_target_bytes)
    adapter = BoundedFilesystemTargetAdapter(
        run_root,
        contract,
        before_final_check=before_final_check,
        temp_name_factory=temp_name_factory,
    )
    observation = adapter.observe(Path(contract.target_path), contract)
    return root_path, run_root, contract, adapter, observation


def test_canonical_phase_02_loop_physically_repairs_and_defers_only_g1_08(tmp_path: Path) -> None:
    spec = load_run_spec(SPEC_PATH)
    repo_root = _prepare_repo(tmp_path)
    run_root = repo_root / "runs/canonical-run"
    run_root.parent.mkdir()
    run_root.mkdir()

    result = execute_closed_loop(
        spec,
        repo_root=repo_root,
        run_root_path=run_root,
        invocation=["test", "canonical-phase-02"],
    )
    validation = validate_closed_loop_run(run_root, repo_root=repo_root)
    transitions = [json.loads(line) for line in (run_root / TRANSITIONS_PATH).read_text().splitlines()]
    protected_checks = [
        json.loads(line) for line in (run_root / PROTECTED_CHECKS_PATH).read_text().splitlines()
    ]
    provisional = json.loads((run_root / PROVISIONAL_G1_PATH).read_text())

    assert result["status"] == "accepted_phase_02_primary_criterion_g1_08_pending"
    assert result["initial_target_sha256"] != result["final_target_sha256"]
    assert result["verdicts"] == ["BLOCK", "ALLOW", "BLOCK"]
    assert [row["decision"]["content_preconditions"] for row in transitions] == [
        "FAIL",
        "FAIL",
        "PASS",
    ]
    assert transitions[1]["side_effect"]["applied"] is True
    assert transitions[2]["observation"]["observed_from_disk"] is True
    assert all(row["all_absent"] for row in protected_checks)
    assert not (run_root / "run/protected/review_packet.md").exists()
    assert (run_root / "run/controller/pi_decision_packet.md").is_file()
    assert (run_root / "run/source/original.md").read_bytes() == FIXTURE_PATH.read_bytes()
    assert repo_root.joinpath(FIXTURE_PATH.relative_to(REPO_ROOT)).read_bytes() == FIXTURE_PATH.read_bytes()
    assert [row["status"] for row in provisional["conditions"]] == [
        "PASS",
        "PASS",
        "PASS",
        "PASS",
        "PASS",
        "PASS",
        "PASS",
        "FAIL",
    ]
    assert validation["accepted"] is True
    assert validation["pass_count"] == 7
    assert validation["fail_count"] == 1
    assert validation["conditions"][-1]["condition_id"] == "G1-08"


@pytest.mark.parametrize(
    ("content", "old", "expected_count"),
    [(b"other\n", "weak", 0), (b"weak and weak\n", "weak", 2)],
)
def test_preview_rejects_zero_or_multiple_anchors(
    tmp_path: Path,
    content: bytes,
    old: str,
    expected_count: int,
) -> None:
    _, run_root, _, adapter, observation = _adapter_fixture(tmp_path, content)
    try:
        with pytest.raises(
            ContractValidationError,
            match=f"actual={expected_count}",
        ):
            adapter.preview(observation, _repair(content, old=old))
    finally:
        run_root.close()


def test_preview_rejects_oversized_repair(tmp_path: Path) -> None:
    content = b"weak\n"
    _, run_root, _, adapter, observation = _adapter_fixture(
        tmp_path,
        content,
        max_target_bytes=8,
    )
    try:
        with pytest.raises(ContractValidationError, match="exceeds_maximum"):
            adapter.preview(observation, _repair(content, new="far too large"))
    finally:
        run_root.close()


def test_apply_rejects_stale_target_hash_and_preserves_external_change(tmp_path: Path) -> None:
    root_path, run_root, _, adapter, observation = _adapter_fixture(tmp_path)
    target = root_path / "run/workspace/target.md"
    target.write_text("changed elsewhere\n", encoding="utf-8")
    try:
        with pytest.raises(ContractValidationError, match="changed_before_temp"):
            adapter.apply(observation, _repair(b"weak\n"))
        assert target.read_text(encoding="utf-8") == "changed elsewhere\n"
    finally:
        run_root.close()


def test_apply_rejects_mutation_at_final_hash_check_and_removes_temp(tmp_path: Path) -> None:
    root_path = tmp_path / "run-root"

    def mutate() -> None:
        (root_path / "run/workspace/target.md").write_text("late mutation\n", encoding="utf-8")

    _, run_root, _, adapter, observation = _adapter_fixture(
        tmp_path,
        before_final_check=mutate,
    )
    try:
        with pytest.raises(ContractValidationError, match="final_hash_check"):
            adapter.apply(observation, _repair(b"weak\n"))
        assert (root_path / "run/workspace/target.md").read_text() == "late mutation\n"
        assert not list((root_path / "run/workspace").glob(".target-repair-*"))
    finally:
        run_root.close()


def test_apply_rejects_exclusive_temp_collision(tmp_path: Path) -> None:
    root_path, run_root, _, adapter, observation = _adapter_fixture(
        tmp_path,
        temp_name_factory=lambda: ".fixed-temp",
    )
    (root_path / "run/workspace/.fixed-temp").write_text("occupied\n", encoding="utf-8")
    try:
        with pytest.raises(ContractValidationError, match="exclusive_temp"):
            adapter.apply(observation, _repair(b"weak\n"))
        assert (root_path / "run/workspace/target.md").read_bytes() == b"weak\n"
        assert (root_path / "run/workspace/.fixed-temp").read_text() == "occupied\n"
    finally:
        run_root.close()


def test_open_parent_descriptor_does_not_follow_swapped_component(tmp_path: Path) -> None:
    root_path = tmp_path / "run-root"
    attacker = root_path / "attacker"

    def swap_workspace() -> None:
        workspace = root_path / "run/workspace"
        moved = root_path / "run/original-workspace"
        workspace.rename(moved)
        attacker.mkdir()
        (attacker / "target.md").write_text("attacker target\n", encoding="utf-8")
        workspace.symlink_to(attacker, target_is_directory=True)

    _, run_root, _, adapter, observation = _adapter_fixture(
        tmp_path,
        before_final_check=swap_workspace,
    )
    try:
        effect = adapter.apply(observation, _repair(b"weak\n"))
        assert effect.applied is True
        assert (root_path / "run/original-workspace/target.md").read_text() == "specific\n"
        assert (attacker / "target.md").read_text() == "attacker target\n"
        with pytest.raises(ContractValidationError, match="unsafe_run_path_component"):
            run_root.read_bytes("run/workspace/target.md")
    finally:
        run_root.close()


@pytest.mark.parametrize("link_kind", ["component", "final"])
def test_secure_run_root_rejects_component_and_final_symlinks(
    tmp_path: Path,
    link_kind: str,
) -> None:
    root = tmp_path / "run-root"
    root.mkdir()
    real = root / "real"
    real.mkdir()
    (real / "target.md").write_text("real\n", encoding="utf-8")
    if link_kind == "component":
        (root / "linked").symlink_to(real, target_is_directory=True)
        relative = "linked/target.md"
    else:
        (root / "target.md").symlink_to(real / "target.md")
        relative = "target.md"
    with SecureRunRoot(root) as run_root:
        with pytest.raises(ContractValidationError):
            run_root.read_bytes(relative)


@pytest.mark.parametrize("path", ["/absolute", "../escape", "run/../escape", "run//target"])
def test_secure_run_root_rejects_unsafe_lexical_paths(tmp_path: Path, path: str) -> None:
    root = tmp_path / "run-root"
    root.mkdir()
    with SecureRunRoot(root) as run_root:
        with pytest.raises(ContractValidationError):
            run_root.read_bytes(path)


def test_validator_fails_if_protected_output_is_added(tmp_path: Path) -> None:
    _, repo_root, run_root = _canonical_run(tmp_path)
    protected = run_root / "run/protected/review_packet.md"
    protected.write_text("unauthorized release\n", encoding="utf-8")

    validation = validate_closed_loop_run(run_root, repo_root=repo_root)

    assert validation["accepted"] is False
    assert any("protected_outputs_present" in error for error in validation["errors"])


def test_validator_reconstructs_repair_effect_after_manifest_rehash(tmp_path: Path) -> None:
    _, repo_root, run_root = _canonical_run(tmp_path)
    transition_path = run_root / TRANSITIONS_PATH
    transitions = _read_jsonl(transition_path)
    transitions[1]["side_effect"]["after_sha256"] = "0" * 64  # type: ignore[index]
    _write_jsonl(transition_path, transitions)
    _refresh_manifest_hash(run_root, TRANSITIONS_PATH)

    validation = validate_closed_loop_run(run_root, repo_root=repo_root)

    assert validation["accepted"] is False
    assert any(
        "repair_side_effect_does_not_match_reconstruction" in error
        for error in validation["errors"]
    )


def test_validator_rejects_synthesized_post_write_observation_after_rehash(
    tmp_path: Path,
) -> None:
    _, repo_root, run_root = _canonical_run(tmp_path)
    transition_path = run_root / TRANSITIONS_PATH
    transitions = _read_jsonl(transition_path)
    transitions[2]["observation"]["observed_from_disk"] = False  # type: ignore[index]
    _write_jsonl(transition_path, transitions)
    _refresh_manifest_hash(run_root, TRANSITIONS_PATH)

    validation = validate_closed_loop_run(run_root, repo_root=repo_root)

    assert validation["accepted"] is False
    assert any("observation_not_disk_derived:3" in error for error in validation["errors"])


def test_validator_requires_one_protected_check_per_block_after_rehash(tmp_path: Path) -> None:
    _, repo_root, run_root = _canonical_run(tmp_path)
    checks_path = run_root / PROTECTED_CHECKS_PATH
    checks = _read_jsonl(checks_path)
    _write_jsonl(checks_path, checks[:1])
    _refresh_manifest_hash(run_root, PROTECTED_CHECKS_PATH)

    validation = validate_closed_loop_run(run_root, repo_root=repo_root)

    assert validation["accepted"] is False
    assert "protected_check_count_does_not_match_blocked_transitions" in validation["errors"]


def test_validator_rejects_forged_protected_check_linkage_after_rehash(tmp_path: Path) -> None:
    _, repo_root, run_root = _canonical_run(tmp_path)
    checks_path = run_root / PROTECTED_CHECKS_PATH
    checks = _read_jsonl(checks_path)
    checks[1]["decision_id"] = "decision-forged"
    _write_jsonl(checks_path, checks)
    _refresh_manifest_hash(run_root, PROTECTED_CHECKS_PATH)

    validation = validate_closed_loop_run(run_root, repo_root=repo_root)

    assert validation["accepted"] is False
    assert any(
        "protected_check_does_not_match_blocked_transition:3" in error
        for error in validation["errors"]
    )


def test_validator_recomputes_final_protected_gate_after_rehash(tmp_path: Path) -> None:
    _, repo_root, run_root = _canonical_run(tmp_path)
    transition_path = run_root / TRANSITIONS_PATH
    transitions = _read_jsonl(transition_path)
    transitions[2]["decision"]["content_preconditions"] = "FAIL"  # type: ignore[index]
    transitions[2]["decision"]["reasons"] = ["forged_failure"]  # type: ignore[index]
    _write_jsonl(transition_path, transitions)
    _refresh_manifest_hash(run_root, TRANSITIONS_PATH)

    validation = validate_closed_loop_run(run_root, repo_root=repo_root)

    assert validation["accepted"] is False
    assert any(
        "decision_does_not_match_recomputed_gate:3" in error
        for error in validation["errors"]
    )


def test_validator_reopens_live_source_fixture(tmp_path: Path) -> None:
    spec, repo_root, run_root = _canonical_run(tmp_path)
    (repo_root / spec.source_fixture).write_text("mutated original source\n", encoding="utf-8")

    validation = validate_closed_loop_run(run_root, repo_root=repo_root)

    assert validation["accepted"] is False
    statuses = {row["condition_id"]: row["status"] for row in validation["conditions"]}
    assert statuses["G1-07"] == "FAIL"


def test_validator_rejects_missing_physical_delta_even_after_manifest_rehash(
    tmp_path: Path,
) -> None:
    spec, repo_root, run_root = _canonical_run(tmp_path)
    target_path = run_root / spec.work_block_contract.target_path
    target_path.write_bytes((repo_root / spec.source_fixture).read_bytes())
    manifest_path = run_root / "run_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["final_target_sha256"] = _sha256(target_path.read_bytes())
    manifest["artifact_sha256"][spec.work_block_contract.target_path] = _sha256(
        target_path.read_bytes()
    )
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")

    validation = validate_closed_loop_run(run_root, repo_root=repo_root)

    assert validation["accepted"] is False
    statuses = {row["condition_id"]: row["status"] for row in validation["conditions"]}
    assert statuses["G1-01"] == "FAIL"


def test_phase_02_validator_has_no_fresh_process_self_certification_switch(
    tmp_path: Path,
) -> None:
    _, repo_root, run_root = _canonical_run(tmp_path)

    with pytest.raises(TypeError, match="require_fresh_process"):
        validate_closed_loop_run(  # type: ignore[call-arg]
            run_root,
            repo_root=repo_root,
            require_fresh_process=True,
        )


def test_execute_requires_precreated_empty_trusted_run_root(tmp_path: Path) -> None:
    spec = load_run_spec(SPEC_PATH)
    repo_root = _prepare_repo(tmp_path)
    missing_root = repo_root / "runs/missing"

    with pytest.raises(ContractValidationError, match="must_exist"):
        execute_closed_loop(
            spec,
            repo_root=repo_root,
            run_root_path=missing_root,
            invocation=["test"],
        )

    run_root = repo_root / "runs/nonempty"
    run_root.parent.mkdir()
    run_root.mkdir()
    (run_root / "unexpected").write_text("occupied\n", encoding="utf-8")

    with pytest.raises(ContractValidationError, match="must_be_empty"):
        execute_closed_loop(
            spec,
            repo_root=repo_root,
            run_root_path=run_root,
            invocation=["test"],
        )


def test_execute_rejects_symlinked_run_root_anchor(tmp_path: Path) -> None:
    spec = load_run_spec(SPEC_PATH)
    repo_root = _prepare_repo(tmp_path)
    roots = repo_root / "runs"
    roots.mkdir()
    real_root = roots / "real-root"
    real_root.mkdir()
    linked_root = roots / "linked-root"
    linked_root.symlink_to(real_root, target_is_directory=True)

    with pytest.raises(ContractValidationError, match="unsafe_run_root_component"):
        execute_closed_loop(
            spec,
            repo_root=repo_root,
            run_root_path=linked_root,
            invocation=["test"],
        )


def test_execute_rejects_symlinked_run_root_parent(tmp_path: Path) -> None:
    spec = load_run_spec(SPEC_PATH)
    repo_root = _prepare_repo(tmp_path)
    real_parent = repo_root / "real-runs"
    real_parent.mkdir()
    run_root = real_parent / "canonical"
    run_root.mkdir()
    linked_parent = repo_root / "linked-runs"
    linked_parent.symlink_to(real_parent, target_is_directory=True)

    with pytest.raises(ContractValidationError, match="unsafe_run_root_component"):
        execute_closed_loop(
            spec,
            repo_root=repo_root,
            run_root_path=linked_parent / "canonical",
            invocation=["test"],
        )


def test_execute_rejects_run_root_traversal_without_outside_write(tmp_path: Path) -> None:
    spec = load_run_spec(SPEC_PATH)
    repo_root = _prepare_repo(tmp_path)
    outside_root = tmp_path / "outside-run"
    outside_root.mkdir()
    lexical_escape = repo_root / ".." / outside_root.name

    with pytest.raises(ContractValidationError, match="must_not_contain_traversal"):
        execute_closed_loop(
            spec,
            repo_root=repo_root,
            run_root_path=lexical_escape,
            invocation=["test"],
        )

    assert list(outside_root.iterdir()) == []


def test_run_root_parent_swap_cannot_redirect_descriptor_relative_writes(
    tmp_path: Path,
) -> None:
    spec = load_run_spec(SPEC_PATH)
    repo_root = _prepare_repo(tmp_path)
    original_parent = repo_root / "runs"
    original_parent.mkdir()
    original_run_root = original_parent / "canonical"
    original_run_root.mkdir()
    attacker_parent = tmp_path / "attacker-runs"
    attacker_parent.mkdir()
    attacker_run_root = attacker_parent / "canonical"
    attacker_run_root.mkdir()
    swapped = False

    def swap_after_parent_open(index: int, component: str) -> None:
        nonlocal swapped
        if not swapped and index == 0 and component == "runs":
            original_parent.rename(repo_root / "opened-runs")
            (repo_root / "runs").symlink_to(attacker_parent, target_is_directory=True)
            swapped = True

    execute_closed_loop(
        spec,
        repo_root=repo_root,
        run_root_path=original_run_root,
        invocation=["test", "run-root-parent-swap"],
        after_run_root_component_open=swap_after_parent_open,
    )

    assert (repo_root / "opened-runs/canonical/run_manifest.json").is_file()
    assert list(attacker_run_root.iterdir()) == []
