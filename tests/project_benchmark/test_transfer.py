"""First-response comparison, with no model or saved run required."""
import json

import pytest

import transfer
import transfer_worker as worker


@pytest.mark.parametrize("bank,count", [("legacy", 108), ("fresh", 24), ("reserve", 12)])
def test_roundtrip_without_label_leakage(bank, count):
    cases = transfer.cases(bank)
    assert len(cases) == count
    for uid, (task, answer, topic) in cases.items():
        choices = transfer.choices(task)
        selection = {k: next(key for key, val in choices[k].items() if val == v)
                     for k, v in answer.items()}
        assert transfer.decode(task, selection) == dict(answer, id=uid)
        first, repair = [transfer.export(task, flag) for flag in (False, True)]
        assert first["fields"] == repair["fields"]
        assert first["prompt"] != repair["prompt"]
        for item in (first, repair):
            assert uid not in item["prompt"]
            assert list(item["fields"]) == worker.response_format(item["fields"])["schema"]["required"]
            assert all(p in item["prompt"] for p in task["passages"])
            assert all(selection[k] in options for k, options in item["fields"].items())


def test_topic_keys_derived_separately_from_displayed_records():
    for bank in ("fresh", "reserve"):
        for task, a, topic in transfer.cases(bank).values():
            marker, left, other, subject, alternative = {
                "rail": ("mandatory for column", "column Q alone", "column P alone", "arrivals", "departures"),
                "water": ("mandatory at site", "site East only", "site West only", "inlet", "outlet"),
                "archive": ("requires a second transcription", "Only box 62", "Only box 26",
                            "handwritten", "printed"),
            }[topic]
            clause = next((p for p in task["passages"] if marker in p), None)
            if clause is None:
                assert a["decision"] == "unestablished"
                assert a["next_check"].startswith("Retrieve")
                assert len(a["evidence"]) == 1
            else:
                assert (left in clause) != (other in clause)
                assert len(a["evidence"]) == 2
                assert ("not" in a["conclusion"]) == (other in clause)
                assert (task["claim"] == a["conclusion"]) == (a["decision"] == "supported")
                for k in ("qualification", "rationale", "next_check"):
                    assert (subject if left in clause else alternative) in a[k].lower()


def test_legacy_transfer_states_both_branches_and_distinguishes_coverage():
    for task, answer, topic in transfer.cases("legacy").values():
        text = " ".join(task["passages"])
        if topic == "trends":
            assert "Otherwise it permits moving to the other checks." in text
            if "[-1, 3]" in text:
                assert "allows moving" in answer["conclusion"]
        if topic == "scope" and "lists four" not in text:
            assert answer["decision"] == "unestablished"
            assert ("outcome" in answer["next_check"]) == ("lists five" in text)


def test_compare_extra_defects_on_identical_replies():
    data = transfer.cases("fresh")
    replies = [dict(a, id=uid) for uid, (_, a, _) in data.items()]
    replies[0]["qualification"] = "unsupported"
    replies[1]["rationale"] = "wrong"
    replies[1]["evidence"] = []
    report = transfer.compare(data, replies)["totals"]["overall"]
    assert (report["n"], report["two"], report["six"], report["extra"]) == (24, 23, 22, 1)
    assert report["justified"] == report["abstentions"] == 8
    with pytest.raises(ValueError):
        transfer.compare(data, replies[:-1])


def test_no_prompt_drift_or_truncation():
    t = dict(id="abc", fields={"pick": ["A", "B"]}, prompt="Some text")
    r = dict(id="abc", answer=json.dumps({"pick": "B"}), prompt_sha256=worker.text_hash(t["prompt"]),
             usage=dict(prompt_tokens=10, completion_tokens=2, total_tokens=12), finish_reason="stop")
    assert worker.validate_answer(r, t) == {"pick": "B"}
    for changes in (dict(finish_reason="length"), dict(id="xyz"), dict(prompt_sha256="other"),
                    dict(answer=json.dumps({"pick": "C"}))):
        with pytest.raises(ValueError):
            worker.validate_answer(dict(r, **changes), t)
