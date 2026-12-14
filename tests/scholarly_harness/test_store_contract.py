from pathlib import Path

import pytest

from aipostdoc.scholarly_harness.models import DocumentContract
from aipostdoc.scholarly_harness.store import HarnessStore, StoreError
from aipostdoc.scholarly_harness.tex_structure import index_tex_document


FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "scholarly_harness" / "worker" / "argument_dense.tex"


def test_restart_rejects_same_document_with_changed_contract(tmp_path: Path) -> None:
    index = index_tex_document(FIXTURE)
    first = DocumentContract("reader", "purpose", "motivation", "answer", "payoff", "boundary", "no build")
    changed = DocumentContract("different reader", "purpose", "motivation", "answer", "payoff", "boundary", "no build")
    with HarnessStore(tmp_path / "run.sqlite3") as store:
        store.initialize(index, first)
        with pytest.raises(StoreError, match="different document contract"):
            store.initialize(index, changed)
