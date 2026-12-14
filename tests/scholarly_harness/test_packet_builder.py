from pathlib import Path

from aipostdoc.scholarly_harness.models import DocumentContract
from aipostdoc.scholarly_harness.packet_builder import build_work_packet
from aipostdoc.scholarly_harness.state_builder import initialize_run
from aipostdoc.scholarly_harness.store import HarnessStore
from aipostdoc.scholarly_harness.tex_structure import index_tex_document


FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "scholarly_harness" / "worker" / "argument_dense.tex"


def test_packet_contains_complete_unit_and_rolling_context(tmp_path: Path) -> None:
    index = index_tex_document(FIXTURE)
    contract = DocumentContract("reader", "purpose", "motivation", "answer", "payoff", "boundary", "no live edit")
    part_ids = [node.node_id for node in index.nodes if node.kind.value == "part"]
    with HarnessStore(tmp_path / "run.sqlite3") as store:
        assert initialize_run(
            store,
            index,
            contract,
            part_obligations={part_id: f"obligation for {part_id}" for part_id in part_ids},
            promises={"promise-1": ("payoff-1",)},
        ).accepted
        units = [node for node in index.nodes if node.kind.value == "section"]
        packet, result = build_work_packet(
            store,
            repo_root=FIXTURE.parent,
            node_id=units[1].node_id,
            packet_kind="diagnosis",
            small_unit_reason="Synthetic fixture uses one section per natural argument turn.",
        )
    assert result.accepted, result.errors
    assert packet["active_unit"]["source"]
    assert packet["rolling_context"]["preceding"]["ending"]
    assert packet["rolling_context"]["following"]["opening"]
    assert packet["parent"]["obligation"]
    assert packet["required_outputs"]["self_assessment_authoritative"] is False

