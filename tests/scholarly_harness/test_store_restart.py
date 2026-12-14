from pathlib import Path

import pytest

from aipostdoc.scholarly_harness.models import ArgumentUnitState, DocumentContract, NodeKind
from aipostdoc.scholarly_harness.store import HarnessStore, StoreError
from aipostdoc.scholarly_harness.tex_structure import index_tex_document


FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "scholarly_harness" / "worker" / "equation_dense.tex"


def _contract() -> DocumentContract:
    return DocumentContract(
        reader="Prepared scholarly reader",
        purpose="Explain how evidence discriminates mechanisms.",
        motivation="Aggregate similarity can conceal different mechanisms.",
        answer_target="Identify the evidence that separates adjustment from reallocation.",
        framework_payoff="One state keeps claims and reader transitions comparable.",
        claim_boundary="No scientific correctness or publication claim.",
        no_build_boundary="No live dossier rewrite during harness testing.",
    )


def test_store_restarts_without_losing_frontier(tmp_path: Path) -> None:
    index = index_tex_document(FIXTURE)
    store_path = tmp_path / "run.sqlite3"
    with HarnessStore(store_path) as store:
        store.initialize(index, _contract())
        first = store.next_unaccepted_unit()
        assert first is not None
        work_id = store.begin_work(first["node_id"], allowed_anchors=[first["node_id"]])
        assert store.state(first["node_id"]) == ArgumentUnitState.BASELINE_RENDER_REQUIRED.value
    with HarnessStore(store_path) as reopened:
        assert reopened.active_work()["work_id"] == work_id
        assert reopened.next_unaccepted_unit()["node_id"] == first["node_id"]
        assert reopened.snapshot()["event_count"] == 2


def test_frontier_lock_rejects_easier_later_section(tmp_path: Path) -> None:
    index = index_tex_document(FIXTURE)
    sections = index.ordered(NodeKind.SECTION)
    with HarnessStore(tmp_path / "run.sqlite3") as store:
        store.initialize(index, _contract())
        with pytest.raises(StoreError, match="frontier lock"):
            store.begin_work(sections[1].node_id, allowed_anchors=[sections[1].node_id])

