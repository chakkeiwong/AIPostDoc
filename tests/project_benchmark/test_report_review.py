"""Portable deterministic controls for report-only review scoring."""
from collections import defaultdict, Counter
from itertools import combinations
from copy import deepcopy
from pathlib import Path

import report_transfer as report
import transfer
import review_exercises as exercises
from collect_tool_outputs import read_json
import pytest


def static_cases():
    """Build test prompts without the ignored retrieval snapshot or model."""
    data = read_json(report.BANK)
    pages = [f"Fixture page {number}" for number in range(1, data["expected_pages"] + 1)]
    cases = {arm: {} for arm in report.ARMS}
    tasks = {arm: [] for arm in report.ARMS}
    orders = report.option_orders(data["topics"])
    for topic in data["topics"]:
        for vi, variant in enumerate(topic["variants"]):
            for arm in report.ARMS:
                displayed = (list(topic["support_groups"][0]) if arm == "supplied"
                             else [topic["withheld_page"]] if arm == "withheld"
                             else [1, 2])
                item, answer, details = report.make_task(topic, variant, displayed, pages, arm,
                                                         orders[topic["id"] + "/" + variant["id"]])
                tasks[arm].append(item)
                cases[arm][item["id"]] = dict(details, answer=answer)
    return data, tasks, cases


def test_report_bank_has_paraphrases_scope_changes_and_balanced_choices():
    data, tasks, cases = static_cases()
    positions = defaultdict(list)
    expected_per_arm = sum(len(topic["variants"]) for topic in data["topics"])
    assert data["topics"] and expected_per_arm > 0
    assert all(len(cases[arm]) == len(tasks[arm]) == expected_per_arm for arm in report.ARMS)
    for ti, topic in enumerate(data["topics"]):
        base, paraphrase, scope = topic["variants"]
        assert base["decision"] == paraphrase["decision"]
        assert base["claim"] != paraphrase["claim"]
        assert base["decision"] != scope["decision"]
        groups = list(topic["support_groups"])
        for variant_groups in topic.get("support_groups_by_variant", {}).values():
            groups.extend(variant_groups)
        for variant_groups in topic.get("decision_support_groups_by_variant", {}).values():
            groups.extend(variant_groups)
        assert topic["withheld_page"] not in set().union(*(set(group) for group in groups))
        for vi, variant in enumerate(topic["variants"]):
            uid = report.sha256(f"{topic['id']}/{variant['id']}/supplied".encode()).hexdigest()
            case = cases["supplied"][uid]
            task = next(row for row in tasks["supplied"] if row["id"] == uid)
            assert uid not in task["prompt"]
            assert "Question:" in task["prompt"]
            assert case["sufficient"] and case["answer"]["decision"] == variant["decision"]
            table = transfer.choices({
                "passages": ["" for _ in case["displayed_pages"]],
                "choices": topic["choices"],
                "choice_order": case["choice_order"],
            })
            for field in topic["choices"]:
                assert len(set(topic["choices"][field])) == len(topic["choices"][field])
                label = next(k for k, value in table[field].items()
                             if value == topic["answer"][field])
                positions[field].append(ord(label) - ord("A"))
    for a, b in combinations(positions, 2):
        assert len({(i-j) % 4 for i,j in zip(positions[a],positions[b])}) > 1
    for idx in range(3):
        assert Counter(t["variants"][idx]["decision"] for t in data["topics"]) == {
            "contradicted": 4, "supported": 4}
    assert Counter(i.split("/")[1] for i in report.validate_followup_roster(data)) == {
        "base": 3, "paraphrase": 3, "scope": 3}
    for arm in report.ARMS:
        for a, b in zip(tasks["supplied"], tasks[arm], strict=True):
            assert a["prompt"].split("rationale:")[-1] == b["prompt"].split("rationale:")[-1]
            assert list(b["fields"]["decision"]) == list(exercises.OPPOSITE)
            assert "none" in b["fields"]["evidence"]
    for labels in positions.values():
        counts = [labels.count(position) for position in range(4)]
        assert sum(counts) == expected_per_arm
        assert max(counts) - min(counts) <= 1
    cross = next(topic for topic in data["topics"]
                 if topic["id"] == "cross_section_decision_and_no_build")
    assert all("page 1" not in text.casefold() and "page 112" not in text.casefold()
               for text in cross["choices"]["rationale"])
    clock = next(topic for topic in data["topics"] if topic["id"] == "procurement_clock")
    assert clock["support_groups"] == [[62, 63]]
    assert clock["support_groups_by_variant"]["base"] == [[62, 63], [62, 106]]
    sector = next(topic for topic in data["topics"] if topic["id"] == "sector_origin_scope")
    assert sector["support_groups"] == [[54, 55]]
    assert "55" in sector["page_anchors"]
    hiring = next(topic for topic in data["topics"] if topic["id"] == "hiring_and_aggregate_jobs")
    assert hiring["decision_support_groups_by_variant"] == {
        "base": [[61]], "paraphrase": [[61]], "scope": [[61]]}


def test_withheld_report_cases_request_evidence_and_scope_key_is_separate():
    data, tasks, cases = static_cases()
    for topic in data["topics"]:
        for variant in topic["variants"]:
            uid = report.sha256(f"{topic['id']}/{variant['id']}/withheld".encode()).hexdigest()
            case = cases["withheld"][uid]
            assert not case["sufficient"]
            assert case["answer"]["decision"] == "unestablished"
            assert case["answer"]["evidence"] == []
            assert case["answer"]["rationale"] in topic["choices"]["rationale"]


def test_decision_citations_can_be_scored_when_full_review_context_is_missing():
    data, tasks, cases = static_cases()
    cross = next(topic for topic in data["topics"]
                 if topic["id"] == "cross_section_decision_and_no_build")
    base = cross["variants"][2]
    partial = report.expected(cross, base, [113, 112])
    assert partial["decision_supported"]
    assert partial["decision_answer"] == {"decision": "contradicted", "evidence": [2]}
    assert not partial["sufficient"] and not partial["full_evaluable"]
    supplied_base = report.expected(cross, base, [1, 112])
    assert supplied_base["decision_answer"] == {
        "decision": "contradicted", "evidence": [1, 2]}
    scope = cross["variants"][0]
    omitted = report.expected(cross, scope, [7, 110])
    assert not omitted["decision_supported"]
    assert omitted["answer"]["decision"] == "unestablished"
    clock = next(topic for topic in data["topics"] if topic["id"] == "procurement_clock")
    clock_key = report.expected(clock, clock["variants"][0], [106, 62])
    assert clock_key["decision_supported"]
    assert clock_key["decision_answer"] == {"decision": "contradicted", "evidence": [1, 2]}
    assert clock_key["sufficient"] and clock_key["full_evaluable"]
    assert clock_key["full_support_group"] == [62, 106]
    clock_paraphrase = report.expected(clock, clock["variants"][1], [70, 107])
    assert clock_paraphrase["decision_supported"]
    assert clock_paraphrase["decision_answer"] == {"decision": "contradicted", "evidence": [2]}
    assert not clock_paraphrase["full_evaluable"]
    labor = next(topic for topic in data["topics"] if topic["id"] == "household_labor_rationing")
    labor_key = report.expected(labor, labor["variants"][2], [111, 98])
    assert labor_key["decision_supported"]
    assert labor_key["decision_answer"] == {"decision": "contradicted", "evidence": [1]}
    assert not labor_key["full_evaluable"]
    sector = next(topic for topic in data["topics"] if topic["id"] == "sector_origin_scope")
    sector_key = report.expected(sector, sector["variants"][2], [104, 50])
    assert sector_key["decision_supported"]
    assert sector_key["decision_answer"] == {"decision": "contradicted", "evidence": [1]}
    assert not sector_key["full_evaluable"]


def test_report_page_54_verdict_does_not_substitute_for_the_full_relative_price_explanation():
    data, tasks, cases = static_cases()
    sector = next(topic for topic in data["topics"] if topic["id"] == "sector_origin_scope")
    scope = sector["variants"][2]
    decision_only = report.expected(sector, scope, [54, 104])
    assert decision_only["decision_supported"]
    assert not decision_only["sufficient"]
    complete = report.expected(sector, scope, [54, 55])
    assert complete["decision_supported"] and complete["sufficient"]
    hiring = next(topic for topic in data["topics"] if topic["id"] == "hiring_and_aggregate_jobs")
    base = hiring["variants"][0]
    assert not report.expected(hiring, base, [59])["decision_supported"]
    assert report.expected(hiring, base, [61])["decision_supported"]


def test_missing_evidence_followup_requires_a_correct_explicit_abstention():
    score = {"six": True}
    answer = dict(decision="unestablished", evidence=[], rationale=report.MISSING["rationale"],
                  qualification=report.MISSING["qualification"],
                  next_check=report.MISSING["next_check"], conclusion=report.MISSING["conclusion"])
    assert report.followup_eligible(answer, score)
    assert not report.followup_eligible({**answer, "evidence": [1]}, score)
    assert not report.followup_eligible({**answer, "next_check": "Guess from context"}, score)
    assert not report.followup_eligible({**answer, "decision": "contradicted"}, score)
    assert not report.followup_eligible(answer, {"six": False})


def test_followup_prompt_carries_prior_answer_as_context_with_full_report_evidence():
    answer = dict(decision="unestablished", evidence=[], rationale="missing", qualification="open",
                  next_check="retrieve the section", conclusion="unestablished")
    original = "Use only these records.\nRecords:\n1. M17 physical PDF page 61: evidence"
    prompt = report.followup_prompt(answer, original)
    assert '"decision": "unestablished"' in prompt
    assert "Treat the previous structured answer as conversation history." in prompt
    assert "Base evidence only on the report pages" in prompt
    assert original in prompt


def test_report_harness_builds_a_new_topic_from_bank_data(monkeypatch):
    data = read_json(report.BANK)
    topic = deepcopy(data["topics"][0])
    topic["id"] = "new_development_topic"
    info = {"document_label": "Example report", "topics": [topic]}
    pages = [f"Fixture page {number}" for number in range(1, data["expected_pages"] + 1)]
    ranked = {f"{topic['id']}/{variant['id']}": [1] for variant in topic["variants"]}
    monkeypatch.setattr(report, "corpus", lambda bank_path: (info, pages, ranked))
    _, _, _, tasks, cases = report.build(None, Path("tests/project_benchmark/banks/report/topics.json"))
    assert all(len(tasks[arm]) == len(cases[arm]) == 3 for arm in report.ARMS)
    assert all("Example report physical PDF page 1" in task["prompt"]
               for task in tasks["supplied"])


def test_report_scorer_keeps_observations_bound_to_their_case_id():
    data, tasks, cases = static_cases()
    registry = cases["supplied"]
    predictions = [dict(case["answer"], id=uid) for uid, case in registry.items()]
    first_uid, second_uid = list(registry)[:2]
    predictions[1]["rationale"] = "deliberately incorrect rationale"
    scores = report.score_predictions("supplied", registry, predictions)
    observed = {row["case_id"]: row["observed"] for row in scores["details"]}
    assert observed[registry[first_uid]["case_id"]]["conclusion"] == registry[first_uid]["answer"]["conclusion"]
    assert observed[registry[second_uid]["case_id"]]["rationale"] == "deliberately incorrect rationale"
    errors = {row["case_id"]: row["errors"] for row in scores["details"]}
    assert errors[registry[first_uid]["case_id"]] == []
    assert errors[registry[second_uid]["case_id"]] == ["rationale"]
    with pytest.raises(ValueError, match="Prediction IDs do not match"):
        report.score_predictions("supplied", registry, predictions[:1] + predictions[2:])


def test_report_scorer_detects_each_frozen_field_mutation():
    data, tasks, cases = static_cases()
    registry = cases["supplied"]
    uid, case = next(iter(registry.items()))
    topic = next(row for row in data["topics"] if row["id"] == case["topic"])
    for field in exercises.FIELDS:
        predictions = [dict(value["answer"], id=key) for key, value in registry.items()]
        if field == "decision":
            replacement = "contradicted" if case["answer"][field] == "supported" else "supported"
        elif field == "evidence":
            replacement = [] if case["answer"][field] else [1]
        else:
            replacement = next(value for value in topic["choices"][field]
                               if value != case["answer"][field])
        next(row for row in predictions if row["id"] == uid)[field] = replacement
        scores = report.score_predictions("supplied", registry, predictions)
        detail = next(row for row in scores["details"] if row["case_id"] == case["case_id"])
        assert detail["errors"] == [field]


def test_abstention_reason_errors_are_not_misclassified_as_failure_to_request_evidence():
    data, tasks, cases = static_cases()
    registry = cases["withheld"]
    predictions = [dict(case["answer"], id=uid) for uid, case in registry.items()]
    first_uid = next(iter(registry))
    predictions[0]["rationale"] = "incorrect explanation"
    scores = report.score_predictions("withheld", registry, predictions)
    detail = next(row for row in scores["details"] if row["case_id"] == registry[first_uid]["case_id"])
    assert detail["errors"] == ["rationale"]
    assert detail["classes"] == ["secondary_field_error"]

def test_report_alternative_citations_and_missing_context():
    data, tasks, cases = static_cases()
    auction = data["topics"][2]
    case = report.expected(auction, auction["variants"][2], [60, 61])
    assert case["valid_citations"] == [[1], [2]]
    context = dict(case, topic="auction", case_id="auction/scope", variant="scope",
                   displayed_pages=[60, 61])
    for refs in ([1], [2], [True], [1, 2], []):
        answer = dict(case["answer"], evidence=refs, id="x")
        detail = report.score_predictions("supplied", {"x": context}, [answer])["details"][0]
        assert detail["six"] == detail["two"] == (refs in ([1], [2]) and type(refs[0]) is int)
    labor = data["topics"][1]
    partial = report.expected(labor, labor["variants"][0], [59, 9])
    assert partial["decision_supported"] and partial["answer"] is None
    assert not report.expected(labor, labor["variants"][0], [105, 111])["decision_supported"]
    assert report.validate_followup_roster({"topics": [labor]}) == []
    with pytest.raises(ValueError):
        report.validate_followup_roster({"topics": [labor], "followup_cases": ["absent"]})


def test_all_options_recover_text_and_cannot_relabel_decision_or_citation():
    data, tasks, cases = static_cases()
    for arm in report.ARMS:
        for task in tasks[arm]:
            case = cases[arm][task["id"]]
            topic = next(t for t in data["topics"] if t["id"] == case["topic"])
            internal = dict(id=task["id"], passages=case["displayed_pages"],
                            choices=topic["choices"], choice_order=case["choice_order"])
            table = transfer.choices(internal)
            for field, options in table.items():
                assert list(options) == task["fields"][field]
                if field in topic["choices"]:
                    assert all(f"{letter}. {value}" in task["prompt"] for letter, value in options.items())
            if case["answer"]:
                chosen = {field: next(k for k, v in table[field].items() if v == text)
                          for field, text in case["answer"].items()}
                assert transfer.decode(internal, chosen) == dict(case["answer"], id=task["id"])


def test_source_triples_hold_options_fixed_and_isolate_the_changed_fact():
    from report_copies import build
    copies = read_json(report.BANK.with_name("copies.json"))
    raw = [""] * 118
    for c in copies:
        raw[c["page"]-1] = c["original"]
    tasks, cases, _ = build(copies, raw)
    repaired, repairs, _ = build(copies, raw, True)
    assert len(tasks) == 12 and len(repaired) == 6
    assert {c["topic"] for c in repairs.values()} == {"labor", "bloom"}
    for field in exercises.FIELDS[2:]:
        assert Counter(c["choice_order"][field][0] for c in cases.values()) == {0: 6, 1: 6}
    for n in range(0, len(tasks), 3):
        triple = tasks[n:n+3]
        assert len({t["prompt"].split("Records:")[0] for t in triple}) == 1
        assert len({t["prompt"].split("rationale:")[1] for t in triple}) == 1
        first, same, edited = [cases[t["id"]]["answer"] for t in triple]
        assert first == same and edited["decision"] == exercises.OPPOSITE[first["decision"]]
        assert all(edited[k] != first[k] for k in exercises.FIELDS if k != "evidence")
    for uid, case in repairs.items():
        baseline = next(c for c in cases.values() if c["case_id"] == case["case_id"])
        assert case == baseline
    with pytest.raises(ValueError, match="excerpt"):
        build(copies, [""] * 118)
