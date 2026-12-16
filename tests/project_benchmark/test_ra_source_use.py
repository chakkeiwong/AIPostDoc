"""Offline negative controls for the four-claim evidence-use screen."""

from copy import deepcopy
import json

import pytest

import review_source_use
from ra_source_use import (ARMS, KEYS, bank, check_sizes, excerpt, make_prompts,
                           order, text_hash, valid_rows)
from ra_sources import CLAIM, checked_calls, request, validate_result
from run_model import digest, object_sha256


def test_control_reopens_unique_spans_and_only_corrects_checked_math(tmp_path, monkeypatch):
    _, sources, _ = bank()
    page = "prefix\nLHS = X\ns P (Y=y) (25)\nafter"
    monkeypatch.setattr("ra_source_use.pages", lambda *args: [""] * 19 + [page])
    span = dict(page=20, start="LHS", end="(25)")
    source = sources["pearl2009"]
    control = excerpt(tmp_path, source, span)
    assert control["text"] == "LHS = ∑_s P (Y=y) (25)"
    assert control["locator"]["page"] == 20
    for bad in (dict(page=2), dict(start="wrong"), dict(end="X")):
        with pytest.raises(ValueError):
            excerpt(tmp_path, source, dict(span, **bad))
    monkeypatch.setattr("ra_source_use.pages", lambda *args: [""] * 19 + [page * 2])
    with pytest.raises(ValueError, match="ambiguous"):
        excerpt(tmp_path, source, span)


def test_prompt_keeps_controls_and_labels_out_of_search_and_chain():
    _, sources, tasks = bank()
    task = tasks[0]
    source = sources[task["source_id"]]
    ids = [t["id"] for t in tasks]
    calls = [dict(result={"library_root": "/home/example", "hit": i}) for i in range(3)]
    prompts = make_prompts(task, source, calls, [{"text": "unique control phrase"}], ids)
    assert tuple(prompts) == ARMS and prompts["chain"].startswith(prompts["search"] + "\n")
    assert len({s.split("Retrieved research evidence\n")[0] for s in prompts.values()}) == 1
    for name, prompt in prompts.items():
        assert ("unique control phrase" in prompt) == (name == "supplied")
        assert ('"hit":2' in prompt) == (name == "chain")
        assert all(i not in prompt for i in ids) and "/home/" not in prompt
    for leaked in [{"x": ids[2]}, {"must_not_claim": []}, {"answer_key": []}]:
        with pytest.raises(ValueError):
            make_prompts(task, source, calls, [leaked], ids)


def test_doi_and_project_file_are_distinct_and_exact(tmp_path):
    _, sources, _ = bank()
    for source in sources.values():
        path = source["path"]
        identifier = source["citation_identifier"].removeprefix("doi:")
        assert identifier == ("10.1214/09-SS057" if source["source_id"] == "pearl2009" else path)
        card = dict(paper_id="file:" + path, title=source["title"], files={"pdf": path},
                    edition_conflict=False, citation={"identifier": identifier})
        assert validate_result({"paper": card}, source, CLAIM, tmp_path) == card["paper_id"]
        with pytest.raises(ValueError):
            validate_result({"paper": dict(card, citation={"identifier": "other"})},
                            source, CLAIM, tmp_path)


def test_changed_call_file_and_echo_fail_without_reading_key(tmp_path):
    manifest, _, tasks = bank()
    task = tasks[0]
    inputs = tmp_path / "inputs.json"
    calls = tmp_path / "calls.jsonl"
    req = request(task, "ra_search_papers")
    result = {"query": "other request"}
    call = dict(request=req, result=result, request_sha256=object_sha256(req),
                result_sha256=object_sha256(result))
    calls.write_text(json.dumps(dict(id=task["id"], calls=[call])) + "\n")
    pins = {"commit": manifest["commit"]}
    for name in ("tasks.jsonl", "source_manifest.json"):
        (tmp_path / name).write_text("placeholder")
        pins[name] = digest(tmp_path / name)
    inputs.write_text(json.dumps({**pins, "calls.jsonl": "wrong"}))
    kwargs = dict(work=tmp_path, directory=tmp_path, manifest={"library_files": {}},
                  sources={}, tasks=[task])
    with pytest.raises(ValueError, match="Changed calls.jsonl"):
        checked_calls(**kwargs)
    inputs.write_text(json.dumps({**pins, "calls.jsonl": digest(calls)}))
    (tmp_path / "library").mkdir()
    (tmp_path / "library/tasks.jsonl").write_text("placeholder")
    kwargs["sources"] = {task["source_id"]: {"path": "tasks.jsonl", "sha256": pins["tasks.jsonl"]}}
    with pytest.raises(ValueError, match="Wrong ra_search_papers payload"):
        checked_calls(**kwargs)


def test_chatml_and_context_must_agree():
    prompts = {"a": {arm: "claim" for arm in ARMS}}
    chat = "<|im_start|>system\n<|im_end|>\n<|im_start|>user\nclaim<|im_end|>\n<|im_start|>assistant\n"
    sizes = {"a": {arm: dict(prompt_sha256=text_hash("claim"), chatml_sha256=text_hash(chat),
                             prompt_tokens=3455) for arm in ARMS}}
    check_sizes(sizes, prompts)
    for bad in (dict(prompt_tokens=3456), dict(chatml_sha256="bad"), dict(prompt_sha256="bad")):
        changed = deepcopy(sizes)
        changed["a"]["supplied"].update(bad)
        with pytest.raises(ValueError):
            check_sizes(changed, prompts)


def test_pilot_uses_longest_chain_and_verifier_excludes_incomplete_triples():
    sizes = {name: {arm: {"prompt_tokens": n} for arm in ARMS}
             for name, n in [("a", 5), ("b", 8), ("c", 6), ("d", 2)]}
    assert list(order(sizes, "pilot")) == [("b", arm) for arm in ARMS]
    assignments = list(order(sizes, "full"))
    assert len(assignments) == len(set(assignments)) == 12
    answer = dict(evidence_refs=[], decision="unestablished", uncertainties=[], next_check="read")
    assert tuple(answer) == KEYS
    rows = []
    for name, arm in assignments:
        n = sizes[name][arm]["prompt_tokens"]
        rows.append(dict(id=name, condition=arm, prompt_tokens=n, finished=5,
                         answer=json.dumps(answer), finish_reason="stop",
                         usage=dict(prompt_tokens=n, completion_tokens=10, total_tokens=n+10)))
    info = dict(status="complete", phase="full", start=1, deadline=6)
    assert valid_rows(rows, sizes, info) == rows
    for bad in (dict(finish_reason="length"), dict(finished=7),
                dict(usage=dict(prompt_tokens=5, completion_tokens=1, total_tokens=5)),
                dict(answer=json.dumps(answer, sort_keys=True))):
        changed = [*rows[:-1], dict(rows[-1], **bad)]
        with pytest.raises(ValueError):
            valid_rows(changed, sizes, info)
        assert valid_rows(changed, sizes, dict(info, status="partial")) == rows[:-1]
    for short in (rows[:-1], list(reversed(rows)), rows + rows):
        with pytest.raises(ValueError):
            valid_rows(short, sizes, info)


@pytest.mark.parametrize(("phase", "status"), [
    ("pilot", "complete"), ("full", "partial"), ("full", "running")])
def test_master_review_requires_a_complete_full_run(tmp_path, monkeypatch, phase, status):
    monkeypatch.setattr(review_source_use, "build_inputs", lambda *args, **kwargs: {})
    (tmp_path / "manifest.json").write_text(json.dumps(dict(phase=phase, status=status)))
    with pytest.raises(ValueError, match="Missing completed prerequisite"):
        review_source_use.review(tmp_path, tmp_path)


def test_reference_diagnostic_uses_only_citations_and_does_not_join_fragments():
    key = dict(key_quotes=["missing targets", "drop the term"])
    answer = dict(decision="missing targets, page 8", evidence_refs=["Page 11", "drop", "the term"])
    assert review_source_use.reference_details(answer, key) == (["11"], 0)
    answer["evidence_refs"] = ["missing targets, page 6", "missing targets", "drop\nthe term"]
    assert review_source_use.reference_details(answer, key) == (["6"], 2)
