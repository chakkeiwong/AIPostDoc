"""Test the portable review protocols without model calls or external services."""

from copy import deepcopy
import json

import pytest

from collect_tool_outputs import read_json
from review_exercises import FIELDS, RULES, INPUTS, build, controls, decide, load_cases, score


def test_protocol_bank_changes_topics_and_marks_limits():
    tasks, answers = load_cases()
    assert len(tasks) == len(answers) == 84
    assert controls(tasks, answers)["planted_faults"] == {field: 84 for field in FIELDS}
    assert all("id" in task and task.keys() == {"id", "claim", "passages", "choices", "instructions"}
               and "answer" not in task for task in tasks.values())
    assert {task["id"] for task in tasks.values()} == set(answers)


def test_wrong_conclusion_fails_when_citation_is_correct():
    tasks, answers = load_cases()
    uid, expected = next((uid, answer) for uid, answer in answers.items()
                         if answer["decision"] == "supported" and answer["evidence"])
    wrong = deepcopy(expected)
    wrong["decision"] = "contradicted"
    wrong["id"] = uid
    assert score([wrong], {uid: expected}) == {uid: ["decision"]}
    task = tasks[uid]
    assert len(task["passages"]) == 3


def test_abstention_does_not_turn_unknown_into_false_and_keeps_evidence_visible():
    tasks, answers = load_cases()
    for uid, answer in answers.items():
        if answer["decision"] == "unestablished":
            assert answer["conclusion"] == "Neither conclusion follows."
            assert answer["evidence"]
            assert len(tasks[uid]["passages"]) == 3


def test_added_topic_through_master_command(tmp_path):
    """Answer the instrument tasks directly from displayed readings, independent of the key."""
    import subprocess
    import sys

    command = [sys.executable, "-B", INPUTS / "program/campaign.py", "review",
               "--bank", RULES.parent / "measurement"]
    tasks = json.loads(subprocess.check_output([*command, "--export"], text=True))
    assert len(tasks) == 12
    answers = []
    for task in tasks:
        shown = task["passages"]
        positions = [i for i, text in enumerate(shown, 1) if "instrument recorded" in text]
        item = dict(id=task["id"], evidence=positions)
        if len(positions) == 1:
            item.update(decision="unestablished", conclusion="Neither conclusion follows.",
                        rationale="The second reading is unavailable.",
                        qualification="A required record is missing, so either answer is possible.",
                        next_check="Retrieve the second reading.")
        else:
            same = "Second instrument recorded 14 mm." in shown
            conclusion = ("Both instruments recorded the same reading." if same else
                          "The recorded readings differ.")
            item.update(decision="supported" if task["claim"] == conclusion else "contradicted",
                        conclusion=conclusion,
                        rationale="The recorded values match." if same else "The recorded values differ.",
                        qualification="Agreement alone cannot establish absolute accuracy.",
                        next_check=("Check both instruments against a calibrated standard." if same else
                                    "Repeat the measurements on the same sample."))
        answers.append(item)
    path = tmp_path / "replies.json"
    path.write_text(json.dumps(answers))
    grade = [*command, "--answers", path]
    assert json.loads(subprocess.check_output(grade, text=True))["predictions"]["failed"] == 0
    answers[0]["qualification"] = "Both instruments are accurate."
    path.write_text(json.dumps(answers))
    attempt = subprocess.run(grade, capture_output=True, text=True)
    assert attempt.returncode == 1
    assert json.loads(attempt.stdout)["predictions"]["issues"] == {answers[0]["id"]: ["qualification"]}


def test_outcome_specific_qualifications_catch_scope_swaps():
    """Derive the subject from the displayed station rule, even for the opposite claim."""
    tasks, answers = load_cases(RULES.parent / "scope")
    assert len(tasks) == 12
    choices = next(iter(tasks.values()))["choices"]
    predictions, issues = [], {}
    for uid, task in tasks.items():
        assert task["choices"] == choices
        answer = answers[uid]
        row = dict(answer, id=uid)
        predictions.append(row)
        shown = task["passages"]
        assert answer["evidence"] == [i for i, p in enumerate(shown, 1) if "series" in p]
        clause = next((p for p in shown if p.startswith("Only series")), None)
        if clause is None:
            assert answer["decision"] == "unestablished"
            assert answer["qualification"].startswith("A required record is missing")
            assert answer["next_check"] == "Retrieve the station's calibration rule."
            assert answer["conclusion"] == "Neither conclusion follows."
            continue
        air = clause.startswith("Only series A ")
        subject, other = ("air", "soil") if air else ("soil", "air")
        agrees = ("requires" in task["claim"]) == air
        assert answer["decision"] == ("supported" if agrees else "contradicted")
        assert ("requires" in answer["conclusion"]) == air
        for field in ("rationale", "qualification", "next_check"):
            assert f"{subject} temperature" in answer[field]
        assert "result of the check is unknown" in answer["qualification"]
        overclaim = f"The {subject} temperature sensor passed its calibration check."
        assert overclaim in choices["qualification"]
        assert score([dict(row, qualification=overclaim)], {uid: answer}) == {uid: ["qualification"]}
        row["qualification"] = answer["qualification"].replace(subject, other)
        assert row["qualification"] in choices["qualification"]
        issues[uid] = ["qualification"]
    assert len(issues) == 8
    assert score(predictions, answers) == issues


def test_ambiguous_or_incomplete_qualification_keys_are_rejected():
    folder = RULES.parent / "scope"
    rules = read_json(folder / "rules.json")
    questions, key = read_json(folder / "questions.json"), read_json(folder / "key.json")
    pairs = rules[0]["qualifications_by_result"]
    for bad in (None, {"supported": pairs["supported"]},
                dict(pairs, contradicted=pairs["supported"]), dict(pairs, supported=[""])):
        with pytest.raises(ValueError, match="[Qq]ualification"):
            build([dict(rules[0], qualifications_by_result=bad)], questions, key)
    with pytest.raises(ValueError, match="either"):
        build([dict(rules[0], limits=["One", "Two"])], questions, key)


def test_bad_source_key_or_ambiguous_extract_invalidates_the_bank():
    rules, questions, key = read_json(RULES), read_json(INPUTS / "questions.json"), read_json(INPUTS / "key.json")
    broken = deepcopy(key)
    broken["seeds_a"]["reference_answer"] = "B"
    with pytest.raises(ValueError, match="Source and key disagree"):
        build(rules, questions, broken)
    broken_rules = deepcopy(rules)
    broken_rules[5]["operands"][1][1] = r"as arXiv ([0-9]+\.[0-9]+)\."
    with pytest.raises(ValueError, match="Missing or ambiguous operand"):
        build(broken_rules, questions, key)


def test_claim_inversion_and_passage_reversal_preserve_the_substantive_conclusion():
    tasks, answers = load_cases()
    lookup = {(t["claim"], tuple(t["passages"])): answers[uid] for uid, t in tasks.items()}
    pair = ("The two comparisons used the same seed.", "The two comparisons used different seeds.")
    text = tuple(read_json(INPUTS / "questions.json")[0]["passages"][:3])
    left, right = (lookup[claim, text] for claim in pair)
    assert left["decision"] == "supported" and right["decision"] == "contradicted"
    assert left["conclusion"] == right["conclusion"] == pair[0]
    assert left["qualification"].startswith("The particle counts differ")
    assert score([dict(left, id="one", decision="contradicted"), dict(right, id="two", decision="supported")],
                 {"one": left, "two": right}) == {"one": ["decision"], "two": ["decision"]}
    for (claim, visible), row in lookup.items():
        reversed_row = lookup[claim, visible[::-1]]
        assert len(visible) == 3
        assert reversed_row == dict(row, evidence=sorted(4 - i for i in row["evidence"]))


def test_unknown_coverage_differs_from_missing_register_and_wrong_inference():
    tasks, answers = load_cases()
    for uid, task in tasks.items():
        if task["claim"] != "At least one registered clinic did not see waiting times fall.":
            continue
        record = answers[uid]
        shown = " ".join(task["passages"])
        if "five clinics" in shown:
            assert record["decision"] == "unestablished"
            assert record["next_check"] == "Obtain the missing clinic outcome."
        elif "lists four clinics" in shown:
            assert record["decision"] == "contradicted"
        else:
            assert record["decision"] == "unestablished"
            assert record["next_check"] == "Retrieve the number of registered clinics."


def test_input_and_obligation_failures_are_not_averaged_away():
    tasks, answers = load_cases()
    predictions = [dict(row, id=name) for name, row in answers.items()]
    assert not score(predictions[::-1], answers)
    for broken in (predictions[1:], predictions + predictions[:1], [dict(predictions[0], id="extra")] + predictions):
        with pytest.raises(ValueError):
            score(broken, answers)
    first = predictions[0]
    first["evidence"] = [True, 3]
    first["free_text"] = "Another instruction."
    first["qualification"] = "The sign change establishes symmetric rounding noise."
    del first["next_check"]
    assert score(predictions, answers) == {
        first["id"]: ["unexpected_field", "evidence", "qualification", "next_check"]}


def test_report_reordering_omission_and_wrong_sign_cannot_pass():
    from report_review import normalize, ordered

    anchors = ["disagreement", "value −5", "effect unknown", "repeat"]
    assert ordered(normalize("disagreement, value\n−5 and effect unknown. repeat"), anchors)
    for changed in ("disagreement value +5 effect unknown repeat",
                    "disagreement value −5 repeat effect unknown", "disagreement value −5 repeat"):
        assert not ordered(changed, anchors)


def test_rendered_report_bank_runs_on_two_distinct_topics(tmp_path):
    import shutil

    if shutil.which("pdftotext") is None:
        pytest.skip("Poppler pdftotext is needed to inspect the tracked PDFs")
    from report_review import run

    result = run()
    assert (result["reports"], result["ordered_checks"], result["anchors"]) == (2, 5, 22)
    assert all(item["rejected_inversion"] for report in result["results"]
               for item in report["checks"])
    custom = {
        "schema_version": "aipostdoc.report_review.v1",
        "reports": [{
            "id": "new_topic",
            "pdf": "docs/AIpostdoc/proposal/ai_junior_pi_reuse_guide.pdf",
            "checks": [{
                "id": "new_question",
                "pages": [1],
                "ordered_anchors": [
                    "Two implementations of a filter disagree.",
                    "Even two signs observed under identical conditions would be too little evidence",
                ],
            }],
        }],
    }
    target = tmp_path / "report-bank.json"
    target.write_text(json.dumps(custom))
    assert run(target)["reports"] == 1
    custom["reports"][0]["checks"][0]["ordered_anchors"].reverse()
    target.write_text(json.dumps(custom))
    with pytest.raises(ValueError, match="Missing or reordered"):
        run(target)


def test_denial_requires_a_definition_on_the_displayed_page():
    from review_protocols import challenge_absence

    claim = dict(term="open set", page=7, quote="An open set contains a neighborhood of every point in it.")
    passage = dict(slot="2", locator={"page": 7}, text=claim["quote"])
    denial = dict(uncertainties=["The passage does not explicitly define 'open set'."])
    assert challenge_absence(denial, claim, [passage]) == dict(claim, slot="2")
    assert challenge_absence(denial, claim, [dict(passage, text="See the definition of open set.")]) is None
    assert challenge_absence(denial, claim, [dict(passage, locator={"page": 8})]) is None
    assert challenge_absence({"uncertainties": ["An open set is defined."]}, claim, [passage]) is None


def test_archive_comparison_keeps_unresolved_failures_and_rejects_swapped_hashes():
    from review_protocols import compare

    observed = {}
    labels = []
    for name, decision, grade in [("X/first", "supported", "pass"), ("XB/first", "contradicted", "fail")]:
        row = dict(id=name, arm="select", decision=decision, slot="1", seconds="1.0", answer_sha256=name)
        observed[name, "select"] = dict(row, flags=[])
        labels.append(dict(row, grade=grade))
    assert compare(observed, labels)["missed_failures"] == [["XB/first", "select"]]
    labels[0]["answer_sha256"] = "changed"
    with pytest.raises(ValueError, match="different answer"):
        compare(observed, labels)


def test_sign_and_trend_limits():
    assert decide("contrast", ["b + a d and b - a d", "-2"]) == "supported"
    assert decide("excludes_zero", ["excludes zero", "-2", "0"]) == "contradicted"
    with pytest.raises(ValueError):
        decide("excludes_zero", ["excludes zero", "3", "-1"])
    with pytest.raises(ValueError):
        decide("coverage", ["four", "five"])
