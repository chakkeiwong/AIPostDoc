"""Offline replay controls. No model, ResearchAssistant snapshot or ignored work directory."""
from copy import deepcopy
import shutil

import pytest

import replay_review as replay


def test_preserve_passes_regressions_and_unscored_cases_by_identity():
    def row(name, two, six):
        return dict(case_id=name, two=two, six=six)

    before = dict(details=[row("a", False, False), row("b", True, None),
                           row("c", True, False), row("d", True, True)])
    after = dict(details=[row("d", False, False), row("a", True, False), row("b", True, True)])
    paired = replay.pairs(before, after)
    assert paired["two"] == {"lost": 1, "kept_pass": 1, "gained": 1}
    assert paired["six"] == {"lost": 1, "still_failed": 1, "unscored": 1}
    with pytest.raises(ValueError, match="duplicate"):
        replay.pairs(before, dict(details=after["details"] * 2))


def test_replay_rejects_changed_labels_order_and_incomplete_rows():
    tasks = [dict(id=name, prompt="Question " + name, fields={"decision": ["yes", "no"]})
             for name in ("one", "two")]
    rows = [dict(id=t["id"], prompt_sha256=replay.worker.text_hash(t["prompt"]),
                 answer='{"decision":"yes"}', finish_reason="stop",
                 usage=dict(prompt_tokens=6, completion_tokens=5, total_tokens=11)) for t in tasks]
    raw = "".join(replay.compact(row) + "\n" for row in rows)
    meta = dict(status="complete", attempts=2, files={"answers.jsonl": replay.worker.text_hash(raw)},
                inputs_sha256=replay.recorded_hash(tasks))
    assert replay.responses(rows, tasks, meta) == [{"decision": "yes"}] * 2
    altered = deepcopy(rows)
    altered[0]["answer"] = '{"decision":"no"}'
    for bad in (rows[:1], rows[::-1], altered):
        with pytest.raises(ValueError):
            replay.responses(bad, tasks, meta)
    with pytest.raises(ValueError):
        replay.responses(rows, tasks[::-1], meta)


def test_source_audit_rechecks_minimality_and_support_without_changing_original():
    report = replay.report
    topics = {t["id"]: t for t in replay.read_json(report.BANK)["topics"]}
    cases = {}
    for uid, (topic, pages) in enumerate([
        ("sector_origin_scope", [104, 54]), ("sector_origin_scope", [54, 55]),
        ("procurement_clock", [62, 63]), ("industrial_incidence", [1, 7]),
        ("household_labor_rationing", [59, 9]), ("industrial_incidence", [9]),
    ]):
        item = topics[topic]
        answer = report.expected(item, item["variants"][0], pages)
        cases[uid] = dict(topic=topic, variant="base", displayed_pages=pages, **answer)
    audited = replay.audited_keys(cases)
    assert not cases[0]["sufficient"] and audited[0]["sufficient"]
    assert audited[0]["valid_citations"] == [[1, 2]]
    assert [1] not in audited[0]["verdict_paths"] and [2] in audited[0]["verdict_paths"]
    for uid in (1, 2):
        assert cases[uid]["valid_citations"] == [[1, 2]]
        assert audited[uid]["valid_citations"] == [[2]]
    assert [2] in audited[3]["verdict_paths"]
    assert audited[3]["valid_citations"] == [[1]]
    assert not audited[4]["full_evaluable"] and audited[4]["decision_supported"]
    assert not audited[5]["decision_supported"] and audited[5]["valid_citations"] == [[]]
    # Page 104 distinguishes shock origin and customer incidence. It cannot alone
    # support the claim about comparing aggregate multipliers across origins.
    item = topics["sector_origin_scope"]
    for variant in item["variants"]:
        answer = report.expected(item, variant, [104, 54])
        case = dict(topic=item["id"], variant=variant["id"], displayed_pages=[104, 54], **answer)
        result = replay.audited_keys({0: case})[0]
        assert ([1] in result["verdict_paths"]) == (variant["id"] == "scope")
        assert result["valid_citations"] == [[1, 2]]
        single = dict(case, displayed_pages=[104], **report.expected(item, variant, [104]))
        if variant["id"] == "scope":
            assert replay.audited_keys({0: single})[0]["verdict_paths"] == [[1]]
        else:
            # A standalone 104 would change the target. Reject the affected comparison.
            with pytest.raises(ValueError, match="target verdict"):
                replay.audited_keys({0: single})


def test_internal_conflicts_need_no_answer_keys():
    from consistency_audit import reply_conflicts

    unknown = "Neither conclusion follows."
    options = dict(claim="A", conclusions=["A", "B", unknown])
    assert not reply_conflicts(dict(decision="unestablished", evidence=[1], conclusion=unknown),
                               **options)
    # A consistent but factually wrong verdict can pass this structural check.
    assert not reply_conflicts(dict(decision="contradicted", evidence=[1], conclusion="B"), **options)
    assert reply_conflicts(dict(decision="contradicted", evidence=[], conclusion="A"), **options) == [
        "uncited_verdict", "verdict_conclusion_conflict"]
    gap = replay.report.MISSING
    assert not reply_conflicts(dict(gap, evidence=[]), gap_choices=gap)
    binary = dict(gap, decision="supported", evidence=[1], rationale="Definite.", conclusion="Yes.")
    assert reply_conflicts(binary, gap_choices=gap) == ["gap_in_qualification"]
    assert not reply_conflicts(dict(binary, qualification="Only in summer."), gap_choices=gap)


def test_incomplete_and_wrong_contrasts_do_not_pass():
    variants = ("base", "paraphrase", "scope")
    rows = [dict(topic="one", variant=v, decision_supported=True, sufficient=True,
                 errors=[], two=True, six=True) for v in variants]
    assert replay.contrasts(rows, variants)["triple"]["six"] == 1
    rows[1].update(errors=["decision"], two=False, six=False)
    rows[2].update(sufficient=False, six=None)
    result = replay.contrasts(rows, variants)
    assert result["paraphrase"]["decisions"] == 0
    assert result["scope_change"]["two"] == 1
    assert result["triple"]["decisive"] == 1 and result["triple"]["full_context"] == 0
    rows[1].update(decision_supported=False, sufficient=False)
    assert replay.contrasts(rows, variants)["paraphrase"]["decisive"] == 0
    with pytest.raises(ValueError, match="Incomplete"):
        replay.contrasts(rows[:-1], variants)


def test_runs_checked_in_clock_order_with_common_runtime():
    logs = replay.read_json(replay.RESULTS / "manifests.json")
    replay.check_runs(logs)
    logs["reserve-repair"]["start"] = logs["reserve"]["start"]
    with pytest.raises(ValueError, match="Overlapping"):
        replay.check_runs(logs)
    logs = replay.read_json(replay.RESULTS / "manifests.json")
    logs["report-followup"]["decoding"]["seed"] = 5
    with pytest.raises(ValueError, match="runtime"):
        replay.check_runs(logs)


@pytest.mark.skipif(shutil.which("pdftotext") is None, reason="Replay needs Poppler")
def test_tracked_replies_and_both_support_keys():
    stages = replay.replay()
    results = replay.RESULTS
    summary = replay.stage_summary(stages)
    assert summary == replay.read_json(results / "summary.json")
    assert replay.case_table(stages) == (results / "cases.tsv").read_text(encoding="utf-8")
    assert sum(item["n"] for item in summary.values()) == 399
    assert replay.verify_pages(results)["both"]["near2"]["matched"] == 47
    initial = [summary[st] for st in ("fresh", "legacy", "reserve")]
    assert [sum(row[k] for row in initial) for k in ("n", "two", "six", "abstentions")] == [144, 33, 2, 116]
    assert sum(row["by_context"]["decidable"]["six"] for row in initial) == 0
    assert summary["report-copies"]["contrasts"]["triple"]["decisions"] == 1
    assert summary["report-retrieved"]["by_context"]["verdict_only"]["scorable"] == 0
    matched = summary["report-followup"]["matched"]
    assert (matched["after_request"]["n"], matched["after_justified_request"]["n"]) == (7, 1)
    assert (matched["supplied_first"]["two"], matched["followup"]["decisions"]) == (1, 0)
    frozen = replay.replay(frozen=True)
    assert replay.stage_summary(frozen) == replay.read_json(results / "frozen_summary.json")
    for stage in ("report-retrieved", "report-supplied", "report-withheld", "report-followup"):
        changes = []
        for new, old in zip(stages[stage]["details"], frozen[stage]["details"], strict=True):
            assert new["observed"] == old["observed"] and new["two"] == old["two"]
            if new["citations"] != old["citations"]:
                changes.append(new["case_id"])
        if stage == "report-retrieved":
            assert changes == ["sector_origin_scope/base"]
        elif stage == "report-supplied":
            assert set(changes) == {topic + "/" + variant for variant in ("base", "paraphrase", "scope")
                                    for topic in ("sector_origin_scope", "procurement_clock")}
        elif stage == "report-followup":
            assert set(changes) == {"sector_origin_scope/base", "procurement_clock/paraphrase"}
        else:
            assert not changes
    stages["report-followup"]["details"][0]["prior"] = {}
    with pytest.raises(ValueError, match="follow-up"):
        replay.revisions(stages)
