"""Score and order controls independent of external papers and optional environments."""

from copy import deepcopy

import pytest

from paper_retrieval import (METHODS, ORDERS, analyze, anchor_sets, by_score, first_two,
                             interleave)


def entry(text, page=1):
    return dict(text=text, locator={"page": page})


def test_repeated_header_does_not_consume_second_slot():
    texts = ["heading", "heading", "clause", "another"]
    assert first_two([1, 2, 3], texts) == [1, 3]
    assert interleave([1, 3], [2, 4], texts) == [1, 3]
    assert interleave([2, 4], [1, 3], texts) == [2, 4]
    assert by_score([4, 3, 2, 1], texts, [1, 1, 1, 1]) == [4, 3]
    with pytest.raises(ValueError):
        by_score([4, 3, 2, 1], texts, [1, float("nan"), 1, 1])
    with pytest.raises(ValueError):
        first_two([0], texts)


def test_ceiling_excludes_wrong_page_and_counts_distinct_anchors():
    key = dict(key_quotes=["one", "two", "three", "four"], source_pages=[1],
               checked_pdf_text={"1": "2"})
    entries = [entry("One"), entry("2"), entry("three"), entry("four", 2)]
    assert anchor_sets(key, entries) == ({1: {0}, 2: {1}, 3: {2}}, 3, 2)
    assert anchor_sets(key, [entry("None available", 2)])[1:] == (0, 0)
    assert anchor_sets(key, [entry("one two"), entry("two three four")])[1:] == (4, 4)


def test_reference_ranker_must_recover_observed_native_hit():
    papers = {"paper": dict(entries=[entry("rule"), entry("other")], queries={"q": "question"})}
    key = {"q": dict(key_quotes=["rule"], source_pages=[1])}
    ranks = {m: {o: {"q": [1, 2]} for o in ORDERS} for m in METHODS}
    result = analyze(papers, key, {"q": [1]}, ranks)
    assert result["q"]["reverse"]["ra+guard"]["matches"] == [0]
    for bad in ([2, 1], [1, 1], [1, 2, 3]):
        changed = deepcopy(ranks)
        changed["ra"]["forward"]["q"] = bad
        with pytest.raises(ValueError):
            analyze(papers, key, {"q": [1]}, changed)
    with pytest.raises(ValueError):
        analyze(papers, key, {"q": [1]}, {})


def test_page_following_never_reaches_for_the_key_page():
    from page_context import follow

    entries = [entry("claim", 2), entry("note", 2), entry("assumption", 2), entry("proof", 3)]
    raw = ["cover", "claim and note plus assumption and symbol X", "proof"]
    key = dict(source_pages=[2, 3], key_quotes=["claim", "assumption", "symbol ∑", "proof"],
               checked_pdf_text={"2": "symbol X"})
    row = follow(key, entries, [1, 2], raw)
    assert row["pages"] == [2]
    assert row["hits"]["matches"] == [0]
    assert row["index"]["matches"] == [0, 1]
    assert row["raw"]["cumulative"] == [0, 1, 2]
    assert follow(key, entries, [4, 1], raw)["raw"]["cumulative"] == [0, 1, 2, 3]
    for bad in ([0, 1], [1], [1, 1], [1, 5]):
        with pytest.raises(ValueError):
            follow(key, entries, bad, raw)


def test_reference_cannot_span_physical_pages():
    from page_context import follow

    key = dict(source_pages=[1, 2], key_quotes=["claim and proof"])
    row = follow(key, [entry("claim"), entry("and proof", 2)], [1, 2], ["claim", "and proof"])
    assert row["raw"]["cumulative"] == []


def test_expansion_compares_distinct_pages_without_looking_at_the_key():
    from expand_pages import expand, page_matches

    choices = expand([1, 3], [1, 1, 3, 7, 5, 5, 6, 2], 7)
    assert choices["near1"] == [1, 3, 2, 4]
    assert choices["rank1"] == [1, 3, 7, 5]
    assert choices["mix1"] == [1, 3, 2, 7]
    assert choices["near2"] == [1, 3, 2, 4, 5]
    assert expand([2], [2, 2], 2)["rank1"] == [2]
    key = dict(source_pages=[2], key_quotes=["one", "two"])
    assert page_matches(key, [entry("one", 2)], ["one two", "two"]) == {2: {0, 1}}
    with pytest.raises(ValueError):
        expand([0], [1, 2], 2)


def test_both_catalogues_pay_for_unique_pages_and_never_mix_papers():
    from expand_pages import combine, expand

    trials = {order: {"q": ("x", expand([p], [], 8))}
              for order, p in (("forward", 1), ("reverse", 4))}
    assert combine(trials)["q"] == ("x", {"linked": [1, 4], "near1": [1, 2, 3, 4, 5],
                                          "near2": [1, 2, 3, 4, 5, 6]})
    trials["reverse"]["q"] = ("y", expand([1], [], 8))
    with pytest.raises(ValueError):
        combine(trials)
