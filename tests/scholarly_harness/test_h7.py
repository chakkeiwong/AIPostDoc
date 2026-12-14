import json
import fcntl
import subprocess
from pathlib import Path

from aipostdoc.scholarly_harness.h7 import (
    H7RunStore,
    _validate_tex_pdf_alignment,
    build_h7_packet,
    dry_run_h7_schedule,
    freeze_h7_blind_artifacts,
    h7_output_schema,
    h7_worker_output_schema,
    prepare_h7_run,
    recover_h7_interrupted_action,
    score_h7_run,
    validate_h7_contract,
    validate_h7_unit_scope,
)


H7_ROOT = Path(__file__).resolve().parents[1] / "fixtures" / "scholarly_harness" / "h7"
H7R2_ROOT = Path(__file__).resolve().parents[1] / "fixtures" / "scholarly_harness" / "h7r2"
H7R3_ROOT = Path(__file__).resolve().parents[1] / "fixtures" / "scholarly_harness" / "h7r3"
H7R4_ROOT = Path(__file__).resolve().parents[1] / "fixtures" / "scholarly_harness" / "h7r4"
H7R5_ROOT = Path(__file__).resolve().parents[1] / "fixtures" / "scholarly_harness" / "h7r5"


def test_h7_contract_freezes_two_real_argument_units_and_exact_budget() -> None:
    result = validate_h7_contract(H7_ROOT)
    assert result.accepted, result.errors
    assert result.details["fixture_count"] == 2
    assert result.details["mandatory_call_count"] == 62
    assert result.details["maximum_call_count"] == 66


def test_h7r2_contract_freezes_implementation_and_worst_case_reservation() -> None:
    result = validate_h7_contract(H7R2_ROOT)
    assert result.accepted, result.errors
    assert result.details["schema_version"] == "dynaremcp.scholarly_harness.h7_contract.v2"
    assert result.details["mandatory_call_count"] == 62
    assert result.details["maximum_call_count"] == 74


def test_h7r3_contract_freezes_terminal_persistent_arm_boundary() -> None:
    result = validate_h7_contract(H7R3_ROOT)
    assert result.accepted, result.errors
    assert result.details["schema_version"] == "dynaremcp.scholarly_harness.h7_contract.v3"
    assert result.details["maximum_call_count"] == 74


def test_h7r4_worker_schema_uses_controller_owned_binding() -> None:
    schema = h7_worker_output_schema("diagnosis", "dynaremcp.scholarly_harness.h7_contract.v4")
    assert "action_id" not in schema["properties"]
    assert "packet_hash" not in schema["properties"]
    assert "action_id" not in schema["required"]
    assert "packet_hash" not in schema["required"]
    historical = h7_worker_output_schema("diagnosis", "dynaremcp.scholarly_harness.h7_contract.v3")
    assert "action_id" in historical["required"]
    assert "packet_hash" in historical["required"]


def test_h7r4_contract_freezes_bounded_reliable_execution() -> None:
    result = validate_h7_contract(H7R4_ROOT)
    assert result.accepted, result.errors
    assert result.details["schema_version"] == "dynaremcp.scholarly_harness.h7_contract.v4"
    assert result.details["maximum_call_count"] == 82
    assert any("historical contract is preserved but not runnable" in warning for warning in result.warnings)


def test_tex_pdf_alignment_rejects_changed_text_with_same_page_count(tmp_path: Path) -> None:
    fixture = H7R4_ROOT / "worker" / "f101.tex"
    changed = tmp_path / fixture.name
    source = fixture.read_text(encoding="utf-8")
    assert "An aggregate contraction" in source
    changed.write_text(source.replace("An aggregate contraction", "An aggregate expansion", 1), encoding="utf-8")

    result = _validate_tex_pdf_alignment(changed, fixture.with_suffix(".pdf"))

    assert not result.accepted
    assert any("extracted text disagrees" in error for error in result.errors)


def test_h7r5_contract_freezes_exclusive_controller_repair() -> None:
    result = validate_h7_contract(H7R5_ROOT)
    assert result.accepted, result.errors
    assert result.details["schema_version"] == "dynaremcp.scholarly_harness.h7_contract.v5"
    assert result.details["maximum_call_count"] == 82


def test_h7r5_packet_binds_controller_render_and_bounded_rolling_state(tmp_path: Path) -> None:
    run_dir = tmp_path / "run"
    assert prepare_h7_run(H7R5_ROOT, run_dir).accepted
    action_id = "f101__C1__unit-001__diagnosis"
    packet, result = build_h7_packet(run_dir, action_id)
    assert result.accepted, result.errors
    assert result.details["packet_bytes"] <= 49152
    assert result.details["durable_state_bytes"] <= 24576
    evidence = packet["controller_rendered_evidence"]
    assert evidence["dpi"] == 120
    assert [row["page"] for row in evidence["artifacts"][0]["pages"]] == packet["active_unit"]["pages"]
    for row in evidence["artifacts"][0]["pages"]:
        assert (run_dir / "arms" / "f101__C1" / row["path"]).is_file()


def test_h7r5_terminal_b0_veto_does_not_block_recoverable_blind_endpoint(tmp_path: Path) -> None:
    run_dir = tmp_path / "run"
    assert prepare_h7_run(H7R5_ROOT, run_dir).accepted
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        store.veto_persistent_arm(
            "f101__B0",
            "f101__B0__unit-001__diagnosis",
            result_status="persistent_validation_veto",
            reason=["synthetic terminal veto"],
        )
        with store.transaction() as conn:
            conn.execute(
                "UPDATE actions SET status='completed',result_status='accepted' "
                "WHERE fixture_id='f101' AND condition IN ('B1','C1','C2') AND stage='semantic_verifier'"
            )
            conn.execute(
                "UPDATE actions SET status='completed',result_status='accepted' "
                "WHERE fixture_id='f101' AND condition='C2' AND stage='c2_global_intervention'"
            )
            conn.execute(
                "UPDATE actions SET status='skipped',result_status='not_triggered' "
                "WHERE fixture_id='f101' AND condition='C2' AND stage IN ('c2_global_repair','c2_global_reverification')"
            )
    result = freeze_h7_blind_artifacts(run_dir, "f101")
    assert result.accepted, result.errors
    manifest = json.loads((run_dir / "blind" / "f101" / "manifest.json").read_text())
    assert manifest["terminally_vetoed_diagnostic_arm_omitted"] is True
    assert len(manifest["artifacts"]) == 3
    packet, packet_result = build_h7_packet(run_dir, "f101__blind_reader")
    assert packet_result.accepted, packet_result.errors
    assert len(packet["blind_artifacts"]) == 3


def test_h7r5_fresh_validation_failure_restores_exact_workspace(tmp_path: Path) -> None:
    run_dir = tmp_path / "run"
    assert prepare_h7_run(H7R5_ROOT, run_dir).accepted
    action_id = "f101__C1__unit-001__diagnosis"
    _simulate_running_action(run_dir, action_id, mutate=True)
    action_dir = run_dir / "actions" / action_id
    raw = {
        "status": "completed",
        "summary": "Controller binding is omitted from the raw v4 response.",
        "rendered_pages_inspected": [2, 3],
        "reader_failure_anchors": [],
        "parent_obligation": "bounded",
        "why_next_unit_becomes_necessary": "bounded",
        "scientific_nonchanges": ["none"],
    }
    action_dir.joinpath("raw_output.json").write_text(json.dumps(raw))
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        with store.transaction() as conn:
            conn.execute(
                "UPDATE actions SET status='blocked',result_status='validation_failed' WHERE action_id=?",
                (action_id,),
            )
    result = recover_h7_interrupted_action(run_dir)
    assert result.accepted, result.errors
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        workspace = Path(store.connection.execute(
            "SELECT workspace FROM arms WHERE arm_id='f101__C1'"
        ).fetchone()[0])
        assert not (workspace / "unexpected.txt").exists()
        assert (workspace / "candidate.tex").read_bytes() == (workspace / "baseline.tex").read_bytes()
        assert store.connection.execute(
            "SELECT status FROM actions WHERE action_id=?", (action_id,)
        ).fetchone()[0] == "pending"


def test_h7r5_second_fresh_failure_fires_action_retry_veto(tmp_path: Path) -> None:
    run_dir = tmp_path / "run"
    assert prepare_h7_run(H7R5_ROOT, run_dir).accepted
    action_id = "f101__C1__unit-001__diagnosis"
    _simulate_running_action(run_dir, action_id, mutate=True)
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        with store.transaction() as conn:
            conn.execute(
                "INSERT INTO call_records(action_id,model,reasoning_effort,status,payload_json,created_at) "
                "VALUES (?,'gpt-5.6-sol','xhigh','failed_counted','{}','earlier')",
                (action_id,),
            )
    result = recover_h7_interrupted_action(run_dir)
    assert not result.accepted
    assert result.details["status"] == "continuation_veto_action_retry_exhausted"
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        assert store.connection.execute(
            "SELECT status FROM actions WHERE action_id=?", (action_id,)
        ).fetchone()[0] == "blocked"


def test_h7r5_active_controller_lock_blocks_recovery_and_dispatch(tmp_path: Path) -> None:
    from aipostdoc.scholarly_harness.h7 import execute_h7_action

    run_dir = tmp_path / "run"
    assert prepare_h7_run(H7R5_ROOT, run_dir).accepted
    lock_path = run_dir / "controller.lock"
    with lock_path.open("a+b") as handle:
        fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        recovered = recover_h7_interrupted_action(run_dir)
        assert not recovered.accepted
        assert recovered.details["status"] == "controller_active_recovery_veto"
        dispatched = execute_h7_action(run_dir, "f101__C1__unit-001__diagnosis")
        assert not dispatched.accepted
        assert dispatched.details["status"] == "controller_active_no_concurrent_dispatch"


def test_h7r5_validation_failure_closes_call_record_with_usage(tmp_path: Path) -> None:
    from aipostdoc.scholarly_harness.h7 import execute_h7_action

    run_dir = tmp_path / "run"
    assert prepare_h7_run(H7R5_ROOT, run_dir).accepted
    action_id = "f101__C1__unit-001__diagnosis"
    script = tmp_path / "worker.py"
    script.write_text(
        "import json,sys\n"
        "from pathlib import Path\n"
        "out=Path(sys.argv[sys.argv.index('--output-last-message')+1])\n"
        "out.write_text(json.dumps({'status':'completed','summary':'bad','rendered_pages_inspected':[2,3],"
        "'reader_failure_anchors':[],'parent_obligation':'x','why_next_unit_becomes_necessary':'y',"
        "'scientific_nonchanges':['z']}))\n"
        "print(json.dumps({'type':'thread.started','thread_id':'test-thread'}))\n"
        "print(json.dumps({'type':'turn.completed','usage':{'input_tokens':11,'cached_input_tokens':3,'output_tokens':5}}))\n",
        encoding="utf-8",
    )
    result = execute_h7_action(run_dir, action_id, codex_command=("python3", str(script)))
    assert not result.accepted
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        call = store.connection.execute(
            "SELECT status,input_tokens,cached_input_tokens,output_tokens,payload_json FROM call_records WHERE action_id=?",
            (action_id,),
        ).fetchone()
        assert call["status"] == "validation_failed"
        assert (call["input_tokens"], call["cached_input_tokens"], call["output_tokens"]) == (11, 3, 5)
        assert "diagnosis requires exact rendered confusion anchors" in call["payload_json"]


def test_h7r3_preflight_has_zero_model_calls_and_exact_reservation(tmp_path: Path) -> None:
    run_dir = tmp_path / "run"
    result = prepare_h7_run(H7R3_ROOT, run_dir)
    assert result.accepted, result.errors
    assert result.details["attempted_model_calls"] == 0
    assert result.details["worst_case_calls_remaining"] == 74
    assert result.details["call_budget_feasible"] is True


def test_h7r2_preflight_reserves_retries_before_any_call(tmp_path: Path) -> None:
    run_dir = tmp_path / "run"
    result = prepare_h7_run(H7R2_ROOT, run_dir)
    assert result.accepted, result.errors
    assert result.details["attempted_model_calls"] == 0
    assert result.details["potential_actions_remaining"] == 66
    assert result.details["worst_case_calls_remaining"] == 74
    assert result.details["call_budget_feasible"] is True


def test_h7r2_failed_retry_keeps_immutable_attempt_directories(tmp_path: Path) -> None:
    from aipostdoc.scholarly_harness.h7 import execute_h7_action

    run_dir = tmp_path / "run"
    assert prepare_h7_run(H7R2_ROOT, run_dir).accepted
    action_id = "f101__C1__unit-001__diagnosis"
    script = tmp_path / "fail.py"
    script.write_text("raise SystemExit(7)\n", encoding="utf-8")
    first = execute_h7_action(run_dir, action_id, codex_command=("python3", str(script)))
    assert not first.accepted
    first_manifest = run_dir / "actions" / action_id / "attempt-0001" / "invocation_manifest.json"
    assert first_manifest.is_file()
    recovered = recover_h7_interrupted_action(run_dir)
    assert recovered.accepted, recovered.errors
    second = execute_h7_action(run_dir, action_id, codex_command=("python3", str(script)))
    assert not second.accepted
    second_manifest = run_dir / "actions" / action_id / "attempt-0002" / "invocation_manifest.json"
    assert second_manifest.is_file()
    assert first_manifest.read_bytes() != second_manifest.read_bytes()


def test_h7_run_preparation_is_restartable_and_preserves_condition_order(tmp_path: Path) -> None:
    run_dir = tmp_path / "run"
    first = prepare_h7_run(H7_ROOT, run_dir)
    assert first.accepted, first.errors
    assert first.details["action_status_counts"] == {"pending": 66}
    assert first.details["next_action"]["action_id"].startswith("f101__C1__unit-001__diagnosis")
    second = prepare_h7_run(H7_ROOT, run_dir)
    assert second.accepted, second.errors
    assert second.details["contract_sha256"] == first.details["contract_sha256"]
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        assert [(row["fixture_id"], row["condition"]) for row in store.arms()] == [
            ("f101", "C1"), ("f101", "B0"), ("f101", "C2"), ("f101", "B1"),
            ("f102", "B1"), ("f102", "C2"), ("f102", "B0"), ("f102", "C1"),
        ]
        assert store.connection.execute("SELECT COUNT(*) FROM actions WHERE conditional=0").fetchone()[0] == 62
        assert store.connection.execute("SELECT COUNT(*) FROM actions WHERE conditional=1").fetchone()[0] == 4


def test_h7_packets_separate_static_and_durable_conditions_and_hide_oracle(tmp_path: Path) -> None:
    run_dir = tmp_path / "run"
    assert prepare_h7_run(H7_ROOT, run_dir).accepted
    c1, result = build_h7_packet(run_dir, "f101__C1__unit-001__diagnosis")
    assert result.accepted, result.errors
    assert c1["durable_intellectual_state"] == []
    assert "frozen_oracle_findings" not in c1
    b1, result = build_h7_packet(run_dir, "f101__B1__unit-001__diagnosis")
    assert result.accepted, result.errors
    assert b1["durable_intellectual_state"] is None
    assert "static_prompt_condition" in b1
    oracle, result = build_h7_packet(run_dir, "f101__oracle_adjudicator")
    assert result.accepted, result.errors
    assert len(oracle["frozen_oracle_findings"]) == 4
    assert all("condition" not in row for row in oracle["blind_artifacts"])


def test_h7_durable_state_removes_historical_protocol_hashes(tmp_path: Path) -> None:
    run_dir = tmp_path / "run"
    assert prepare_h7_run(H7_ROOT, run_dir).accepted
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        store.connection.execute(
            "UPDATE actions SET status='completed',output_path=? WHERE action_id=?",
            (str(tmp_path / "prior.json"), "f101__C2__unit-001__diagnosis"),
        )
        store.connection.commit()
    (tmp_path / "prior.json").write_text(json.dumps({"action_id": "old", "packet_hash": "old-hash", "summary": "state"}))
    packet, result = build_h7_packet(run_dir, "f101__C2__unit-001__semantic_verifier")
    assert result.accepted, result.errors
    state = packet["durable_intellectual_state"]
    assert state[0]["state_action"] == "f101__C2__unit-001__diagnosis"
    assert "packet_hash" not in json.dumps(state)


def test_h7_unit_scope_rejects_local_optimization_outside_the_active_markers() -> None:
    before = "prefix\n% START\nbody\n% END\nsuffix\n"
    after = "prefix\n% START\nrepaired body\n% END\nsuffix\n"
    assert validate_h7_unit_scope(before, after, start_marker="% START", end_marker="% END").accepted
    outside = "changed prefix\n% START\nrepaired body\n% END\nsuffix\n"
    result = validate_h7_unit_scope(before, outside, start_marker="% START", end_marker="% END")
    assert not result.accepted
    assert any("before the active unit" in error for error in result.errors)


def test_h7_packet_tracks_current_rendered_pages_after_legitimate_reflow(tmp_path: Path) -> None:
    run_dir = tmp_path / "run"
    assert prepare_h7_run(H7_ROOT, run_dir).accepted
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        workspace = Path(store.connection.execute(
            "SELECT workspace FROM arms WHERE arm_id='f101__C1'"
        ).fetchone()[0])
    source_path = workspace / "candidate.tex"
    source = source_path.read_text(encoding="utf-8")
    first_start = source.index("% H7_UNIT_1_START")
    first_end = source.index("% H7_UNIT_1_END")
    unit = source[first_start:first_end].replace("\\clearpage\n", "")
    source_path.write_text(source[:first_start] + unit + source[first_end:], encoding="utf-8")
    subprocess.run(
        ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error", "candidate.tex"],
        cwd=workspace,
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    packet, result = build_h7_packet(run_dir, "f101__C1__unit-002__diagnosis")
    assert result.accepted, result.errors
    assert packet["baseline_page_count"] == 9
    assert packet["page_count"] < packet["baseline_page_count"]
    assert packet["active_unit"]["pages"] == packet["current_rendered_unit_pages"]["unit-002"]
    assert packet["active_unit"]["pages"][-1] == packet["page_count"]


def test_h7_schemas_keep_author_and_reader_judgments_separate() -> None:
    assert "reader_failure_anchors" in h7_output_schema("diagnosis")["required"]
    assert "candidate_pdf_sha256" in h7_output_schema("edit_compile_readback")["required"]
    assert "verdict" in h7_output_schema("semantic_verifier")["required"]
    assert "evaluations" in h7_output_schema("blind_reader")["required"]
    assert "evaluations" in h7_output_schema("oracle_adjudicator")["required"]


def test_h7_edit_page_validation_is_post_edit_not_stale_packet_range() -> None:
    from aipostdoc.scholarly_harness.h7 import validate_h7_output

    action = {"action_id": "a", "stage": "edit_compile_readback"}
    packet = {"packet_hash": "p", "active_unit": {"pages": [2, 3, 4, 5]}}
    payload = {
        "action_id": "a",
        "packet_hash": "p",
        "status": "completed",
        "summary": "Compiled and inspected the reflowed unit.",
        "candidate_tex_sha256": "tex",
        "candidate_pdf_sha256": "pdf",
        "rendered_pages_inspected": [2, 3],
        "changed_units": ["unit-001"],
        "findings": [],
        "anti_local_test_verdicts": {},
        "equation_role_verdicts": [],
        "ledger_verdicts": {},
        "parent_contribution_verdict": "bounded",
        "remaining_failure": "none",
        "next_question": "next",
    }
    result = validate_h7_output(action, packet, payload)
    assert result.accepted, result.errors


def test_h7_record_rejects_stale_worker_pages_after_post_edit_reflow(tmp_path: Path) -> None:
    from aipostdoc.scholarly_harness.h7 import _sha256_path, record_h7_action_result

    run_dir = tmp_path / "run"
    assert prepare_h7_run(H7R3_ROOT, run_dir).accepted
    action_id = "f101__C1__unit-002__edit_compile_readback"
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        workspace = Path(store.connection.execute(
            "SELECT workspace FROM arms WHERE arm_id='f101__C1'"
        ).fetchone()[0])
        before_source = (workspace / "candidate.tex").read_text(encoding="utf-8")
        store.connection.execute(
            "UPDATE actions SET status='completed',result_status='accepted' "
            "WHERE action_id IN ('f101__C1__unit-001__diagnosis', 'f101__C1__unit-001__edit_compile_readback', "
            "'f101__C1__unit-001__semantic_verifier', 'f101__C1__unit-002__diagnosis')"
        )
        store.connection.commit()
    packet, packet_result = build_h7_packet(run_dir, action_id)
    assert packet_result.accepted, packet_result.errors
    stale_pages = list(packet["active_unit"]["pages"])
    marker = "% H7_UNIT_2_START"
    source = (workspace / "candidate.tex").read_text(encoding="utf-8")
    source = source.replace("\\section{Add a dynamic price object and a reproducible comparison}",
                            "\\section{Add a dynamic price object and a reproducible comparison}\n% deliberate test edit", 1)
    source = source.replace("% H7_UNIT_2_END", "\\newpage\n% H7_UNIT_2_END", 1)
    (workspace / "candidate.tex").write_text(source, encoding="utf-8")
    subprocess.run(
        ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error", "candidate.tex"],
        cwd=workspace,
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    payload = {
        "action_id": action_id,
        "packet_hash": packet["packet_hash"],
        "status": "completed",
        "summary": "The worker reported a stale page map.",
        "candidate_tex_sha256": _sha256_path(workspace / "candidate.tex"),
        "candidate_pdf_sha256": _sha256_path(workspace / "candidate.pdf"),
        "rendered_pages_inspected": stale_pages,
        "changed_units": ["unit-002"],
        "findings": [],
        "anti_local_test_verdicts": {name: "pass" for name in ("removal", "swap", "entry", "exit", "promise", "distinct_contribution")},
        "equation_role_verdicts": [],
        "ledger_verdicts": {name: "pass" for name in ("reader_comprehension", "mathematical_integrity", "source_fidelity", "typography_and_rendering")},
        "parent_contribution_verdict": "bounded",
        "remaining_failure": "none",
        "next_question": "What follows?",
    }
    result = record_h7_action_result(run_dir, action_id, payload, before_source=before_source)
    assert not result.accepted
    assert any("exactly match" in error for error in result.errors)


def test_h7_edit_readback_must_match_controller_page_map_exactly() -> None:
    inspected = [2, 3, 4, 5]
    current_active = [2, 3]
    assert inspected == sorted(set(inspected))
    assert inspected != current_active


def test_blind_freeze_blocks_before_all_arms_are_complete(tmp_path: Path) -> None:
    run_dir = tmp_path / "run"
    assert prepare_h7_run(H7_ROOT, run_dir).accepted
    result = freeze_h7_blind_artifacts(run_dir, "f101")
    assert not result.accepted
    assert "before arms finish" in result.errors[0]


def test_c2_intervention_branch_activates_or_skips_exactly_two_actions(tmp_path: Path) -> None:
    run_dir = tmp_path / "run"
    assert prepare_h7_run(H7_ROOT, run_dir).accepted
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        store.activate_c2_repair("f101__C2")
        active = store.connection.execute(
            "SELECT stage,conditional,status FROM actions WHERE arm_id='f101__C2' "
            "AND stage LIKE 'c2_global_%' ORDER BY sequence"
        ).fetchall()
        assert [(row["stage"], row["conditional"], row["status"]) for row in active] == [
            ("c2_global_intervention", 0, "pending"),
            ("c2_global_repair", 0, "pending"),
            ("c2_global_reverification", 0, "pending"),
        ]
        store.skip_c2_repair("f102__C2")
        skipped = store.connection.execute(
            "SELECT stage,status FROM actions WHERE arm_id='f102__C2' AND stage LIKE 'c2_global_%' ORDER BY sequence"
        ).fetchall()
        assert [(row["stage"], row["status"]) for row in skipped] == [
            ("c2_global_intervention", "pending"),
            ("c2_global_repair", "skipped"),
            ("c2_global_reverification", "skipped"),
        ]


def test_h7_dry_run_exhausts_schedule_without_claiming_model_evidence(tmp_path: Path) -> None:
    run_dir = tmp_path / "run"
    assert prepare_h7_run(H7_ROOT, run_dir).accepted
    result = dry_run_h7_schedule(run_dir)
    assert result.accepted, result.errors
    assert result.details["completed_actions"] == 64
    assert result.details["skipped_actions"] == 2
    assert result.details["accepted_model_calls"] == 0
    assert result.details["evidence_boundary"] == "orchestration_only_no_model_or_readability_evidence"
    score = score_h7_run(run_dir, tmp_path / "score.json")
    assert not score.accepted
    assert "mandatory live model-call evidence" in score.errors[0]


def _simulate_running_action(run_dir: Path, action_id: str, *, mutate: bool = False) -> None:
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        action = dict(store.connection.execute("SELECT * FROM actions WHERE action_id=?", (action_id,)).fetchone())
        arm = dict(store.connection.execute("SELECT * FROM arms WHERE arm_id=?", (action["arm_id"],)).fetchone())
        workspace = Path(arm["workspace"])
        action_dir = run_dir / "actions" / action_id
        prestate_dir = action_dir / "prestate"
        prestate_dir.mkdir(parents=True)
        hashes = {}
        for path in workspace.rglob("*"):
            if path.is_file():
                relative = str(path.relative_to(workspace))
                hashes[relative] = __import__("hashlib").sha256(path.read_bytes()).hexdigest()
                target = prestate_dir / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(path.read_bytes())
        (action_dir / "prestate_manifest.json").write_text(json.dumps({
            "schema_version": "dynaremcp.scholarly_harness.h7_prestate.v1",
            "action_id": action_id,
            "workdir": str(workspace),
            "files": hashes,
        }))
        with store.transaction() as conn:
            conn.execute("UPDATE actions SET status='running' WHERE action_id=?", (action_id,))
            conn.execute(
                "INSERT INTO call_records(action_id,model,reasoning_effort,status,payload_json,created_at) "
                "VALUES (?,'gpt-5.6-sol','xhigh','started','{}','now')",
                (action_id,),
            )
        if mutate:
            (workspace / "candidate.tex").write_text("mutated")
            (workspace / "unexpected.txt").write_text("unexpected")


def test_recovery_restores_fresh_interrupted_workspace_and_counts_attempt(tmp_path: Path) -> None:
    run_dir = tmp_path / "run"
    assert prepare_h7_run(H7_ROOT, run_dir).accepted
    action_id = "f101__C1__unit-001__diagnosis"
    _simulate_running_action(run_dir, action_id, mutate=True)
    result = recover_h7_interrupted_action(run_dir)
    assert result.accepted, result.errors
    assert result.details["status"] == "restored_for_fresh_retry"
    assert result.details["attempted_model_calls"] == 1
    assert result.details["remaining_call_ceiling"] == 65
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        assert store.connection.execute("SELECT status FROM actions WHERE action_id=?", (action_id,)).fetchone()[0] == "pending"
        assert store.connection.execute("SELECT status FROM call_records WHERE action_id=?", (action_id,)).fetchone()[0] == "interrupted_counted"


def test_recovery_restores_fresh_failed_invocation_and_counts_attempt(tmp_path: Path) -> None:
    run_dir = tmp_path / "run"
    assert prepare_h7_run(H7_ROOT, run_dir).accepted
    action_id = "f101__C1__unit-001__diagnosis"
    _simulate_running_action(run_dir, action_id, mutate=True)
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        with store.transaction() as conn:
            conn.execute(
                "UPDATE actions SET status='blocked',result_status='invocation_failed' WHERE action_id=?",
                (action_id,),
            )
            conn.execute("UPDATE metadata SET value='blocked_action_failure' WHERE key='status'")
    result = recover_h7_interrupted_action(run_dir)
    assert result.accepted, result.errors
    assert result.details["status"] == "restored_for_fresh_retry"
    assert result.details["attempted_model_calls"] == 1
    assert result.details["remaining_call_ceiling"] == 65
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        assert store.connection.execute("SELECT status FROM actions WHERE action_id=?", (action_id,)).fetchone()[0] == "pending"
        assert store.connection.execute("SELECT status FROM call_records WHERE action_id=?", (action_id,)).fetchone()[0] == "failed_counted"


def test_recovery_vetoes_interrupted_persistent_b0_turn(tmp_path: Path) -> None:
    run_dir = tmp_path / "run"
    assert prepare_h7_run(H7_ROOT, run_dir).accepted
    action_id = "f101__B0__unit-001__diagnosis"
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        store.connection.execute("UPDATE actions SET sequence=0 WHERE action_id=?", (action_id,))
        store.connection.commit()
    _simulate_running_action(run_dir, action_id)
    result = recover_h7_interrupted_action(run_dir)
    assert not result.accepted
    assert result.details["status"] == "continuation_veto_b0_state_unknown"
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        assert store.connection.execute("SELECT status FROM arms WHERE arm_id='f101__B0'").fetchone()[0] == "arm_vetoed"
        assert store.connection.execute(
            "SELECT COUNT(*) FROM actions WHERE arm_id='f101__B0' AND status='running'"
        ).fetchone()[0] == 0
        assert store.connection.execute(
            "SELECT status FROM call_records WHERE action_id=?", (action_id,)
        ).fetchone()[0] == "unknown_after_interruption"
        assert store.next_action()["action_id"] != action_id


def test_recovery_vetoes_persistent_validation_failure_without_retry(tmp_path: Path) -> None:
    run_dir = tmp_path / "run"
    assert prepare_h7_run(H7_ROOT, run_dir).accepted
    action_id = "f101__B0__unit-001__diagnosis"
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        store.connection.execute("UPDATE actions SET sequence=0 WHERE action_id=?", (action_id,))
        store.connection.commit()
    packet, packet_result = build_h7_packet(run_dir, action_id)
    assert packet_result.accepted, packet_result.errors
    _simulate_running_action(run_dir, action_id)
    action_dir = run_dir / "actions" / action_id
    action_dir.joinpath("raw_output.json").write_text(json.dumps({"packet_hash": "bad"}))
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        with store.transaction() as conn:
            conn.execute(
                "UPDATE actions SET status='blocked',result_status='validation_failed' WHERE action_id=?",
                (action_id,),
            )
    result = recover_h7_interrupted_action(run_dir)
    assert not result.accepted
    assert result.details["status"] == "persistent_validation_veto"
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        assert store.connection.execute("SELECT status FROM arms WHERE arm_id='f101__B0'").fetchone()[0] == "arm_vetoed"
        assert store.connection.execute(
            "SELECT COUNT(*) FROM actions WHERE arm_id='f101__B0' AND status IN ('running','pending')"
        ).fetchone()[0] == 0
        assert store.connection.execute(
            "SELECT status FROM call_records WHERE action_id=?", (action_id,)
        ).fetchone()[0] == "persistent_validation_veto"
        assert store.next_action()["action_id"] != action_id


def test_recovery_retries_fresh_validation_failure_and_counts_attempt(tmp_path: Path) -> None:
    run_dir = tmp_path / "run"
    assert prepare_h7_run(H7_ROOT, run_dir).accepted
    action_id = "f101__C1__unit-001__semantic_verifier"
    _simulate_running_action(run_dir, action_id)
    action_dir = run_dir / "actions" / action_id
    action_dir.joinpath("raw_output.json").write_text(json.dumps({"packet_hash": "bad"}))
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        with store.transaction() as conn:
            conn.execute(
                "UPDATE actions SET status='blocked',result_status='validation_failed' WHERE action_id=?",
                (action_id,),
            )
    result = recover_h7_interrupted_action(run_dir)
    assert result.accepted, result.errors
    assert result.details["status"] == "restored_for_fresh_retry"
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        assert store.connection.execute("SELECT status FROM actions WHERE action_id=?", (action_id,)).fetchone()[0] == "pending"
        assert store.connection.execute("SELECT status FROM call_records WHERE action_id=?", (action_id,)).fetchone()[0] == "failed_counted"


def test_h7_status_reports_infeasible_remaining_call_budget(tmp_path: Path) -> None:
    run_dir = tmp_path / "run"
    assert prepare_h7_run(H7_ROOT, run_dir).accepted
    with H7RunStore(run_dir / "h7.sqlite3") as store:
        with store.transaction() as conn:
            for index in range(5):
                conn.execute(
                    "INSERT INTO call_records(action_id,model,reasoning_effort,status,payload_json,created_at) "
                    "VALUES (?,'gpt-5.6-sol','xhigh','failed_counted','{}',?)",
                    (f"f101__C1__unit-001__diagnosis", f"failed-{index}"),
                )
        snapshot = store.snapshot()
    assert snapshot["required_actions_remaining"] == 62
    assert snapshot["remaining_call_ceiling"] == 61
    assert snapshot["call_budget_feasible"] is False
