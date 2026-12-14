from pathlib import Path

from aipostdoc.scholarly_harness.models import NodeKind
from aipostdoc.scholarly_harness.tex_structure import index_tex_document


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "scholarly_harness" / "worker"


def test_index_equation_dense_fixture() -> None:
    index = index_tex_document(FIXTURES / "equation_dense.tex")
    assert len(index.ordered(NodeKind.PART)) == 2
    assert len(index.ordered(NodeKind.SECTION)) == 5
    equations = index.ordered(NodeKind.EQUATION)
    assert [equation.label for equation in equations] == ["eq:accounting", "eq:prices"]
    assert all(equation.parent_id for equation in equations)


def test_stable_ids_survive_prose_change(tmp_path: Path) -> None:
    source = (FIXTURES / "equation_dense.tex").read_text(encoding="utf-8")
    first = tmp_path / "first.tex"
    second = tmp_path / "second.tex"
    first.write_text(source, encoding="utf-8")
    second.write_text(source.replace("The first step", "A careful first step"), encoding="utf-8")
    first_index = index_tex_document(first)
    second_index = index_tex_document(second)
    assert [(node.node_id, node.kind, node.title) for node in first_index.nodes[1:]] == [
        (node.node_id, node.kind, node.title) for node in second_index.nodes[1:]
    ]
    assert first_index.source_hash != second_index.source_hash


def test_include_order_is_expanded_in_place(tmp_path: Path) -> None:
    entry = tmp_path / "main.tex"
    child = tmp_path / "child.tex"
    entry.write_text(
        "\\documentclass{article}\n\\begin{document}\n\\part{Before}\n\\input{child}\n\\part{After}\n\\section{End}\n\\end{document}\n",
        encoding="utf-8",
    )
    child.write_text("\\section{Included}\nIncluded body.\n", encoding="utf-8")
    index = index_tex_document(entry)
    ordered_titles = [node.title for node in index.nodes if node.kind != NodeKind.DOCUMENT]
    assert ordered_titles == ["Before", "Included", "After", "End"]
