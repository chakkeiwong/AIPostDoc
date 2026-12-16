"""Controls for the independent search/chain prompts and evidence replay."""

from copy import deepcopy
import json

import pytest

from ra_chain import check_answer, check_sizes, order, text_hash
from ra_read_options import compare_hit, coverage
from ra_sources import (CLAIM, READ, SEARCH, bank, citation, render, request,
                        validate_result)


def test_doi_suffix_and_arxiv_version_survive_paper_selection():
    doi = "10.1002/1099-1255(200009/10)15:5<447::AID-JAE570>3.0.CO;2-1"
    assert citation({"citation_identifier": "doi:" + doi}) == doi.casefold()
    assert citation({"citation_identifier": "arXiv:1702.02896v6; doi:10.3982/ECTA15732"}) == "arxiv:1702.02896v6"
    task = {"passage_query": "a question", "claim": "a claim"}
    assert request(task, READ)["arguments"]["limit"] == 1
    task["passage_limit"] = 2
    assert request(task, READ)["arguments"]["limit"] == 2
    assert request(task, CLAIM)["arguments"]["limit"] == 1


def test_prompts_share_only_the_first_call_and_keep_solver_blind():
    _, _, tasks = bank()
    task = tasks[0]
    ids = [t["id"] for t in tasks]
    calls = [{"result": {"library_root": "/home/example", "value": i}} for i in range(3)]
    pair = render(task, calls, ids)
    assert pair["chain"].startswith(pair["search"] + "\n")
    assert "library_root" not in pair["chain"] and all(i not in pair["chain"] for i in ids)
    assert json.loads(pair["search"].splitlines()[-1]) == {"value": 0}
    assert [json.loads(s)["value"] for s in pair["chain"].splitlines()[-3:]] == [0, 1, 2]
    assert "library_root" in calls[0]["result"]
    for extra in [{"next": {"value": ids[-1].lower()}}, {"key_quotes": ["solution"]}]:
        bad = deepcopy(calls)
        bad[2]["result"].update(extra)
        with pytest.raises(ValueError):
            render(task, bad, ids)


def test_later_calls_must_use_the_returned_edition_and_reopen_source(monkeypatch, tmp_path):
    _, sources, tasks = bank()
    task = tasks[0]
    source = sources[task["source_id"]]
    path = source["path"]
    citation = {"identifier": source["citation_identifier"].removeprefix("doi:")}
    card = dict(paper_id="file:" + path, title=source["title"], files={"pdf": path},
                edition_conflict=False, citation=citation)
    paper = validate_result({"status": "matches", "papers": [card]}, source, SEARCH, tmp_path)
    for stage in (READ, CLAIM):
        assert request(task, stage, paper)["arguments"]["paper"] == paper
    monkeypatch.setattr("ra_sources.pages", lambda *args: ["A sentence.", "Other text."])
    passage = dict(text="sentence.", method="pdftotext", citation=citation,
                   locator=dict(path=path, page=1, page_offset=2))
    result = {"paper": card, "possible_qualification": [passage]}
    assert validate_result(result, source, CLAIM, tmp_path) == paper
    for field, bad in [("page", 2), ("page_offset", 0), ("path", "other.pdf")]:
        changed = deepcopy(result)
        changed["possible_qualification"][0]["locator"][field] = bad
        with pytest.raises(ValueError):
            validate_result(changed, source, CLAIM, tmp_path)
    with pytest.raises(ValueError):
        validate_result({"paper": dict(card, citation={"identifier": "wrong"})}, source, READ, tmp_path)


def test_interleaving_preserves_pairs_and_pilot_extremes():
    sizes = {k: {"chain": {"prompt_tokens": n}} for k, n in (("a", 3), ("b", 1), ("c", 5))}
    assert list(order(sizes, "pilot")) == [
        ("b", "search"), ("b", "chain"), ("c", "chain"), ("c", "search")]
    assert [k for k, _ in order(sizes, "full")] == list("aabbcc")
    prompts = {"a": {"search": "Q\n1", "chain": "Q\n1\n2\n3"}}
    sizes = {"a": {k: {"prompt_sha256": text_hash(s), "prompt_tokens": 50}
                   for k, s in prompts["a"].items()}}
    check_sizes(sizes, prompts)
    sizes["a"]["chain"]["prompt_tokens"] = 3600
    with pytest.raises(ValueError, match="Context"):
        check_sizes(sizes, prompts)
    prompts["a"]["chain"] = "Q\nwrong\n2\n3"
    with pytest.raises(ValueError, match="Unmatched"):
        check_sizes(sizes, prompts)


def test_incomplete_answers_are_ineligible_even_when_json_parses():
    body = dict(decision="uncertain", evidence_refs=[], uncertainties=[], next_check="read")
    row = dict(finish_reason="stop", answer=json.dumps(body), prompt_tokens=2,
               usage=dict(prompt_tokens=2, completion_tokens=10))
    check_answer(row)
    for bad in [dict(finish_reason="length"), dict(prompt_tokens=9),
                dict(answer=json.dumps(dict(body, evidence_refs="bad")))]:
        with pytest.raises(ValueError):
            check_answer({**row, **bad})


def test_reader_replay_counts_only_source_text_and_rejects_changed_anchor():
    loc = dict(path="test.pdf", page=1, page_offset=0)
    hit = dict(locator=loc, text="First fact.")
    neighbor = dict(locator=dict(loc, page_offset=12), text="N, T + co jointly.")
    before = dict(query="answer echoed in query", passages=[hit])
    after = dict(before, passages=[dict(hit, context=[neighbor])])
    compare_hit(before, after)
    with pytest.raises(ValueError, match="Changed first hit"):
        compare_hit(before, dict(before, passages=[neighbor, hit]))
    key = dict(key_quotes=["first fact", "N, T → ∞ jointly", "echoed in query"],
               checked_pdf_text={"1": "N, T + co jointly"})
    calls = [dict(request=dict(name=SEARCH), result=before),
             dict(request=dict(name=READ), result=after),
             dict(request=dict(name=CLAIM), result=dict(claim="echoed in query",
                                                         possible_qualification=[neighbor]))]
    assert coverage(calls, key) == dict(first={0: SEARCH, 1: READ}, unique=2, repeats=2)
