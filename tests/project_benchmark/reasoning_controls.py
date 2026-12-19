"""Checks for coverage, a missing record, and revision after restoration."""

from itertools import product
import json
import re

from collect_tool_outputs import read_json
from ra_chain import text_hash
from ra_sources import check
from reasoning_cases import ADVICE, BANK, checked_cases, reference, review, review_task
from review_exercises import decide, OPPOSITE, UNKNOWN


def station_facts(passages, *, with_counts=False):
    """Parse the supported records. Do not infer a missing input from an unknown sentence."""
    data = read_json(BANK / "coverage.json")["records"]
    total, reported, failed = None, None, None
    observations = {}
    for i, text in enumerate(passages, 1):
        if text in (data["unrelated"], data["extra"]):
            continue
        size = re.fullmatch(r"This week's register contains ([0-9]+) stations\.", text)
        result = re.fullmatch(r"Results are in for ([0-9]+) distinct registered stations\. "
                              r"All reporting stations met the limit\.", text)
        if size:
            check(total is None, "Duplicate size")
            total = int(size[1])
            observations[i] = f"registered = {total}"
        elif result or text == data["exception"]:
            check(reported is None, "Duplicate count")
            reported, failed = (int(result[1]), 0) if result else (3, 1)
            observations[i] = f"reported = {reported}, failed among reported = {failed}"
        else:
            raise ValueError("Unrecognized station text")
    check(reported is not None and reported > 0 and (total is None or reported <= total),
          "Incompatible counts")
    if failed:
        verdict = "contradicted"
    elif total is None:
        verdict = UNKNOWN
    else:
        verdict = decide("coverage", (total, reported))
    lines = [f"Record {i}: {text}" for i, text in observations.items()]
    if total is None:
        lines.append("registered = missing")
    result = verdict, sorted(observations), "\n".join(lines)
    return (*result, (total, reported, failed)) if with_counts else result


def coverage():
    topic = read_json(BANK / "coverage.json")
    r = topic["records"]
    cases = []
    for rev, neg in product(range(2), repeat=2):
        for state in topic["choice_sets"]:
            count = 4 if state == "target" else 3
            passages = [r["unrelated"], r["extra"] if state == "absent" else r["total"],
                        r["exception"] if state == "other" else r["success"].format(count)]
            if rev:
                passages.reverse()
            order = {name: (i+rev+2*neg) for i, name in enumerate((*ADVICE, "conclusion"))}
            task = review_task(topic, passages, neg, order)
            positions = [1 if rev else 3] + ([] if state == "absent" else [2])
            key = reference(topic, state, positions, neg)
            outcome, sources, supplement = station_facts(passages)
            check((OPPOSITE[outcome] if neg else outcome) == key["decision"]
                  and sources == key["evidence"], "Coverage key mismatch")
            cases.append(dict(topic=topic["name"], state=state, negative=neg, reverse=rev,
                              task=task, expected=key, hint=supplement))
    return [(review(c, c["hint"] if arm == "B" else ""), c, arm)
            for i, c in enumerate(cases) for arm in ("AB" if i % 2 else "BA")]


def single_records(topic):
    unique = {}
    for case in checked_cases(topic):
        for i, record in enumerate(case["task"]["passages"], 1):
            label = case["labels"][i]
            check(unique.setdefault(record, label) == label, "Inconsistent annotation")
    tasks = []
    for record, label in unique.items():
        prompt = (topic["extraction"] + "\nRead only this sentence. Return the label as JSON "
                  "in the field record.\nSentence: " + record)
        uid = text_hash(prompt)
        values = ["none"] + [k+v for k in (topic.get("assignment_label", "cargo_"), "rule_") for v in topic["codes"]]
        item = dict(id=uid, prompt=prompt, fields={"record": values})
        data = dict(task=dict(id=uid), state=label, topic=topic["name"],
                    sentence=record, expected={"record": label})
        tasks.append((item, data, "single"))
    return tasks


def restored(earlier, padding=None):
    """Pair a real prior answer with a token-matched neutral note. Keep fresh A unchanged."""
    topic = read_json(BANK / "port.json")
    displays = checked_cases(topic)
    rows = {r["id"]: r["answer"] for r in earlier}
    def group(c):
        return c["phrasing"], c["reverse"], c["negative"]
    incomplete = {group(c): c for c in displays if c["state"] == "absent"}
    schedule = []
    for case in displays:
        if case["state"] not in ("target", "other"):
            continue
        prev = incomplete[group(case)]["task"]
        task = case["task"]
        changed, = [i for i, (a, b) in enumerate(zip(task["passages"], prev["passages"]), 1) if a != b]
        check(task["choices"] == prev["choices"] and task["choice_rotation"] == prev["choice_rotation"],
              "Prior answer used different choices")
        earlier_answer = rows[prev["id"]]
        check(json.loads(earlier_answer).keys() == review(case)["fields"].keys(), "Invalid prior answer")
        prefix = (f"The earlier file lacked a notice. Record {changed} now replaces an unrelated entry. "
                  "Reassess using only the current records. The archive note below is not evidence.\n"
                  "Archive note:\n")
        count = 0 if padding is None else padding[task["id"]]
        check(type(count) is int and 0 <= count <= 100, "Invalid neutral filler")
        for arm, content in (("history", earlier_answer), ("neutral", "Entry withheld."+" blank"*count)):
            question = review(case)
            question["prompt"] = prefix + content + "\nCurrent review:\n" + question["prompt"]
            question["id"] = text_hash(question["prompt"])
            schedule.append((question, dict(case, previous=prev["id"]), arm))
    check(len(schedule) == len({t["id"] for t, _, _ in schedule}) == 32, "Invalid restoration pairs")
    return schedule


def match_lengths(earlier):
    """Use only the cached tokenizer to equalize the two ChatML prompts."""
    from contextlib import closing
    from llama_cpp import Llama
    from ra_chain import MODEL_DIR, MODEL, measure

    def counts(schedule):
        tasks = {t["id"]: {"first": t["prompt"]} for t, _, _ in schedule}
        sizes = measure(model, tasks)
        return [sizes[t["id"]]["first"]["prompt_tokens"] for t, _, _ in schedule]

    with closing(Llama(model_path=str(MODEL_DIR / (MODEL + ".gguf")), vocab_only=True,
                       n_gpu_layers=0, n_threads=1, verbose=False)) as model:
        schedule = restored(earlier)
        sizes = counts(schedule)
        padding = {schedule[i][1]["task"]["id"]: sizes[i]-sizes[i+1]
                   for i in range(0, len(sizes), 2)}
        sizes = counts(restored(earlier, padding))
        # First word may split a token at the punctuation/newline boundary.
        for i in range(0, len(sizes), 2):
            padding[schedule[i][1]["task"]["id"]] += sizes[i]-sizes[i+1]
        sizes = counts(restored(earlier, padding))
        check(sizes[::2] == sizes[1::2], "Token matching failed")
    return padding


def possible_failures(registered, reporting, failed):
    """Return constructive witnesses for the universal claim and its opposite."""
    check(type(reporting) is int and reporting > 0 and type(failed) is int
          and 0 <= failed <= reporting and (registered is None or
          type(registered) is int and registered >= reporting), "Incompatible counts")
    possible = {}
    if failed == 0:
        possible["all_passed"] = dict(n=registered or reporting, r=reporting, f=0, u=0)
    if failed or registered is None or registered > reporting:
        possible["some_failed"] = dict(n=registered or (reporting + int(failed == 0)),
                                       r=reporting, f=failed, u=int(failed == 0))
    decision = UNKNOWN if len(possible) > 1 else "contradicted" if failed else "supported"
    action = ("verify_observations" if decision != UNKNOWN else
              "request_register" if registered is None else "obtain_outcomes")
    return dict(decision=decision, next_check=action, witnesses=possible,
                lower=failed, upper=None if registered is None else failed+registered-reporting)


def station_audit():
    """Recheck stored solver results using the actual displayed counts."""
    checks = read_json(BANK / "coverage_checks.json")
    solver = {(q["state"], q["negative"]): q for q in checks}
    check(len(checks) == len(solver) == 8, "Incomplete solver comparison")
    output = {}
    for _, case, arm in coverage():
        if arm != "A":
            continue
        text = case["task"]["passages"]
        _, cited, _, counts = station_facts(text, with_counts=True)
        n, r, f = counts
        finding = possible_failures(*counts)
        state, neg = case["state"], case["negative"]
        decision = OPPOSITE[finding["decision"]] if neg else finding["decision"]
        check(cited == case["expected"]["evidence"] and decision == case["expected"]["decision"],
              "Different count inference")
        row = solver[state, neg]
        request = row["request"]
        check(request["assumptions"] == [f"r == {r}", "n >= r", f"f == {f}", "u >= 0", "u <= n-r",
                                        *([] if n is None else [f"n == {n}"])]
              and request["conclusion"] == ("f+u > 0" if neg else "f+u == 0"), "Different premises")
        result = row["implication_check"]
        check(row["assumption_check"]["status"] == "consistent" and result["backend"] == "z3",
              "Missing consistency result")
        if decision == "supported":
            check(result["status"] == "entailed", "Implication mismatch")
        else:
            check(result["status"] == "not_entailed", "Counterexample missing")
            assignments = result["counterexample"]["assignments"]
            check(set(assignments) == set("nrfu") and all(v["sort"] == "Int" and v["denominator"] == 1
                                                        for v in assignments.values()), "Noninteger witness")
            total, observed, failures, u = [assignments[k]["numerator"] for k in "nrfu"]
            check((n is None or n == total) and observed == r and failures == f and 0 <= u <= total-r
                  and (f+u == 0) == bool(neg), "Invalid counterexample")
        check(output.setdefault(state, finding) == finding, "Count reasoning changed across presentations")
    return output
