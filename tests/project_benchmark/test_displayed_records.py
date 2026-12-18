"""Check the visible facts without using source slot numbers or answer templates."""

import json
import subprocess
import sys

import pytest

from displayed_records import calculate, operations, solve
from transfer import BANKS, HERE, cases, exercises, read_json


# Second implementation for the actual display vocabulary. These are task definitions,
# deliberately separate from the bank's capture expressions and arithmetic functions.
PAIRS = {
    "rail": ("arrivals in column", "mandatory for column"),
    "water": ("inlet is site", "mandatory at site"),
    "temperature": ("air temperature as series", "Only series"),
    "archive": ("handwritten series in box", "Only box"),
    "readings": ("Reference instrument recorded", "Second instrument recorded"),
    "seeds": ("First comparison used seed", "Second comparison used seed"),
    "revision": ("scored estimator was revision", "manifest names revision"),
    "citation": ("arxiv.org/abs/", "as arXiv "),
}
NUMBER = {word: i for i, word in enumerate("zero one two three four five".split())}


def independent(claim, passages, topic):
    positions = set()

    def after(marker):
        matches = [(i, p.split(marker)[1].strip()) for i, p in enumerate(passages, 1) if marker in p]
        if not matches:
            return None
        (position, text), = matches
        positions.add(position)
        return text

    positive = None
    if topic in PAIRS:
        x, y = (after(marker) for marker in PAIRS[topic])
        if x and y:
            positive = x.split()[0].rstrip(".") == y.split()[0].rstrip(".")
    elif topic == "errors":
        limits = after("smaller comparator count.")
        actual = after("Integration produced a false claim in")
        if actual:
            left, right = limits.split("numbered ")[1].split(" and ")
            positive = all(NUMBER[actual.split()[0]] <= NUMBER[row.split()[0]] for row in (left, right))
    elif topic == "scope":
        reported = after("fell at each of the")
        size = after("register lists")
        if size and NUMBER[size.split()[0]] == NUMBER[reported.split()[0]]:
            positive = True
    elif topic == "sign":
        assert after("Candidate predictions are").startswith("b + a d and b - a d")
        value = after("evaluates a d =")
        if value:
            product = int(value.rstrip("."))
            positive = (0 + product) != (0 - product)
    else:
        assert topic == "trends"
        assert "Otherwise it permits" in after("excludes zero.")
        interval = after("reports a pre-treatment trend interval of")
        if interval:
            low, high = json.loads(interval.split(" percentage")[0])
            positive = high < 0 or low > 0
    # "Differ" is the event of interest for signed predictions, but negates reading equality.
    reverse = {"readings": "readings differ", "seeds": "different seeds", "errors": "fails",
               "sign": "coincide", "revision": "differs", "citation": "another paper",
               "trends": "allows moving"}
    negative = reverse.get(topic, " not ") in claim
    decision = "unestablished" if positive is None else (
        "supported" if positive != negative else "contradicted")
    return decision, sorted(positions)


@pytest.mark.parametrize("bank", BANKS)
def test_answer_both_directions_in_the_displayed_order(bank):
    rules = [r for name in BANKS[bank] for r in read_json(
        HERE / "banks" / name / "rules.json" if name else exercises.RULES)]
    data = cases(bank)
    tasks = [t for t, _, _ in data.values()]
    actual = solve(tasks, rules)
    other = [independent(t["claim"], t["passages"], topic) for t, _, topic in data.values()]
    for row, observed in zip(actual, other, strict=True):
        _, key, topic = data[row["id"]]
        assert observed == (row["decision"], row["evidence"]) == (key["decision"], key["evidence"])
        if topic == "scope" and observed[0] == "unestablished":
            assert row["missing_operands"] == ([1] if len(observed[1]) == 1 else [])


def test_calculator_ignores_source_slots_keys_and_answer_choices(tmp_path):
    rules = [dict(claims=["Match", "Mismatch"], operation="equal",
                  operands=[[37, r"X=(\d+)"], [42, r"Y=(\d+)"]])]
    (tmp_path / "rules.json").write_text(json.dumps(rules))
    tasks = [dict(id="one", passages=["Y=007", "noise", "X=7"], claim="Mismatch")]
    path = tmp_path / "displays.json"
    path.write_text(json.dumps(tasks))
    cmd = [sys.executable, "-B", exercises.INPUTS / "program/campaign.py", "review",
           "--bank", tmp_path, "--calculate", path]
    row, = json.loads(subprocess.check_output(cmd))
    assert (row["decision"], row["evidence"], row["values"]) == ("supported", [1, 3], ["7", "007"])
    ops = operations(rules)
    assert calculate("Match", ["X=8", "Y=8"], ops)["decision"] == "supported"
    assert calculate("Mismatch", ["Y=8"], ops)["missing_operands"] == [1]
    assert calculate("Mismatch", ["noise"], ops)["decision"] == "unestablished"
    with pytest.raises(ValueError, match="Ambiguous"):
        calculate("Match", ["X=7", "X=8", "Y=8"], ops)
    with pytest.raises(ValueError, match="Unknown claim"):
        calculate("Other", ["X=7"], ops)
