"""Calculate two fields from displayed, templated records, without source slots or a key."""

import re

from ra_sources import check
from review_exercises import OPPOSITE, UNKNOWN, decide, index


def operations(rules):
    """Keep only the claims, comparison and capture expressions supplied by the task designer."""
    result = {}
    for rule in rules:
        patterns = [re.compile(pattern) for _, pattern in rule["operands"]]
        check(patterns and all(p.groups == 1 for p in patterns), "Need one capture per operand")
        check(len(rule["claims"]) == 2, "Need a claim and its opposite")
        for negative, claim in enumerate(rule["claims"]):
            check(claim and claim not in result, "Ambiguous claim")
            result[claim] = rule["operation"], patterns, negative
    return result


def calculate(claim, passages, comparisons):
    """Only for the declared templates. An absent capture can also mean a wording change."""
    check(claim in comparisons, "Unknown claim")
    operation, patterns, negative = comparisons[claim]
    check(isinstance(passages, list) and all(isinstance(p, str) and p.strip() for p in passages),
          "Invalid displayed records")
    citations, values = set(), []
    for pattern in patterns:
        hits = [(i, m.group(1)) for i, text in enumerate(passages, 1)
                for m in pattern.finditer(text)]
        check(len(hits) <= 1, "Ambiguous matches for " + pattern.pattern)
        if hits:
            slot, value = hits[0]
            check(value and value.strip(), "Empty capture")
            citations.add(slot)
            values.append(value)
        else:
            values.append(None)
    missing = [i for i, value in enumerate(values, 1) if value is None]
    result = UNKNOWN if missing else decide(operation, values)
    return dict(decision=OPPOSITE[result] if negative else result, evidence=sorted(citations),
                missing_operands=missing, values=values, operation=operation)


def solve(tasks, rules):
    comparisons = operations(rules)
    return [dict(id=uid, **calculate(row["claim"], row["passages"], comparisons))
            for uid, row in index(tasks).items()]
