"""Protect source-pinned benchmark prompts from task-label leakage."""

import json

import pytest

from run_model import index_tools, render_prompt


TASK_IDS = {"BF02-A", "BF02-B", "RA01-A", "RA01-B", "RA02-A", "RA02-B"}


def task(task_id, tool):
    return {"id": task_id, "tool": tool, "prompt": "Question\nRead the source."}


def test_envelope_prompt_removes_task_id_and_preserves_evidence_fields():
    envelope = {
        "schema_version": "aipostdoc_tool_evidence_envelope.v1",
        "task_id": "RA01-A",
        "source_references": [{"source_id": "ra_consumer_tests", "line_range": "40-50"}],
        "tool_result": {"status": "ambiguous_paper", "papers": [{"paper_id": "version_one"}]},
        "field_index": {"status": ["/tool_result/status"]},
    }
    record = {
        "id": "RA01-A",
        "tool": "researchassistant_source_lookup",
        "output": json.dumps(envelope),
    }

    prompt, visible = render_prompt(task("RA01-A", record["tool"]), record, TASK_IDS)
    rendered = json.loads(visible)

    assert "RA01-A" not in prompt
    assert "task_id" not in rendered
    assert rendered["tool_result"] == envelope["tool_result"]
    assert rendered["source_references"] == envelope["source_references"]
    assert rendered["field_index"] == envelope["field_index"]


def test_researchassistant_prompt_removes_case_path_but_keeps_lookup_result():
    result = {
        "status": "ambiguous_paper",
        "library_root": "/tmp/fixture/RA01-A",
        "papers": [{"paper_id": "version_one"}, {"paper_id": "version_two"}],
    }
    record = {
        "id": "RA01-A",
        "tool": "researchassistant_source_lookup",
        "output": json.dumps(result),
    }

    prompt, visible = render_prompt(task("RA01-A", record["tool"]), record, TASK_IDS)

    assert "RA01-A" not in prompt
    assert "/tmp/fixture" not in visible
    assert json.loads(visible)["papers"] == result["papers"]


def test_researchassistant_nested_lookups_remove_both_case_paths():
    result = {
        "base_identifier": {
            "status": "ambiguous_paper",
            "library_root": "/tmp/fixture/RA01-B",
            "papers": [{"paper_id": "version_one"}, {"paper_id": "version_two"}],
        },
        "explicit_v2": {
            "status": "passages",
            "library_root": "/tmp/fixture/RA01-B",
            "paper": {"paper_id": "version_two"},
        },
    }
    record = {
        "id": "RA01-B",
        "tool": "researchassistant_source_lookup",
        "output": json.dumps(result),
    }

    prompt, visible = render_prompt(task("RA01-B", record["tool"]), record, TASK_IDS)
    rendered = json.loads(visible)

    assert "RA01-B" not in prompt
    assert "/tmp/fixture" not in visible
    assert rendered["base_identifier"]["papers"] == result["base_identifier"]["papers"]
    assert rendered["explicit_v2"]["paper"] == result["explicit_v2"]["paper"]


def test_unrecognized_case_id_in_tool_result_fails_closed():
    record = {
        "id": "BF02-A",
        "tool": "mathdevmcp",
        "output": json.dumps({"note": "unexpected BF02-A label"}),
    }

    with pytest.raises(ValueError, match="Case ID in rendered prompt"):
        render_prompt(task("BF02-A", "mathdevmcp"), record, TASK_IDS)


def test_duplicate_or_missing_tool_records_are_rejected():
    record = {"id": "BF02-A", "tool": "mathdevmcp"}

    with pytest.raises(ValueError, match="exactly one result"):
        index_tools([record, record], {"BF02-A"})
    with pytest.raises(ValueError, match="exactly one result"):
        index_tools([], {"BF02-A"})


def test_tool_route_mismatch_is_rejected():
    record = {"id": "BF02-B", "tool": "mathdevmcp", "output": "{}"}

    with pytest.raises(ValueError, match="Tool route mismatch"):
        render_prompt(task("BF02-A", "mathdevmcp"), record, TASK_IDS)
