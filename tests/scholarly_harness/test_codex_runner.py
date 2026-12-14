import hashlib
import json
import sys
from pathlib import Path

from aipostdoc.scholarly_harness.codex_runner import build_codex_argv, run_codex


def _packet(path: Path) -> None:
    packet = {"frontier_id": "section-001", "contract": {"reader": "reader"}}
    packet["packet_hash"] = hashlib.sha256(
        json.dumps(packet, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    path.write_text(json.dumps(packet), encoding="utf-8")


def _fake_worker(path: Path, *, mutate: bool = False) -> None:
    mutation = "Path('unauthorized.txt').write_text('mutation')" if mutate else ""
    path.write_text(
        "import json,sys\n"
        "from pathlib import Path\n"
        "args=sys.argv[1:]\n"
        "out=Path(args[args.index('--output-last-message')+1])\n"
        "prompt=sys.stdin.read()\n"
        "packet=json.loads(prompt.split('AUTHORITATIVE_PACKET\\n',1)[1])\n"
        + mutation + "\n"
        "payload={'frontier_id':packet['frontier_id'],'packet_hash':packet['packet_hash'],"
        "'status':'completed','summary':'bounded result','candidate_tex_hash':'tex',"
        "'candidate_pdf_hash':'pdf','verdict':'accepted','findings':[],"
        "'anti_local_test_verdicts':{},'equation_role_verdicts':[],"
        "'parent_contribution_verdict':'verified'}\n"
        "out.write_text(json.dumps(payload))\n",
        encoding="utf-8",
    )


def test_argv_enforces_ephemeral_read_only_verifier(tmp_path: Path) -> None:
    argv = build_codex_argv(
        codex_command=("codex",),
        mode="verifier",
        workdir=tmp_path,
        schema_path=tmp_path / "schema.json",
        output_path=tmp_path / "output.json",
    )
    assert "--ephemeral" in argv
    assert "--strict-config" not in argv
    assert "--ignore-user-config" not in argv
    assert argv[argv.index("--sandbox") + 1] == "read-only"


def test_fake_read_only_verifier_produces_bound_manifest(tmp_path: Path) -> None:
    packet = tmp_path / "packet.json"
    script = tmp_path / "worker.py"
    _packet(packet)
    _fake_worker(script)
    payload, result = run_codex(
        packet_path=packet,
        mode="verifier",
        workdir=tmp_path,
        run_dir=tmp_path / "run",
        codex_command=(sys.executable, str(script)),
        timeout_seconds=10,
    )
    assert result.accepted, result.errors
    assert payload["packet_hash"] == json.loads(packet.read_text())["packet_hash"]
    manifest = json.loads((tmp_path / "run" / "verifier_manifest.json").read_text())
    assert manifest["sandbox"] == "read-only"
    assert manifest["unauthorized_mutations"] == []


def test_read_only_mutation_blocks_frontier_advance(tmp_path: Path) -> None:
    packet = tmp_path / "packet.json"
    script = tmp_path / "worker.py"
    _packet(packet)
    _fake_worker(script, mutate=True)
    _, result = run_codex(
        packet_path=packet,
        mode="verifier",
        workdir=tmp_path,
        run_dir=tmp_path / "run",
        codex_command=(sys.executable, str(script)),
        timeout_seconds=10,
    )
    assert not result.accepted
    assert any("unauthorized worker mutations" in error for error in result.errors)


def test_stale_packet_hash_blocks_before_worker_launch(tmp_path: Path) -> None:
    packet = tmp_path / "packet.json"
    packet.write_text(json.dumps({"frontier_id": "section-001", "packet_hash": "stale"}), encoding="utf-8")
    _, result = run_codex(
        packet_path=packet,
        mode="diagnosis",
        workdir=tmp_path,
        run_dir=tmp_path / "run",
        codex_command=("command-that-must-not-run",),
    )
    assert not result.accepted
    assert result.errors == ("packet hash is stale or invalid",)


def test_nonzero_worker_exit_is_captured_in_manifest(tmp_path: Path) -> None:
    packet = tmp_path / "packet.json"
    script = tmp_path / "fail.py"
    _packet(packet)
    script.write_text("raise SystemExit(7)\n", encoding="utf-8")
    _, result = run_codex(
        packet_path=packet,
        mode="diagnosis",
        workdir=tmp_path,
        run_dir=tmp_path / "run",
        codex_command=(sys.executable, str(script)),
        timeout_seconds=10,
    )
    assert not result.accepted
    assert any("status 7" in error for error in result.errors)
    assert (tmp_path / "run" / "diagnosis_manifest.json").is_file()
