"""Fixture checks need no external tools. Optional checks use the prepared cache."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest


HERE = Path(__file__).resolve().parent
CASES = json.loads((HERE / "questions.json").read_text())
KEY = json.loads((HERE / "key.json").read_text())
OPTIONAL = pytest.mark.skipif(
    not os.getenv("AIPOSTDOC_REUSE_PYTHON"),
    reason="Set AIPOSTDOC_REUSE_PYTHON to exercise pinned upstream files",
)


def run(*args, check=True):
    env = dict(os.environ, CUDA_VISIBLE_DEVICES="-1", OPENBLAS_NUM_THREADS="1")
    return subprocess.run(
        [env.get("AIPOSTDOC_REUSE_PYTHON", sys.executable), "-B", HERE / "compare.py", *args],
        check=check, text=True, capture_output=True, env=env,
    )


def test_cases_change_one_passage_and_keep_options_fixed():
    inputs = {c["id"]: c for c in CASES}
    queries = json.loads((HERE / "assisted_queries.json").read_text())
    assert len(inputs) == len(CASES)
    assert inputs.keys() == KEY.keys() == {f"{k}_{v}" for k in queries for v in "ab"}
    assert json.loads(run("--questions").stdout) == {k: inputs[k + "_a"]["question"] for k in queries}
    for family in queries:
        a, b = inputs[family + "_a"], inputs[family + "_b"]
        assert a["question"] == b["question"]
        assert a["options"] == b["options"] and len(set(a["options"])) == 2
        assert len(set(a["passages"])) == len(set(b["passages"])) == 4
        changes = [i for i, (x, y) in enumerate(zip(a["passages"], b["passages"]), 1) if x != y]
        assert len(changes) == 1
        assert {KEY[c["id"]]["reference_answer"] for c in (a, b)} == {"A", "B"}
        for case in (a, b):
            evidence = KEY[case["id"]]["evidence"]
            assert changes[0] in evidence and len(set(evidence)) == 2
            assert set(evidence) <= {1, 2, 3, 4}


def test_public_export_omits_key_and_counterbalances_options():
    prompts = json.loads(run("--prompts").stdout)
    assert len(prompts) == 2 * len(CASES)
    for c, first, second in zip(CASES, prompts[::2], prompts[1::2]):
        assert first == dict(c, order="ab")
        assert second == dict(c, order="ba", options=c["options"][::-1])


def test_public_search_inputs_and_sqlite_work_in_isolation(tmp_path):
    # No key, upstream files, package installs, or neighboring checkout.
    for name in ("compare.py", "sources.py", "questions.json"):
        shutil.copyfile(HERE / name, tmp_path / name)

    def export(*args):
        return json.loads(subprocess.check_output(
            [sys.executable, "-B", "-S", tmp_path / "compare.py", *args],
            cwd=tmp_path, env=dict(os.environ, RA_REPO=str(tmp_path / "unavailable")),
        ))

    assert export("--records") == [{k: c[k] for k in ("id", "question", "passages")} for c in CASES]
    expected = json.loads((HERE / "baseline.json").read_text())["retrieved"]["sqlite"]
    for c, row in zip(CASES, export("--advice", "sqlite"), strict=True):
        assert row["passages"] == {str(i): c["passages"][i - 1] for i in expected[c["id"]]}


def test_missing_control_retains_only_facts_compatible_with_both_answers():
    sufficient = json.loads(run("--advice", "sufficient").stdout)
    missing = json.loads(run("--advice", "missing").stdout)
    visible = {}
    for c, full, partial in zip(CASES, sufficient, missing, strict=True):
        k = c["id"]
        assert full["id"] == partial["id"] == k
        assert len(full["passages"]) == len(partial["passages"]) == 2
        assert set(map(int, full["passages"])) == set(KEY[k]["evidence"])
        assert len(full["passages"].keys() & partial["passages"].keys()) == 1
        assert set(partial) == set(full) == {"id", "question", "passages", "task"}
        visible[k] = {key: value for key, value in partial.items() if key != "id"}
    for k in visible:
        assert visible[k] == visible[k[:-1] + "b"]


def test_saved_selections_allow_misses_and_reject_bad_records(tmp_path):
    path = tmp_path / "picks.json"
    empty = {k: [] for k in KEY}
    path.write_text(json.dumps(empty))
    args = ["--selections", path, "--advice", "selected"]
    assert all(row["passages"] == {} for row in json.loads(run(*args).stdout))
    for data in [{}, dict(empty, extra=[]), *(dict(empty, seeds_a=picks)
                  for picks in ([1, 2, 3], [0], [1, 1], [True], [5], "1"))]:
        path.write_text(json.dumps(data))
        assert run(*args, check=False).returncode != 0


@OPTIONAL
def test_imported_rankings_reproduce_individual_and_combined_results(tmp_path):
    baseline = json.loads((HERE / "baseline.json").read_text())
    paths = [tmp_path / "ra.json", tmp_path / "guard.json"]
    for name, path in zip(("ra", "guard"), paths):
        path.write_text(json.dumps(baseline["retrieved"][name]))
    result = json.loads(run("--selections", *paths).stdout)
    for label, name in (("first", "ra"), ("second", "guard"),
                        ("first_second", "ra_guard"), ("second_first", "guard_ra")):
        assert result[label] == {"selected": baseline["retrieved"][name],
                                 **baseline["complete_support"][name]}
    prompted = run("--advice", "selected", "--selections", *paths)
    assert json.loads(prompted.stdout) == json.loads(run("--advice", "ra_guard").stdout)


@OPTIONAL
def test_advice_exposes_only_selected_passages():
    baseline = json.loads((HERE / "baseline.json").read_text())
    for args, expected in [
        (["--advice", "ra_guard"], baseline["retrieved"]["ra_guard"]),
        (["--advice", "ra", "--queries", HERE / "assisted_queries.json"],
         baseline["diagnostics"]["manual_queries"]["ra"]["selected"]),
        (["--advice", "all"], {c["id"]: [1, 2, 3, 4] for c in CASES}),
    ]:
        out = json.loads(run(*args).stdout)
        for c, row in zip(CASES, out, strict=True):
            assert set(row) == {"id", "question", "passages", "task"}
            assert row["passages"] == {str(i): c["passages"][i - 1] for i in expected[c["id"]]}


@OPTIONAL
def test_published_scoring_controls_and_offline_replay():
    result = json.loads(run().stdout)
    assert result == json.loads((HERE / "baseline.json").read_text())
    controls = result["answer_controls"]
    assert controls["supplied_key"]["joint"]["cases"] == len(CASES)
    assert controls["false_explanation"] == controls["supplied_key"]
    assert controls["missing_one"]["choice_percent"] == 100
    assert controls["always_A"]["choice_percent"] == 50
    assert controls["reversed"]["choice_percent"] == 0
    for name in ("always_A", "reversed", "missing_one"):
        assert controls[name]["joint"]["pairs"] == 0
    assisted = json.loads(run("--queries", HERE / "assisted_queries.json").stdout)
    assert assisted == result["diagnostics"]["manual_queries"]


@OPTIONAL
def test_external_answers_and_incomplete_controls(tmp_path):
    rows = [
        dict(id=c["id"], order=order, response="A", evidence=[1, 2],
             explanation="Position control", next_action="Inspect source")
        for c in CASES for order in ("ab", "ba")
    ]
    answers = tmp_path / "answers.json"
    answers.write_text(json.dumps(rows))
    assert json.loads(run("--answers", answers).stdout)["choice_percent"] == 50
    for invalid, reason in [
        (rows[1:], "exactly one"),
        (rows + rows[:1], "exactly one"),
        ([dict(rows[0], condition="other")] + rows[1:], "Mixed condition"),
        ([dict(rows[0], evidence=[1, 1])] + rows[1:], "distinct passage"),
        ([dict(rows[0], explanation="")] + rows[1:], "Missing explanation"),
    ]:
        answers.write_text(json.dumps(invalid))
        result = run("--answers", answers, check=False)
        assert result.returncode != 0 and reason in result.stderr
