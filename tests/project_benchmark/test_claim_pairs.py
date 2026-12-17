"""No weights or local paper library required."""

import json

import pytest

from claim_pairs import (FORMATS, SPLIT_FIELDS, check_row, check_sizes, isolate_inputs,
                         paired_prompts, schedule, text_hash)
from claim_sources import bank, contexts


def test_pair_has_no_task_labels_or_evidence_changes():
    claims = {"CASE01": "The rule applies.", "CASE02": "The rule does not apply."}
    source = dict(title="A study", version="v2", citation_identifier="file.pdf")
    evidence = {"reader": dict(text="source excerpt"), "metadata": dict(title="A study")}
    prompts = paired_prompts(claims, source, evidence)
    assert len(list(schedule(prompts))) == 8
    assert [arm for _, arm in schedule(prompts)][::2] == ["original", "separate", "separate", "original"]
    for name, group in prompts.items():
        key, condition = name.split("/")
        for p in group.values():
            assert key not in p and p.startswith("Claim: " + claims[key] + "\n")
            assert json.loads(p.split("Retrieved research evidence\n")[1]) == evidence[condition]
    for leak in ["Case01", "<|im_start|>", "/home/local", "key_quotes"]:
        with pytest.raises(ValueError):
            paired_prompts(claims, source, {"reader": dict(text=leak)})


def test_preflight_checks_chat_rendering_and_reserve():
    text = "Sample claim"
    chat = "<|im_start|>system\n<|im_end|>\n<|im_start|>user\nSample claim<|im_end|>\n<|im_start|>assistant\n"
    prompts = {"one": {"original": text}}
    size = dict(prompt_sha256=text_hash(text), chatml_sha256=text_hash(chat), prompt_tokens=3455)
    check_sizes(prompts, {"one": {"original": size}})
    for changes in (dict(chatml_sha256="x"), dict(prompt_tokens=3456), dict(prompt_sha256="x")):
        with pytest.raises(ValueError):
            check_sizes(prompts, {"one": {"original": dict(size, **changes)}})


def test_structural_checks_allow_abstention_but_reject_bad_generation():
    answer = {k: "" for k in SPLIT_FIELDS}
    answer.update(decision="unestablished", uncertainties=["missing fact"])
    size = dict(prompt_tokens=5, prompt_sha256="abc")
    schema = FORMATS["separate"]["schema"]
    row = dict(**size, answer=json.dumps(answer), finish_reason="stop", finished=3,
               usage=dict(prompt_tokens=5, completion_tokens=8, total_tokens=13))
    check_row(row, size, schema, 1, 5)
    for changes in (dict(answer=json.dumps(dict(answer, page=8))), dict(finish_reason="length"),
                    dict(answer=json.dumps(dict(answer, uncertainties=None))), dict(finished=6),
                    dict(answer=json.dumps(answer, sort_keys=True)), dict(prompt_sha256="other"),
                    dict(answer=json.dumps({k: v for k, v in answer.items() if k != "page"}))):
        with pytest.raises(ValueError):
            check_row(dict(row, **changes), size, schema, 1, 5)


def test_control_order_slot_and_reader_projection():
    def entry(word, page):
        return {"text": word, "locator": {"page": page}}

    spans = [entry(word, i) for i, word in enumerate(("rule", "extra", "other"), 1)]
    hits = [dict(entry("one", 1), labels=["hidden"]), entry("two", 1)]
    data = contexts(spans, hits)
    assert [list(p["text"] for p in row["passages"]) for row in data.values()] == [
        ["rule", "extra"], ["extra", "rule"], ["other", "extra"], ["one", "two"]]
    assert all([p["slot"] for p in row["passages"]] == ["1", "2"] for row in data.values())
    assert "hidden" not in str(data)
    for bad in (hits[:1], [hits[0]]*2):
        with pytest.raises(ValueError):
            contexts(spans, bad)


def test_slot_schema_rejects_missing_or_out_of_range_choices():
    schema = FORMATS["select"]["schema"]
    answer = dict(slot="none", decision="unestablished", explanation="Missing rule",
                  uncertainties=[], next_check="Find the rule")
    row = dict(prompt_tokens=1, finish_reason="stop", finished=3,
               usage=dict(prompt_tokens=1, completion_tokens=5, total_tokens=6))
    for slot in ("none", "1", "2", "3", "0", "", 1, None, ["1"]):
        row["answer"] = json.dumps(dict(answer, slot=slot))
        if slot in ("none", "1", "2"):
            check_row(row, dict(prompt_tokens=1), schema, 1, 5)
        else:
            with pytest.raises(ValueError, match="slot"):
                check_row(row, dict(prompt_tokens=1), schema, 1, 5)


def test_all_pair_prompts_keep_claims_independent():
    _, sources, tasks, _ = bank()
    for a, b in zip(tasks[::2], tasks[1::2]):
        claims = {t["id"]: t["claim"] for t in (a, b)}
        evidence = {"first": {"passages": [{"slot": "1", "text": "given words"}]}}
        prompts = paired_prompts(claims, sources[a["source_id"]], evidence, ("separate", "select"))
        for task, other in ((a, b), (b, a)):
            for prompt in prompts[task["id"] + "/first"].values():
                assert task["claim"] in prompt and other["claim"] not in prompt
                assert task["passage_query"] not in prompt and "given words" in prompt


def test_isolation_uses_one_identical_checked_page_for_both_claims():
    source = dict(title="A paper", version="v1", citation_identifier="doi:10/example")
    claims = {"RANG02": "Imputation is required.", "RANG02B": "Imputation is not required."}
    passages = [{"locator": {"page": p}, "text": text, "slot": "hidden"}
                for p, text in ((6, "The full decisive source passage."),
                                (4, "The less decisive passage."))]
    library = {"rangapuram2018": (source, claims,
               {"first": {"passages": passages}, "reader": {"passages": []}})}
    prompts = isolate_inputs(library)
    assert list(prompts) == ["RANG02/single", "RANG02B/single"]
    for arms in prompts.values():
        evidence = json.loads(arms["select"].split("Retrieved research evidence" + chr(10))[1])
        assert evidence == {"passages": [{"locator": {"page": 6},
                                           "text": "The full decisive source passage.", "slot": "1"}]}
        assert arms["separate"] != arms["select"]
