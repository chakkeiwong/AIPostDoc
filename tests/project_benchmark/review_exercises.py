"""Small, offline review exercises. Only complete, structured responses can pass."""

from collections import Counter
from hashlib import sha256
import re

from collect_tool_outputs import HERE, read_json
from ra_sources import check, compact

RULES = HERE / "banks/review_protocols_2026-12-17.json"
INPUTS = HERE.parent / "reuse"
OPPOSITE = {"supported": "contradicted", "contradicted": "supported",
            "unestablished": "unestablished"}
UNKNOWN = "unestablished"
FIELDS = ("decision", "evidence", "rationale", "qualification", "next_check", "conclusion")
MISSING_LIMITS = ("A required record is missing, so either answer is possible.",
                  "Absence of evidence establishes the opposite claim.")


def index(rows):
    check(isinstance(rows, list) and all(isinstance(r, dict) and isinstance(r.get("id"), str)
                                        and r["id"].strip() for r in rows), "Missing case ID")
    result = {r["id"]: r for r in rows}
    check(result and len(result) == len(rows), "Empty or duplicate case ID")
    return result


def number(text):
    words = "zero one two three four five six seven eight nine ten".split()
    return words.index(text) if text in words else int(text)


def decide(operation, values):
    """The comparison is about the first proposition. Never infer a negative from a gap."""
    if operation == "equal":
        a, b = values  # Keep identifiers as strings, including leading zeros.
        holds = a == b
    elif operation == "at_most_min":
        a, b, candidate = map(number, values)
        holds = candidate <= min(a, b)
    elif operation == "coverage":
        total, observed = map(number, values)
        check(0 <= observed <= total and total > 0, "Invalid counts")
        return "supported" if observed == total else UNKNOWN
    elif operation == "contrast":
        expressions, product = values
        check(expressions == "b + a d and b - a d", "Unexpected sign convention")
        holds = 2 * number(product) != 0
    elif operation == "excludes_zero":
        rule, low, high = values
        check(rule == "excludes zero" and number(low) <= number(high), "Invalid interval")
        holds = not number(low) <= 0 <= number(high)
    else:
        raise ValueError(f"Unknown comparison {operation}")
    return "supported" if holds else "contradicted"


def derive(rule, passages):
    values = []
    for position, pattern in rule["operands"]:
        check(re.compile(pattern).groups == 1, "Expected one capture group")
        matches = re.findall(pattern, passages[position - 1])
        check(len(matches) == 1 and isinstance(matches[0], str) and matches[0].strip(),
              "Missing or ambiguous operand in " + rule["id"])
        values.append(matches[0])
    return decide(rule["operation"], values)


def qualification_pairs(rule, outcomes):
    """Index by the finding in the evidence, independent of how the question is asked."""
    check(("limits" in rule) != ("qualifications_by_result" in rule),
          "Supply either limits or qualifications_by_result")
    shared = "limits" in rule
    if shared:
        alternatives = [rule["limits"]]
    else:
        by_result = rule["qualifications_by_result"]
        check(isinstance(by_result, dict) and set(by_result) == outcomes,
              "Qualification keys must match the complete outcomes")
        alternatives = by_result.values()
    check(all(isinstance(pair, list) and len(pair) == 2 and
              all(isinstance(text, str) and text.strip() for text in pair)
              for pair in alternatives), "Expected a qualification and an overclaim")
    phrases = [text for pair in alternatives for text in pair] + list(MISSING_LIMITS)
    check(len(set(phrases)) == len(phrases), "Qualifications must be distinct")
    if shared:
        by_result = {outcome: rule["limits"] for outcome in outcomes}
    return {**by_result, "missing": MISSING_LIMITS}


def exercise(rule, passages, required, result, reverse, negate, qualifications):
    """Publish only a claim, visible passages and unmarked, independently ordered choices."""
    order = list(reversed(passages)) if reverse else passages
    claim = rule["claims"][int(negate)]
    missing = result == "missing"
    decision = UNKNOWN if missing else result
    if negate:
        decision = OPPOSITE[decision]
    advice = rule["advice"]
    options = {
        "rationale": sorted({a[0] for a in advice.values()}),
        "qualification": sorted({text for pair in qualifications.values() for text in pair}),
        "next_check": sorted({a[1] for a in advice.values()}),
        "conclusion": sorted([*rule["claims"], "Neither conclusion follows."]),
    }
    task = dict(claim=claim, passages=[text for _, text in order], choices=options,
                instructions=(
                    "Use only these passages. Return id, decision (supported, contradicted or "
                    "unestablished) and evidence (one-based positions of all available decisive "
                    "records, even when one is missing). Copy one choice for each remaining field. "
                    "If a required record is absent, name that gap and request it. Otherwise state "
                    "the limit on inference from the records, even if the outcome is uncertain. "
                    "Give the underlying finding as the conclusion."))
    task["id"] = sha256(compact(task).encode()).hexdigest()
    slots = [slot for slot, (position, _) in enumerate(order, 1) if position in required]
    rationale, action = advice[result]
    conclusion = ("Neither conclusion follows." if decision == UNKNOWN else
                  rule["claims"][int(result == "contradicted")])
    expected = dict(decision=decision, evidence=slots, rationale=rationale,
                    qualification=qualifications[result][0], next_check=action, conclusion=conclusion)
    return task, expected


def build(rules, questions, key):
    """Cross-check derived answers with a separate reference before using any predictions."""
    cases = index(questions)
    names = {name + suffix for name in index(rules) for suffix in ("_a", "_b")}
    check(names == cases.keys() == key.keys(), "Unmatched questions, rules or keys")
    tasks, answers = {}, {}
    for rule in rules:
        family = rule["id"]
        a, b = (cases[family + suffix] for suffix in ("_a", "_b"))
        check(a["question"] == b["question"] and a["options"] == b["options"]
              and len(set(a["options"])) == len(a["options"]) == 2
              and len(rule["options"]) == len(set(rule["options"])) == 2
              and len(rule["claims"]) == len(set(rule["claims"])) == 2,
              "Bad alternatives")
        required = sorted({p for p, _ in rule["operands"]})
        check(len(required) >= 2 and all(type(p) is int and 1 <= p <= len(a["passages"])
                                        for p in required), "Invalid source positions")
        changed = [i for i, (x, y) in enumerate(zip(a["passages"], b["passages"], strict=True), 1)
                   if x != y]
        check(len(changed) == 1 and changed[0] in required, "Need one decisive change")
        distractors = [p for p in range(1, len(a["passages"]) + 1) if p not in required]
        check(len(distractors) >= 2, "Need two distractors for matched display sizes")
        variants = []
        for case in (a, b):
            source = case["passages"]
            check(len(source) == len(set(source)) > len(required), "Need distinct text and a distractor")
            result = derive(rule, source)
            reference = key[case["id"]]
            check(reference["reference_answer"] in ("A", "B") and
                  result == rule["options"][int(reference["reference_answer"] == "B")]
                  and required == sorted(reference["evidence"]), "Source and key disagree for " + case["id"])
            variants.append(([(i, text) for i, text in enumerate(source, 1)
                              if i != distractors[-1]], result))
        check(variants[0][1] != variants[1][1], "Changed fact has no effect")
        qualifications = qualification_pairs(rule, {result for _, result in variants})
        # Remove the changed fact and restore the spare distractor, keeping the same length.
        variants.append(([(i, text) for i, text in enumerate(a["passages"], 1)
                           if i != changed[0]], "missing"))
        advice = rule["advice"]
        check(set(advice) == {v for _, v in variants}
              and all(isinstance(pair, list) and len(pair) == 2 and
                      all(isinstance(s, str) and s.strip() for s in pair) for pair in advice.values()),
              "Incomplete advice alternatives")
        for source, result in variants:
            for reverse in (False, True):
                for negate in (False, True):
                    task, answer = exercise(rule, source, required, result, reverse, negate, qualifications)
                    uid = task["id"]
                    check(uid not in tasks, "Repeated public task")
                    tasks[uid], answers[uid] = task, answer
    return tasks, answers


def load_cases(directory=None):
    folder = directory or INPUTS
    rules = directory / "rules.json" if directory else RULES
    return build(read_json(rules), read_json(folder / "questions.json"), read_json(folder / "key.json"))


def failures(predicted, expected):
    """Exact fields only. Extraneous advice cannot ride along with a passing choice."""
    errors = []
    if predicted.keys() - set(FIELDS) - {"id"}:
        errors.append("unexpected_field")
    for name in FIELDS:
        value = predicted.get(name)
        if name == "evidence":
            if not isinstance(value, list) or not all(type(i) is int for i in value):
                errors.append(name)
                continue
            value = sorted(value)
        if value != expected[name]:
            errors.append(name)
    return errors


def score(predictions, answers):
    supplied = index(predictions)
    check(supplied.keys() == answers.keys(), "Missing or extra responses")
    issues = {uid: failures(supplied[uid], answer) for uid, answer in answers.items()}
    return {uid: reasons for uid, reasons in issues.items() if reasons}


def controls(tasks, answers):
    """Check the scorer with planted errors. Fixtures are not assistant performance."""
    counts = Counter()
    for uid, task in tasks.items():
        expected = answers[uid]
        check((expected["decision"] in OPPOSITE and expected["evidence"]
               and all(1 <= i <= len(task["passages"]) for i in expected["evidence"])),
              "Invalid reference fields")
        if expected["decision"] == UNKNOWN:
            check(expected["conclusion"] == "Neither conclusion follows.", "Unsupported conclusion")
        else:
            check((expected["conclusion"] == task["claim"]) == (expected["decision"] == "supported"),
                  "Reported conclusion disagrees with verdict")
        for field in FIELDS:
            if field == "decision":
                replacement = next(v for v in OPPOSITE if v != expected[field])
            elif field == "evidence":
                replacement = [next(i for i in range(1, len(task["passages"]) + 1)
                                    if i not in expected[field])]
            else:
                options = task["choices"][field]
                check(expected[field] in options and len(options) > 1, "Indistinct choices")
                replacement = next(v for v in options if v != expected[field])
            check(failures({**expected, field: replacement}, expected) == [field], "Missed " + field)
            counts[field] += 1
    check(not score([dict(answer, id=uid, evidence=answer["evidence"][::-1])
                     for uid, answer in answers.items()], answers), "Rejected valid citations in reverse order")
    return dict(exercises=len(tasks), planted_faults=dict(counts))
