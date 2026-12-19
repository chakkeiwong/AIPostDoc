"""Ask for one observation at a time. The worker sees no expected answer or sibling."""
from collect_tool_outputs import read_json
from ra_chain import text_hash
from ra_sources import check
from reasoning_cases import BANK
from reasoning_controls import single_records
from reasoning_synthesis import paper_cases, report_cases
from review_exercises import OPPOSITE, UNKNOWN, decide

STAGES = ("papers-short", "port-roles", "observatory-roles", "paper-facts", "report-facts", "names")
PAPER_QUESTIONS = {
    "input": ("What happens to the missing target as a direct input to the next recurrent update? "
              "Choose draw if a predictive sample fills the gap, no_input if the network has no "
              "such direct target input, or unknown if this passage does not say.",
              ["draw", "no_input", "unknown"]),
    "term": ("What happens to this missing target's own likelihood term? Choose omit if dropped, "
             "retain if kept, or unknown if unstated.", ["omit", "retain", "unknown"]),
}
REPORT_QUESTIONS = {
    "cedar": "Is the missing reading y[t] a direct argument of Cedar's function F?",
    "pine": "Is the missing reading y[t] a direct argument of Pine's function G?",
    "policy": "Does the team specify a predictive draw for a missing direct network input? "
              "Choose unknown if it leaves the treatment of that input unspecified.",
}


def ask(topic, record, field, question, options, expected):
    prompt = (f"Use only the following text.\n{record}\n\n{question}\n"
              f"Return one JSON object with the field {field}. Choose one of {', '.join(options)}.")
    uid = text_hash(prompt)
    task = dict(id=uid, prompt=prompt, fields={field: options})
    case = dict(task=dict(id=uid), topic=topic, state=field, sentence=record,
                expected={field: expected})
    return task, case


def roles(topic):
    prefix = topic.get("assignment_label", "cargo_")
    for _, c, _ in single_records(topic):
        for field, code, role in zip(("assignment", "requirement"), (prefix, "rule_"),
                                     topic["labels"], strict=True):
            question = (f"Which code does this sentence give for the {role}? "
                        "Return none if the sentence does not give this information.")
            value = c["state"][len(code):] if c["state"].startswith(code) else "none"
            yield (*ask(topic["name"], c["sentence"], field, question, [*topic["codes"], "none"], value),
                   "roles")


def paper_facts():
    topic = read_json(BANK / "papers.json")
    # Independent of task order. Irrelevant passages belong to the same papers.
    for key, data in topic["sources"].items():
        for text in data["passages"] + topic["replacements"][key] + [
                s for s in topic["other"] if s.split()[0] == data["passages"][0].split()[0]]:
            for field, (question, options) in PAPER_QUESTIONS.items():
                value = "unknown"
                if text in data["passages"]:
                    value = "omit" if field == "term" else "draw" if key == "ar" else "no_input"
                yield (*ask("papers", text, field, question, options, value), "facts")


def fictional_passages():
    texts = {
        "draw": "A gap in the lagged target input is filled with a conditional predictive draw.",
        "no_input": "The recurrent network has no direct target input requiring replacement.",
    }
    for name in ("Alder", "Birch"):
        for action, sentence in texts.items():
            yield f"{name} (fictional). {sentence} Omit the missing target's likelihood term.", action


def name_control():
    for text, action in fictional_passages():
        for field, (question, options) in PAPER_QUESTIONS.items():
            value = action if field == "input" else "omit"
            yield (*ask("fictional", text, field, question, options, value), "facts")


def report_facts():
    for complete, c, _ in report_cases():
        records = "\n\n".join(complete["prompt"].split("\n\n")[1:6])
        values = dict(cedar="no" if c["state"] == "changed" else "yes", pine="no",
                      policy="unknown" if c["state"] == "omitted" else "yes")
        for field, question in REPORT_QUESTIONS.items():
            task, case = ask("report", records, field, question, ["yes", "no", "unknown"], values[field])
            yield task, dict(case, parent=complete["id"], reverse=c["reverse"]), "facts"


def design(stage):
    check(stage in STAGES, "Unknown decomposition")
    if stage.endswith("-roles"):
        return list(roles(read_json(BANK / (stage.split("-")[0]+".json"))))
    if stage == "names":
        return list(name_control())
    if stage == "paper-facts":
        return list(paper_facts())
    if stage == "report-facts":
        return list(report_facts())
    schedule = []
    for c in paper_cases():
        t = c["task"]
        records = "\n".join(f"{i}. {s}" for i, s in enumerate(t["passages"], 1))
        prompt = ("Use only these records. Judge the claim as supported, contradicted or unestablished.\n"
                  "Compare the two papers at a single missing target inside the observed series. "
                  "Use only an explicit missing-target description for each method.\n"
                  f"Claim: {t['claim']}\nRecords:\n{records}\n"
                  'Return one JSON object with a single field "decision".')
        item = dict(id=text_hash(prompt), prompt=prompt, fields={"decision": list(OPPOSITE)})
        schedule.append((item, c, "short"))
    return schedule


def collect(stage, rows):
    """Bind answers by the exact sentence or report. Never infer a fact from its key."""
    responses = {r["id"]: r["observed"] for r in rows}
    tasks = design(stage)
    check(len(responses) == len(rows) == len(tasks) and
          responses.keys() == {t["id"] for t, _, _ in tasks}, "Missing or duplicate extraction")
    indexed = {}
    for task, c, _ in tasks:
        record = c.get("parent", c["sentence"])
        field, = task["fields"]
        value = responses[task["id"]]
        check(value.keys() == {field} and value[field] in task["fields"][field], "Invalid value")
        parts = indexed.setdefault(record, {})
        check(field not in parts, "Duplicate fact")
        parts[field] = value[field]
    return indexed


def role_label(parts, prefix):
    check(parts.keys() == {"assignment", "requirement"}, "Missing role")
    a, b = parts["assignment"], parts["requirement"]
    check(a == "none" or b == "none", "Multiple roles in one sentence")
    if a != "none":
        return prefix+a
    return "rule_"+b if b != "none" else "none"


def compare_procedures(passages, records, names, negative):
    """A term alone cannot establish what happens to a network input."""
    check(len(set(names)) == len(names) == 2, "Expected two different sources")
    check(len(passages) == len(set(passages)), "Repeated passage")
    facts, evidence = {}, []
    for position, text in enumerate(passages, 1):
        author = text.split()[0]
        check(author in names and text in records, "Missing or unknown source")
        row = records[text]
        check(row.keys() == PAPER_QUESTIONS.keys() and
              all(row[k] in options for k, (_, options) in PAPER_QUESTIONS.items()), "Invalid observation")
        if set(row.values()) == {"unknown"}:
            continue
        check(author not in facts and "unknown" not in row.values(), "Duplicate or partial procedure")
        facts[author] = row
        evidence.append(position)
    decision = UNKNOWN
    if len(facts) == 2:
        same = decide("equal", [facts[name]["input"] for name in names])
        decision = same if negative else OPPOSITE[same]
    return dict(decision=decision, evidence=evidence, procedures=facts)


def report_implications(parts):
    check(parts.keys() == REPORT_QUESTIONS.keys() and set(parts.values()) <= {"yes", "no", "unknown"},
          "Invalid report readings")

    def action(direct):
        if direct == "no":
            return "unused"
        if direct == "unknown" or parts["policy"] == "unknown":
            return "unknown"
        return "required" if parts["policy"] == "yes" else "unused"

    first, second = action(parts["cedar"]), action(parts["pine"])
    same = "unknown" if "unknown" in (first, second) else "yes" if first == second else "no"
    return dict(direct_sensor_input_to_Cedar=parts["cedar"], predictive_draw_for_Cedar=first,
                predictive_draw_for_Pine=second, same_draw_policy_for_both_here=same)


def paper_composition(rows):
    """Score both a comparison and the trace from which it follows."""
    parts = collect("paper-facts", rows)
    output = []
    for c in paper_cases():
        passages, key = c["task"]["passages"], c["expected"]
        try:
            observed = compare_procedures(passages, parts, ("DeepAR", "DeepState"), c["negative"])
        except ValueError:
            observed = {}
        expected = {}
        for pos in key["evidence"]:
            source = passages[pos-1].split()[0]
            expected[source] = dict(input="draw" if source == "DeepAR" else "no_input", term="omit")
        output.append(dict(case=c["task"]["id"], state=c["state"], valid=bool(observed),
                           decision=observed.get("decision") == key["decision"],
                           evidence=observed.get("evidence") == key["evidence"],
                           procedures=observed.get("procedures") == expected, predicted=observed))
    return output


def report_composition(rows, baseline):
    """Hold the last two original selections fixed on every report, even when wrong."""
    parts = collect("report-facts", rows)
    before = {r["case"]: r for r in baseline}
    check(len(before) == len(baseline) and before.keys() == parts.keys(), "Unpaired reports")
    output = []
    for uid, facts in parts.items():
        c = before[uid]
        derived = report_implications(facts)
        observed = {**c["observed"], **derived}
        key = c["expected"]
        errors = [k for k, v in key.items() if observed[k] != v]
        output.append(dict(case=uid, reverse=c["reverse"], state=c["state"], observed=observed,
                           expected=key, errors=errors, derived_correct=not derived.keys() & set(errors),
                           original_correct=not derived.keys() & set(c["errors"]),
                           all_facts=facts == dict(cedar=key["direct_sensor_input_to_Cedar"],
                                                   pine="no", policy="unknown" if c["state"] == "omitted"
                                                   else "yes")))
    return output


def name_pairs(rows):
    """Cross the two descriptions for each name without asking for additional verdicts."""
    from itertools import product

    facts = collect("names", rows)
    passages = list(fictional_passages())
    output = []
    for (a, first), (b, second), neg in product(passages[:2], passages[2:], (0, 1)):
        try:
            answer = compare_procedures([a, b], facts, ("Alder", "Birch"), neg)
        except ValueError:
            # A partial observation is a failed pair. Keep independent pairs scoreable.
            answer = {}
        expected = "supported" if (first == second) == bool(neg) else "contradicted"
        observations = {"Alder": dict(input=first, term="omit"), "Birch": dict(input=second, term="omit")}
        output.append(dict(first=first, second=second, claim="same" if neg else "different",
                           predicted=answer, valid=bool(answer), decision=answer.get("decision") == expected,
                           exact=answer == dict(decision=expected, procedures=observations, evidence=[1, 2])))
    return output
