"""Check one exclusive rule on two subjects and audit changes to the displayed facts."""

from collections import Counter
from itertools import permutations, product

from collect_tool_outputs import read_json
from ra_sources import check
from reasoning_cases import BANK, apply_labels, classify, checked_cases

TOPICS = ("port", "observatory", "cohorts")
VOCAB = ("mapping", "codes", "patterns", "exclusive", "other", "claims", "subjects")


def vocabulary(name):
    check(name in TOPICS, "Unsupported topic")
    data = read_json(BANK / (name+".json"))
    return {**{k: data[k] for k in VOCAB}, "assignment_label": data.get("assignment_label", "cargo_")}


def resolve(topic, claim, records):
    """Infer scope, including a specific reason to defer. No reference key or choice set."""
    check(isinstance(records, list) and all(isinstance(s, str) and s for s in records), "Bad record list")
    check(claim in topic["claims"], "Unrecognized claim")
    labels = classify(topic, records)
    prefix = topic["assignment_label"]
    answer = apply_labels(labels, topic["claims"].index(claim), prefix)
    code, = [v[len(prefix):] for v in labels.values() if v.startswith(prefix)]
    notices = [v[5:] for v in labels.values() if v.startswith("rule_")]
    if len(notices) == 1:
        subject = topic["subjects"][int(code != notices[0])]
        action = "check_compliance"
    else:
        subject = None
        action = "reconcile_rules" if notices else "obtain_rule"
    return dict(answer, subject=subject, next_check=action, assigned=code, notices=sorted(notices))


def displays(name):
    """Expected locations and scope come from the experimental changes, before parsing."""
    topic = vocabulary(name)
    if name != "cohorts":
        for c in checked_cases(read_json(BANK / (name+".json"))):
            yield c["task"]["claim"], c["task"]["passages"], c["assignment"], c["state"], c["expected"]
        return
    for (a,b), version, reverse, neg in product(permutations(topic["codes"]), range(2), range(2), range(2)):
        for state, notices in (("absent", []), ("target", [a]), ("other", [b]), ("conflict", [a,b])):
            records = [topic["mapping"][version].format(a,b),
                       *(topic["exclusive"][version].format(x) for x in notices),
                       *topic["other"][len(notices):]]
            positions = [1+i for i in range(1+len(notices))]
            if reverse:
                records.reverse()
                positions = sorted(5-i for i in positions)
            truth = ("supported" if (state == "target") != bool(neg) else "contradicted")
            key = dict(decision=truth if len(notices) == 1 else "unestablished", evidence=positions)
            yield topic["claims"][neg], records, a, state, key


def audit_topic(name):
    """Check arbitrary permutations, edits to exactly one rule and unsupported inputs."""
    topic = vocabulary(name)
    counts = Counter()
    unique = set()
    for claim, original, code, state, key in displays(name):
        counts["original"] += 1
        scope = dict(target=topic["subjects"][0], other=topic["subjects"][1]).get(state)
        action = dict(absent="obtain_rule", conflict="reconcile_rules").get(state, "check_compliance")
        other, = [v for v in topic["codes"] if v != code]
        notices = dict(target=[code], other=[other], absent=[], conflict=sorted([code, other]))[state]
        for perm in permutations(range(4)):
            shown = [original[i] for i in perm]
            actual = resolve(topic, claim, shown)
            cited = [i for i, j in enumerate(perm, 1) if j+1 in key["evidence"]]
            check(actual == dict(subject=scope, decision=key["decision"], evidence=cited,
                                assigned=code, next_check=action, notices=notices), f"Wrong scope {shown}")
            counts["permutations"] += 1
            unique.add((claim, tuple(shown)))

        def edit(position, replacement, remaining, cited):
            altered = original.copy()
            altered[position-1] = replacement
            ans = resolve(topic, claim, altered)
            subject = (topic["subjects"][0 if code in remaining else 1] if remaining else None)
            decision = ("supported" if (code in remaining) == (claim == topic["claims"][0])
                        else "contradicted") if remaining else "unestablished"
            check(ans == dict(subject=subject, decision=decision, evidence=sorted(cited),
                              assigned=code, notices=remaining,
                              next_check="check_compliance" if remaining else "obtain_rule"),
                  f"Wrong revision {original} -> {altered}")
            counts["add_rule" if not notices else "remove_rule"] += 1

        # Every designed mapping is at the start or end of the original display.
        base = 1 if original[0] not in topic["other"] else 4
        positions = sorted(set(key["evidence"])-{base}, reverse=base == 4)
        if not notices:
            index = 2 if base == 1 else 3
            example = topic["mapping"][0].format(code, other)
            version = int(original[base-1] != example)
            for v in (code, other):
                edit(index, topic["exclusive"][version].format(v), [v], [base, index])
        for i, pos in enumerate(positions):
            remaining = [[other], [code]][i] if state == "conflict" else []
            edit(pos, topic["other"][len(notices)-1], remaining, set(key["evidence"])-{pos})
    counts["distinct_permutations"] = len(unique)
    a, b = topic["codes"]
    mapping, alternate = [s.format(a,b) for s in topic["mapping"]]
    first, second = [s.format(a) for s in topic["exclusive"]]
    x, y, z = topic["other"]
    claim = topic["claims"][0]
    for label, text, records in (
        ("unknown", claim, [mapping, first+" Additional exception.", x, y]),
        ("duplicate", claim, [mapping, first, first, x]),
        ("repeated_rule", claim, [mapping, first, second, x]),
        ("missing_mapping", claim, [first, x, y, z]),
        ("two_mappings", claim, [mapping, alternate, first, x]),
        ("ambiguous", claim, [mapping+" "+alternate, first, x, y]),
        ("different_claim", claim+" Probably.", [mapping, first, x, y]),
        ("malformed", claim, [mapping, first, [x], y]),
        ("incomplete", claim, [mapping, first, x]),
    ):
        try:
            resolve(topic, text, records)
        except ValueError:
            counts["rejected"] += 1
        else:
            raise ValueError("Accepted invalid "+label)
    return dict(counts)


def audit():
    return {name: audit_topic(name) for name in TOPICS}


def read_recurrences(records):
    """Read only the declared report forms. No variant ID, answer key or ordering."""
    from reasoning_facts import report_implications

    check(isinstance(records, list) and len(records) == 5 and
          all(isinstance(r, str) for r in records) and len(set(records)) == 5,
          "Expected five unique report records")
    bank = read_json(BANK / "forecast_report.json")
    remaining = set(records)
    for name in ("introduction", "limitations"):
        check(bank[name] in remaining, "Changed context")
        remaining.remove(bank[name])
    policy = {bank["implementation"]: "yes", bank["other"]: "unknown",
              "The team never supplies a draw to either network.": "no"}
    pine_direct = ("Pine generates state-space parameters using g[t+1] = G(g[t], x[t+1], y[t]). "
                   "The current sensor reading enters G directly.")
    methods = {
        "cedar": (set(bank["sections"].values()), "F(h[t], x[t+1]", "Cedar"),
        "pine": ({bank["pine"], pine_direct}, "G(g[t], x[t+1]", "Pine"),
    }
    facts = {}
    for name, (sentences, prefix, subject) in methods.items():
        matches = remaining & sentences
        check(len(matches) == 1, "Missing or ambiguous recurrence")
        text = matches.pop()
        remaining.remove(text)
        options = {prefix+")": "no", prefix+", y[t])": "yes"}
        values = [v for formula, v in options.items() if formula in text]
        check(subject in text and len(values) == 1, "Unsupported subject or formula")
        facts[name] = values[0]
    rule, = remaining
    check(rule in policy, "Unknown policy")
    facts["policy"] = policy[rule]
    return dict(facts=facts, implications=report_implications(facts))


def report_audit():
    """Check actual displayed recurrences against each frozen report key."""
    from reasoning_synthesis import report_cases

    results = {}
    for task, case, _ in report_cases():
        findings = read_recurrences(task["prompt"].split("\n\n")[1:6])
        check(all(case["expected"][k] == v for k, v in findings["implications"].items()),
              "Inconsistent report key")
        check(results.setdefault(case["state"], findings) == findings, "Order changed interpretation")
    return results


def draw_conflicts(answer):
    """Test what follows from the two stated actions, even if both are wrong."""
    cedar, pine = answer["predictive_draw_for_Cedar"], answer["predictive_draw_for_Pine"]
    check({cedar, pine} <= {"required", "unused", "unknown"}, "Invalid draw decision")
    comparison = "unknown" if "unknown" in (cedar, pine) else "yes" if cedar == pine else "no"
    warnings = []
    if answer["same_draw_policy_for_both_here"] != comparison:
        warnings.append("draw_comparison_conflict")
    if answer["direct_sensor_input_to_Cedar"] == "no" and cedar != "unused":
        warnings.append("draw_without_input")
    return warnings
