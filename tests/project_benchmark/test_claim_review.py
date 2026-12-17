"""The offline review does not require the local inference, paper or scorer archives."""

import pytest

from review_claim_pairs import audit, example, expected, resolve, validate_grade


SOURCE = dict(title="Example", citation_identifier="doi:10/example;2")
PASSAGES = [dict(slot="1", locator=dict(page=6), text="Exercise is allowed under condition C."),
            dict(slot="2", locator=dict(page=6), text="Exercise is suspended otherwise.")]
ANSWER = dict(title="Example", identifier="10/EXAMPLE;2", page="6", quotation="is allowed\nunder")


def test_demo_runs_without_optional_imports():
    example()


def test_slot_uses_exact_display_text_even_for_same_page():
    assert resolve(SOURCE, PASSAGES, {"slot": "2"}) == (
        "2", dict(title="Example", identifier="doi:10/example;2", page=6, quotation=PASSAGES[1]["text"]))
    assert resolve(SOURCE, PASSAGES, {"slot": "none"}) == ("none", None)
    with pytest.raises(ValueError):
        resolve(SOURCE, PASSAGES[:1], {"slot": "2"})
    with pytest.raises(ValueError):
        resolve(SOURCE, PASSAGES[::-1], {"slot": "1"})
    with pytest.raises(ValueError):
        resolve(SOURCE, [PASSAGES[0]]*2, {"slot": "1"})


def test_verbatim_reference_requires_a_unique_match_on_the_right_page():
    assert resolve(SOURCE, PASSAGES, ANSWER)[0] == "1"
    broken_line_word = [dict(PASSAGES[0], text="The rule uses beta- geometric scaling.")]
    quote = dict(title="Example", identifier="10/example;2", page="6",
                 quotation="uses beta-geometric scaling")
    assert resolve(SOURCE, broken_line_word, quote)[0] == "1"
    split_word = [dict(PASSAGES[0], text="The number of pur- chases rose.")]
    plain_quote = dict(title="Example", identifier="10/example;2", page="6",
                       quotation="number of purchases")
    assert resolve(SOURCE, split_word, plain_quote)[0] == "1"
    for change, reason in [
        (dict(quotation="Exercise is"), "ambiguous"),
        (dict(quotation="Exercise is never allowed"), "quotation"),
        (dict(quotation=""), "quotation"), (dict(page="1"), "page"),
        (dict(quotation="", page=""), "none"), (dict(identifier="10/EXAMPLE"), "identity"),
        (dict(title="A study"), "identity"),
    ]:
        assert resolve(SOURCE, PASSAGES, {**ANSWER, **change}) == (reason, None)


def test_no_credit_for_right_address_with_wrong_decision_or_invented_reference():
    good = dict(id="a", slot="1", decision="contradicted", reason="Checked", grade="pass")
    validate_grade(good, "1", "contradicted")
    for flag in ("partial", "pass"):
        for change in (dict(slot="none"), dict(decision="supported"), dict(slot="page")):
            with pytest.raises(ValueError):
                validate_grade(dict(good, grade=flag, **change), "1", "contradicted")
    bad = dict(good, decision="unestablished", grade="abstain")
    with pytest.raises(ValueError):
        validate_grade(bad, "none", "unestablished")
    validate_grade(dict(bad, slot="none"), "none", "unestablished")


def test_insufficient_reader_case_and_duplicate_grades():
    keys = [dict(id=name, expected_source_id="gutierrez2017causal", disposition=d)
            for name, d in (("first", "supported"), ("second", "contradicted"))]
    assert expected(keys[0], "reader") == ("none", "unestablished")
    assert expected(keys[0], "single") == ("1", "supported")
    assert expected(keys[1], "single") == ("1", "contradicted")
    assert expected(keys[1], "second") == ("2", "contradicted")
    assert expected(dict(keys[0], expected_source_id="mcfadden2000"), "reader") == ("2", "supported")
    rows = [dict(id=k["id"]+"/reader", arm="select", grade="abstain", slot="none",
                 decision="unestablished", reason="Missing equation", seconds="3.001",
                 answer_sha256="0"*64) for k in keys]
    audit(rows, keys, ("select",), ("reader",))
    for broken in [rows[:1], rows*2, [rows[0]]*2, [rows[0], dict(rows[1], reason="")]]:
        with pytest.raises(ValueError):
            audit(broken, keys, ("select",), ("reader",))
