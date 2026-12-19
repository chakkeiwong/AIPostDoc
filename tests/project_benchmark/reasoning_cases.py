"""Contrast a rule changing subjects with absent and incompatible evidence."""

from itertools import product, permutations
import re

from collect_tool_outputs import HERE, read_json
import displayed_records
from ra_chain import text_hash
from ra_sources import check, compact
from review_exercises import UNKNOWN, OPPOSITE, decide
import transfer

BANK = HERE / "banks/reasoning"
STATES = ("target", "other", "absent", "conflict")
ADVICE = ("rationale", "qualification", "next_check")


def reference(topic, state, positions, negative):
    """Set expectations from the design, independently of matching text."""
    claims = topic["claims"]
    outcome = dict(target="supported", other="contradicted").get(state, UNKNOWN)
    answer = dict(decision=OPPOSITE[outcome] if negative else outcome,
                  evidence=sorted(positions), **dict(zip(ADVICE, topic["choice_sets"][state], strict=True)))
    answer["conclusion"] = ("Neither conclusion follows." if outcome == UNKNOWN
                            else claims[int(state == "other")])
    return answer


def review_task(topic, passages, negative, rotation):
    choices = {name: sorted({a[i] for a in topic["choice_sets"].values()})
               for i, name in enumerate(ADVICE)}
    choices["conclusion"] = sorted([*topic["claims"], "Neither conclusion follows."])
    task = dict(claim=topic["claims"][negative], question=topic["question"],
                choices=choices, passages=passages, choice_rotation=rotation)
    return dict(task, id=text_hash(compact(task)))


def matrix(topic):
    """The answer content is never consulted to determine the choice order."""
    assignments = list(permutations(topic["codes"])) if "{0}" in topic["mapping"][0] else [topic["codes"]]
    for (a, b), phrasing, reverse, negative in product(assignments, range(2), range(2), range(2)):
        rotation = {name: (2*phrasing + reverse + 3*i) % 4
                    for i, name in enumerate(ADVICE)}
        rotation["conclusion"] = (2*phrasing + reverse) % 3
        for state, rules in zip(STATES, ((a,), (b,), (), (a, b)), strict=True):
            items = [topic["mapping"][phrasing].format(a, b),
                     *(topic["exclusive"][phrasing].format(v) for v in rules)]
            positions = [4-i if reverse else 1+i for i in range(len(items))]
            items += topic["other"][len(rules):]
            if reverse:
                items.reverse()
            task = review_task(topic, items, negative, rotation)
            yield dict(topic=topic["name"], state=state, phrasing=phrasing, assignment=a,
                       reverse=reverse, negative=negative, task=task,
                       expected=reference(topic, state, positions, negative))


def classify(topic, passages):
    """Reject unknown wording. A lexical miss alone never establishes absence."""
    check(len(passages) == len(set(passages)) == 4, "Duplicate or incomplete display")
    valid = [{m.format(*v) for m in topic["mapping"] for v in permutations(topic["codes"])},
             {form.format(v) for form in topic["exclusive"] for v in topic["codes"]}]
    records = {}
    for i, text in enumerate(passages, 1):
        matches = [(kind, v) for kind, pat in enumerate(topic["patterns"])
                   for v in re.findall(pat, text)]
        if not matches:
            check(text in topic["other"], "Unrecognized sentence")
            records[i] = "none"
            continue
        check(len(matches) == 1, "Ambiguous passage")
        kind, value = matches[0]
        check(text in valid[kind] and value in topic["codes"], "Unsupported form")
        records[i] = (topic.get("assignment_label", "cargo_") if kind == 0 else "rule_") + value
    return records


def apply_labels(labels, negative, assignment="cargo_"):
    """Apply the known rule to an extraction, even when the extraction is wrong."""
    mapping, rules = [], []
    for i, label in labels.items():
        if label != "none":
            category, value = label.split("_")
            check(category in (assignment[:-1], "rule"), "Unknown extraction")
            (rules if category == "rule" else mapping).append((i, value))
    check(len(mapping) == 1 and len(rules) <= 2
          and len({v for _, v in rules}) == len(rules), "Invalid extraction")
    result = decide("equal", [mapping[0][1], rules[0][1]]) if len(rules) == 1 else UNKNOWN
    return dict(decision=OPPOSITE[result] if negative else result,
                evidence=sorted(i for i, _ in mapping+rules))


def hint(topic, labels):
    lines = ["Values read from the records (number, value):"]
    for category, name in zip((topic.get("assignment_label", "cargo_"), "rule_"), topic["labels"], strict=True):
        matches = [f"({i}, {v[len(category):]})" for i, v in labels.items() if v.startswith(category)]
        lines.append(name + " = " + (", ".join(matches) or "missing"))
    return "\n".join(lines)


def checked_cases(topic):
    specs = displayed_records.operations([dict(claims=topic["claims"], operation="equal",
                                              operands=list(enumerate(topic["patterns"])))])
    result = []
    for case in matrix(topic):
        task = case["task"]
        labels = classify(topic, task["passages"])
        calculated = apply_labels(labels, case["negative"], topic.get("assignment_label", "cargo_"))
        if list(labels.values()).count("none") != 1:
            calc = displayed_records.calculate(task["claim"], task["passages"], specs)
            check(all(calc[k] == v for k, v in calculated.items()), "Displayed calculation disagrees")
        check(all(case["expected"][k] == v for k, v in calculated.items()), "Wrong reference")
        result.append(dict(case, labels=labels, hint=hint(topic, labels)))
    expected = 64 if "{0}" in topic["mapping"][0] else 32
    check(len(result) == len({r["task"]["id"] for r in result}) == expected, "Unbalanced cases")
    return result


def extraction(topic, case):
    values = ["none"] + [k+v for k in (topic.get("assignment_label", "cargo_"), "rule_") for v in topic["codes"]]
    records = case["task"]["passages"]
    prompt = "\n".join([topic["extraction"], *(f"{i}. {p}" for i, p in enumerate(records, 1)),
                        "Return one JSON object in order: r1, r2, r3, r4."])
    return dict(id=text_hash(prompt), prompt=prompt, fields={f"r{i}": values for i in range(1, 5)})


def review(case, supplement=""):
    model_input = transfer.export(case["task"], False)
    if supplement:
        marker = "\nrationale:\n"
        check(model_input["prompt"].count(marker) == 1, "Wrong format")
        model_input["prompt"] = model_input["prompt"].replace(marker, "\n"+supplement+marker)
        model_input["id"] = text_hash(model_input["prompt"])
    return model_input


def initial(stage):
    topic = read_json(BANK / "port.json")
    cases = checked_cases(topic)
    if stage == "extract":
        return [(extraction(topic, c), c, "E") for c in cases if not c["negative"]]
    check(stage in ("pilot", "port"), "Unknown stage")
    selected = cases[:4] if stage == "pilot" else cases[4:]
    return [(review(c, c["hint"] if arm == "B" else ""), c, arm)
            for j, c in enumerate(selected) for arm in ("AB" if j % 2 == 0 else "BA")]
