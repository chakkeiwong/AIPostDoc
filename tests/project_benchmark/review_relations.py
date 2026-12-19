"""Check pairs without grades, then test the use of one checked answer per family."""

from collections import Counter, defaultdict
from itertools import product

from collect_tool_outputs import read_json
from ra_sources import check
from reasoning_cases import BANK
import replay_review
from review_exercises import FIELDS, OPPOSITE, UNKNOWN, failures


def transform(answer, changes, size, options=None):
    """Use a declared relationship, never the other reply or its correct answer."""
    check(set(changes) <= {"negated", "reordered", "paraphrased", "edited"}, "Unknown relationship")
    out = {name: answer[name] for name in FIELDS}
    check(out["decision"] in OPPOSITE and isinstance(out["evidence"], list) and
          all(type(i) is int and 1 <= i <= size for i in out["evidence"]) and
          out["evidence"] == sorted(set(out["evidence"])), "Invalid decision or position")
    if "negated" in changes:
        out["decision"] = OPPOSITE[out["decision"]]
    if "reordered" in changes:
        out["evidence"] = sorted(size+1-i for i in out["evidence"])
    if "edited" in changes:
        check(len(changes) == 1 and options and set(options) == set(FIELDS[2:]), "Need binary alternatives")
        out["decision"] = OPPOSITE[out["decision"]]
        for field, alternatives in options.items():
            check(len(alternatives) == len(set(alternatives)) == 2 and out[field] in alternatives,
                  "Invalid edited alternatives")
            out[field], = (v for v in alternatives if v != out[field])
    return out


def compare(left, right, axis, size, options=None):
    """A disagreement implicates the pair. It cannot locate the wrong member."""
    predicted = transform(left, {axis}, size, options)
    actual = transform(right, set(), size)
    errors = failures(actual, predicted)
    if axis == "edited" and left["decision"] == UNKNOWN and "decision" not in errors:
        errors.append("decision")
    return errors


def assess(families):
    """Families contain a checked original, all declared changes and the same number of records."""
    counts = defaultdict(Counter)
    issues = defaultdict(Counter)
    pairs = defaultdict(list)
    total = edited_keys = assessed = exact = 0
    for members, axes, size, options in families:
        total += 1
        if options:
            states = {(), ("paraphrased",), ("edited",)}
        else:
            states = {tuple(a for a, on in zip(axes, mask) if on) for mask in product((0, 1), repeat=len(axes))}
        check(set(members) == states, "Missing or duplicate relationship")
        root = members[()]["expected"]
        for changes, member in members.items():
            inferred = transform(root, changes, size, options)
            check(inferred == member["expected"], "Invalid derived answer")
            errors = failures(member["observed"], inferred)
            check(set(errors) == set(member["errors"]), "Different grade")
            assessed += 1
            exact += int(not errors)
            if changes:
                edited_keys += 1
            for axis in changes:
                before = members[tuple(a for a in changes if a != axis)]
                # Neither key is passed to compare. Compare with both keys only afterwards.
                flags = compare(before["observed"], member["observed"], axis, size, options)
                check(not compare(before["expected"], inferred, axis, size, options),
                      "False warning on valid references")
                bad = bool(before["errors"] or errors)
                counts[axis]["pairs"] += 1
                counts[axis]["flagged"] += int(bool(flags))
                counts[axis]["false_flags"] += int(bool(flags) and not bad)
                counts[axis]["unflagged_errors"] += int(not flags and bad)
                counts[axis]["both_exact"] += int(not bad)
                issues[axis].update(flags)
                pairs[axis].append(dict(left=before["ref"], right=member["ref"], flags=flags,
                                         either_incorrect=bad))
    check(total and total+edited_keys == assessed, "Invalid family size")
    return dict(answers=assessed, exact=exact, starting_keys=total, derived_keys=edited_keys,
                counts={k: dict(v) for k, v in counts.items()},
                fields={k: dict(v) for k, v in issues.items()}, pairs=dict(pairs))


def add(group, changes, row, stage, i):
    check(changes not in group, "Repeated member")
    group[changes] = dict(ref=f"{stage}/{i}", expected=row["expected"],
                          observed=row["observed"], errors=row["errors"])


def old_exercises(stages):
    for stage in ("fresh", "reserve", "legacy"):
        groups = defaultdict(dict)
        for i, row in enumerate(stages[stage]["details"], 1):
            records = tuple(row["passages"])
            check(len(records) == len(set(records)) >= 2, "Ambiguous display")
            key = row["topic"], min(records, records[::-1])
            groups[key][i] = row
        for group in groups.values():
            first = next(iter(group.values()))
            members = {}
            check(len({r["claim"] for r in group.values()}) == 2, "Need two opposed claims")
            for i, row in group.items():
                axes = []
                if row["claim"] != first["claim"]:
                    axes.append("negated")
                if row["passages"] != first["passages"]:
                    axes.append("reordered")
                add(members, tuple(axes), row, stage, i)
            yield members, ("negated", "reordered"), len(first["passages"]), None


def old_copies(stages):
    copies = read_json(BANK.parent / "report/copies.json")
    rows = stages["report-copies"]["details"]
    check({r["topic"] for r in rows} == {c["id"] for c in copies}, "Missing topics")
    for c in copies:
        members = {}
        for i, row in enumerate(rows, 1):
            if row["topic"] == c["id"]:
                variant = row["variant"]
                check(row["claim"] == c["claim"] and row["test_copy"] == c[variant], "Different test copy")
                changes = {"original": (), "paraphrase": ("paraphrased",), "reversal": ("edited",)}
                add(members, changes[variant], row, "report-copies", i)
        yield members, (), 1, c["options"]


def current(rows):
    groups = defaultdict(dict)
    axes = (("negative", "negated"), ("reverse", "reordered"), ("phrasing", "paraphrased"))
    for row in rows:
        # Use the design solely to group identical evidence states. No fact may change in this test.
        key = row["state"], row["assignment"]
        changes = tuple(label for field, label in axes if row[field])
        add(groups[key], changes, row, row["stage"], row["row"])
    active = tuple(label for field, label in axes if rows[0][field] is not None)
    index = {f"{r['stage']}/{r['row']}": r for r in rows}
    check(len(index) == len(rows), "Duplicate display")
    for group in groups.values():
        for changes, item in group.items():
            this = index[item["ref"]]
            style = ("paraphrased",) if "paraphrased" in changes else ()
            check(style in group, "Missing original display")
            base = index[group[style]["ref"]]
            visible = this["passages"]
            check(len(visible) == len(rows[0]["passages"]) and
                  visible == (base["passages"][::-1] if "reordered" in changes else base["passages"])
                  and (this["claim"] != base["claim"]) == ("negated" in changes), "Changed question or order")
        yield group, active, len(rows[0]["passages"]), None


def analyze(rows):
    previous = replay_review.replay()
    results = dict(exercises=assess(old_exercises(previous)), copies=assess(old_copies(previous)))
    for topic in ("port", "coverage", "papers", "observatory"):
        selected = [r for r in rows if r["arm"] == "A" and r["topic"] == topic]
        if selected:
            results[topic] = assess(current(selected))
    return results
