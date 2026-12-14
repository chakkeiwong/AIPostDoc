import importlib.util
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest


SCRIPT = Path(__file__).parents[1] / "scripts" / "audit_bgs_natural_prose_paragraphs.py"
SPEC = importlib.util.spec_from_file_location("audit_bgs_natural_prose_paragraphs", SCRIPT)
AUDIT = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(AUDIT)


def test_source_blocks_split_on_explicit_par(tmp_path):
    source = tmp_path / "sample.tex"
    source.write_text(
        "\\noindent\\textbf{Summary.}\n"
        "\\par\\smallskip\n"
        "Here is the explanation after the displayed box.\n",
        encoding="utf-8",
    )

    blocks = AUDIT.source_blocks(source)

    assert [(row["start_line"], row["end_line"]) for row in blocks] == [(1, 2), (3, 3)]
    assert blocks[0]["source_tex"] == "\\noindent\\textbf{Summary.}\n\\par\\smallskip"
    assert blocks[1]["source_tex"] == "Here is the explanation after the displayed box."


def test_source_blocks_do_not_split_on_display_without_par(tmp_path):
    source = tmp_path / "sample.tex"
    source.write_text(
        "The banker chooses the asset.\n"
        "\\begin{equation}\n"
        "x=1.\n"
        "\\end{equation}\n"
        "This sentence interprets the same paragraph.\n",
        encoding="utf-8",
    )

    blocks = AUDIT.source_blocks(source)

    assert len(blocks) == 1
    assert blocks[0]["start_line"] == 1
    assert blocks[0]["end_line"] == 5


def test_source_blocks_split_prose_around_centered_tikz(tmp_path):
    source = tmp_path / "sample.tex"
    source.write_text(
        "The bank chooses today's portfolio.\n"
        "\\begin{equation}\n"
        "n_{t+1}=R_{t+1}A_t.\n"
        "\\end{equation}\n"
        "The payoff arrives tomorrow.\n"
        "\\begin{center}\n"
        "\\begin{tikzpicture}\n"
        "\\node {date t};\n"
        "\\end{tikzpicture}\n"
        "\\visualcaption{The diagram compares the two dated positions.}\n"
        "\\end{center}\n"
        "Substitute the funding identity.\n"
        "\\begin{align}\n"
        "n_{t+1}&=(R_{t+1}-R_t)A_t.\n"
        "\\end{align}\n",
        encoding="utf-8",
    )

    blocks = AUDIT.source_blocks(source)

    assert [(row["start_line"], row["end_line"]) for row in blocks] == [
        (1, 5),
        (10, 10),
        (6, 11),
        (12, 15),
    ]
    assert blocks[0]["kind_hint"] == "source_block"
    assert blocks[1]["kind_hint"] == "reader_macro"
    assert blocks[2]["kind_hint"] == "structural_center"
    assert blocks[3]["kind_hint"] == "source_block"
    assert AUDIT.block_for_line(blocks, 1)["source_tex"].startswith(
        "The bank chooses"
    )
    assert "\\node" in AUDIT.block_for_line(blocks, 8)["source_tex"]
    assert AUDIT.block_for_line(blocks, 10)["reader_macro"] == "visualcaption"
    assert AUDIT.block_for_line(blocks, 12)["source_tex"].startswith(
        "Substitute the funding identity"
    )


def test_source_blocks_keep_plain_centered_prose_together(tmp_path):
    source = tmp_path / "sample.tex"
    source.write_text(
        "The explanation begins.\n"
        "\\begin{center}\n"
        "A centered sentence.\n"
        "\\end{center}\n"
        "The explanation continues.\n",
        encoding="utf-8",
    )

    blocks = AUDIT.source_blocks(source)

    assert len(blocks) == 1
    assert blocks[0]["start_line"] == 1
    assert blocks[0]["end_line"] == 5


def test_explicit_par_separates_following_macro_from_prose(tmp_path):
    source = tmp_path / "sample.tex"
    source.write_text(
        "\\noindent\\textbf{Summary.}\n"
        "\\par\\smallskip\n"
        "\\readerbox{\n"
        "\\begin{align*}x&=1\\end{align*}\n"
        "}\n"
        "Here is the explanation after the displayed box.\n",
        encoding="utf-8",
    )

    blocks = AUDIT.source_blocks(source)
    explanation = AUDIT.block_for_line(blocks, 6)

    assert explanation is not None
    assert explanation["start_line"] == 6
    assert explanation["end_line"] == 6
    assert explanation["source_tex"] == "Here is the explanation after the displayed box."


def test_list_items_have_non_overlapping_source_ranges(tmp_path):
    source = tmp_path / "sample.tex"
    source.write_text(
        "\\begin{enumerate}\n"
        "\\item First question?\n"
        "\\item Second question?\n"
        "\\end{enumerate}\n",
        encoding="utf-8",
    )

    items = [row for row in AUDIT.source_blocks(source) if row["kind_hint"] == "list_item"]

    assert [(row["start_line"], row["end_line"]) for row in items] == [(2, 2), (3, 4)]
    assert items[0]["source_tex"] == "\\item First question?"
    assert items[1]["source_tex"].startswith("\\item Second question?")


def test_append_event_numbers_preserves_one_paragraph_row():
    row = {
        "event_numbers": [10],
        "hook_source_lines": [88],
        "hook_physical_pages": [20],
        "environments": ["storyturn"],
    }
    group = [
        {
            "number": 11,
            "line": 89,
            "physical_page": 20,
            "env": "minipage",
        },
        {
            "number": 12,
            "line": 93,
            "physical_page": 21,
            "env": "teachingscene",
        },
    ]

    AUDIT.append_event_numbers(row, group)

    assert row["event_numbers"] == [10, 11, 12]
    assert row["hook_source_lines"] == [88, 89, 93]
    assert row["hook_physical_pages"] == [20, 21]
    assert row["environments"] == ["minipage", "storyturn", "teachingscene"]


def test_select_paragraph_ids_is_ordered_and_fail_closed():
    rows = [{"paragraph_id": "P00008"}, {"paragraph_id": "P00009"}]

    assert AUDIT.select_paragraph_ids(rows, ["P00009"]) == [rows[1]]

    try:
        AUDIT.select_paragraph_ids(rows, ["P00009", "P00008"])
    except ValueError as error:
        assert "ledger order" in str(error)
    else:
        raise AssertionError("out-of-order paragraph IDs must fail")


def test_short_prose_beside_equation_stays_on_rendered_page():
    class FakePage:
        def __init__(self, blocks):
            self.blocks = blocks

        def get_text(self, mode=None, sort=False):
            if mode == "blocks":
                return [
                    (0.0, float(index), 500.0, float(index + 1), text)
                    for index, text in enumerate(self.blocks)
                ]
            return " ".join(self.blocks)

    class FakeDocument:
        def __init__(self, pages):
            self.pages = pages

        def __len__(self):
            return len(self.pages)

        def __getitem__(self, index):
            return self.pages[index]

    document = FakeDocument(
        [
            FakePage(
                [
                    "The equations and asset account agree. Now let the central bank "
                    "buy G = 20. The new solution is followed by a displayed equation."
                ]
            ),
            FakePage(["bank deposits and assets central-bank liabilities"]),
        ]
    )

    match = AUDIT.best_rendered_block(
        document,
        1,
        "Now let the central bank buy [math]. The new solution is",
        search_ahead=1,
    )

    assert match["physical_page"] == 1
    assert match["score"] == 1.0


def test_math_placeholder_is_not_a_rendered_matching_token():
    assert AUDIT.token_text("Price [math] rises") == "price rises"


def test_paragraph_split_across_pages_is_assigned_to_opening_page():
    class FakePage:
        def __init__(self, text):
            self.text = text

        def get_text(self, mode=None, sort=False):
            if mode == "blocks":
                return [(0.0, 0.0, 500.0, 1.0, self.text)]
            return self.text

    class FakeDocument:
        def __init__(self, pages):
            self.pages = pages

        def __len__(self):
            return len(self.pages)

        def __getitem__(self, index):
            return self.pages[index]

    source = (
        "The formula makes the physical link visible. Cheaper capital services "
        "lower marginal cost while current investment normally expands later capacity."
    )
    document = FakeDocument(
        [
            FakePage("The formula makes the physical link visible. Cheaper capital services"),
            FakePage(
                "lower marginal cost while current investment normally expands later capacity."
            ),
        ]
    )

    match = AUDIT.best_rendered_block(document, 1, source, search_ahead=1)

    assert match["physical_page"] == 1
    assert match["opening_score"] == 1.0


def test_hard_structure_overrides_reader_macro_hint():
    table = "\\readerbox{\\begin{tabular}{ll}A&B\\\\\\end{tabular}}"

    assert (
        AUDIT.structural_reason(table, {"document", "tabular"}, "reader_macro")
        == "table_or_math_cell"
    )
    assert (
        AUDIT.structural_reason(
            "\\readerbox{A concrete prose explanation.}", {"document"}, "reader_macro"
        )
        is None
    )


def test_optional_headings_and_heading_interfaces_are_structural():
    assert (
        AUDIT.structural_reason(
            "\\chapter[Short title]{Long reader title}", {"document"}
        )
        == "heading_or_document_structure"
    )
    assert (
        AUDIT.structural_reason(
            "\\partopening{A Regime Is a Path, Not a Label}",
            {"document", "minipage"},
            "reader_macro",
        )
        == "heading_or_document_structure"
    )
    assert (
        AUDIT.structural_reason(
            "\\BGSArchiveSection{Which model is being compared?}", {"document"}
        )
        == "heading_or_document_structure"
    )


def test_generated_visual_marker_is_not_prose():
    source = (
        "\\BGSVisualPlacement{P103}\n"
        "\\addcontentsline{toc}{section}{A First-Year Reader Map Before The Equations}"
    )

    assert AUDIT.structural_reason(source, {"tikzpicture"}) == "generated_front_matter"


def test_visual_catalog_extracts_question_and_after_caption(tmp_path):
    catalog = tmp_path / "visual_master_catalog.tex"
    catalog.write_text(
        "\\expandafter\\def\\csname bgsvisual@P001\\endcsname{%\n"
        "  \\BGSVisualQuestion{Which quantity moves?}%\n"
        "  \\BGSVisualFlow{household}{firm}{bank}{central bank}"
        "{The caption explains the complete economic relation.}%\n"
        "}\n",
        encoding="utf-8",
    )

    entries = AUDIT.visual_catalog_entries(catalog)

    assert set(entries) == {"P001"}
    assert entries["P001"]["question"]["plain_text"] == "Which quantity moves?"
    assert (
        entries["P001"]["after"]["plain_text"]
        == "The caption explains the complete economic relation."
    )
    assert entries["P001"]["question"]["source_start_line"] == 2
    assert entries["P001"]["after"]["candidate_tex_anchor"].endswith(":3:argument-5")


def test_visual_placement_events_split_question_diagram_and_caption():
    events = [
        {"number": 1, "physical_page": 19, "env": "samepage"},
        {"number": 2, "physical_page": 19, "env": "tikzpicture"},
        {"number": 3, "physical_page": 19, "env": "tikzpicture"},
        {"number": 4, "physical_page": 19, "env": "samepage"},
        {"number": 5, "physical_page": 19, "env": "minipage"},
    ]

    question, diagram, after = AUDIT.split_visual_placement_events(events)

    assert [row["number"] for row in question] == [1]
    assert [row["number"] for row in diagram] == [2, 3]
    assert [row["number"] for row in after] == [4, 5]


def test_visual_placement_events_allow_diagram_page_break():
    events = [
        {"number": 1, "physical_page": 34, "env": "samepage"},
        {"number": 2, "physical_page": 35, "env": "tikzpicture"},
        {"number": 3, "physical_page": 35, "env": "samepage"},
        {"number": 4, "physical_page": 35, "env": "minipage"},
    ]

    question, diagram, after = AUDIT.split_visual_placement_events(events)

    assert question[0]["physical_page"] == 34
    assert diagram[0]["physical_page"] == 35
    assert after[0]["physical_page"] == 35


def test_visual_placement_events_fail_without_after_caption():
    events = [
        {"number": 1, "physical_page": 19, "env": "samepage"},
        {"number": 2, "physical_page": 19, "env": "tikzpicture"},
    ]

    try:
        AUDIT.split_visual_placement_events(events)
    except ValueError as error:
        assert "after-caption" in str(error)
    else:
        raise AssertionError("a placement without after-caption hooks must fail")


def test_event_groups_keep_declared_visual_placement_across_pages():
    events = [
        {"number": 1, "source_path": "chapter.tex", "line": 10, "physical_page": 34},
        {"number": 2, "source_path": "chapter.tex", "line": 10, "physical_page": 35},
        {"number": 3, "source_path": "chapter.tex", "line": 12, "physical_page": 35},
    ]

    groups = list(AUDIT.event_groups(events, {("chapter.tex", 10)}))

    assert [[row["number"] for row in group] for group in groups] == [[1, 2], [3]]


def test_inventory_fixture_rejects_structural_leak():
    included = [
        {
            "paragraph_id": "P00001",
            "source_path": "chapter.tex",
            "source_start_line": 1,
            "reader_macro": None,
            "source_tex": "\\chapter[Short]{Long}",
            "event_numbers": [1],
            "rendered_match": {"score": 1.0},
        }
    ]

    errors = AUDIT.inventory_fixture_errors(
        [{"number": 1}], included, []
    )

    assert any("structural rows leaked into prose" in error for error in errors)


def test_inventory_fixture_rejects_incomplete_visual_prose_pair():
    errors = AUDIT.inventory_fixture_errors(
        [{"number": 1}],
        [
            {
                "paragraph_id": "P00001",
                "source_path": "visual_master_catalog.tex",
                "source_start_line": 2,
                "reader_macro": "BGSVisualQuestion",
                "source_tex": "\\BGSVisualQuestion{Which quantity moves?}",
                "event_numbers": [1],
                "rendered_match": {"score": 1.0},
            }
        ],
        [],
        visual_stats={
            "placements": 1,
            "included_rows": 1,
            "errors": [],
        },
    )

    assert any("visual placement prose coverage mismatch" in error for error in errors)


@pytest.mark.parametrize("backend", ["missing", "invalid_pdf"])
def test_pdf_inventory_reports_backend_errors(tmp_path, monkeypatch, capsys, backend):
    class FileDataError(RuntimeError):
        pass

    def invalid_pdf(path):
        raise FileDataError("invalid PDF data")

    monkeypatch.setitem(
        sys.modules,
        "fitz",
        None if backend == "missing" else SimpleNamespace(open=invalid_pdf, FileDataError=FileDataError),
    )
    parlog = tmp_path / "document.parlog"
    parlog.write_text("", encoding="utf-8")
    ledger = tmp_path / "ledger.jsonl"
    summary = tmp_path / "summary.json"

    code = AUDIT.main([
        "inventory", "--parlog", str(parlog), "--pdf", str(tmp_path / "document.pdf"),
        "--root", str(tmp_path), "--visual-catalog", str(tmp_path / "catalog.tex"),
        "--output-jsonl", str(ledger), "--summary-json", str(summary),
    ])

    payload = json.loads(capsys.readouterr().out)
    assert code == 1
    assert payload["accepted"] is False
    expected = "fitz" if backend == "missing" else "invalid PDF data"
    assert any(expected in error for error in payload["errors"])
    assert not ledger.exists()
    assert not summary.exists()
