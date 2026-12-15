"""Shared, deterministic reference checks for the small development bank."""


def answerability_expected(group, case_id, shown_passages, answer_key):
    """Sufficiency is independent of whether a proposition is true or false."""
    if group == "transfer":
        return case_id in {"inside", "outside"}
    if group not in {"sufficient", "missing", "ra_guard", "fresh_retrieval"}:
        raise ValueError(f"Unknown evidence source: {group}")
    if case_id not in answer_key:
        raise ValueError(f"Unknown paired case: {case_id}")
    # The full scope_a record establishes that the fifth clinic has no outcome.
    # It cannot settle whether that clinic's waiting times fell.
    return case_id != "scope_a" and set(answer_key[case_id]["evidence"]) <= set(shown_passages)


def merge_query_rankings(per_arm):
    """Keep each prompt arm's actual ranker calls under its own result name."""
    combined = {}
    for arm, readings in per_arm.items():
        for reader, selections in readings.items():
            key = f"{arm}_{reader}"
            if key in combined:
                raise ValueError(f"Repeated arm and reader: {key}")
            combined[key] = selections
    return combined


def route_selection(first_query_hits, second_query_hits):
    """Keep one distinct hit per generated query under the two-passage limit."""
    if not isinstance(first_query_hits, (list, tuple)) or not isinstance(second_query_hits, (list, tuple)):
        raise ValueError("Each routed query must provide an ordered hit list")
    selected = []
    for hits in (first_query_hits, second_query_hits):
        for hit in hits:
            if type(hit) is not int or not 1 <= hit <= 4:
                raise ValueError("Passage IDs must be integers from 1 to 4")
        pick = next((value for value in hits if value not in selected), None)
        if pick is not None:
            selected.append(pick)
    return selected


def query_distinctness(pair):
    if len(pair) != 2 or any(not isinstance(q, str) for q in pair):
        raise ValueError("Each family needs exactly two generated query strings")
    return len(set(pair))


def citation_check(citations, shown_passages, required):
    shown = set(shown_passages)
    valid = (isinstance(citations, list) and bool(citations)
             and all(type(value) is int and 1 <= value <= 4 for value in citations)
             and len(set(citations)) == len(citations))
    cited = set(citations) if valid else set()
    shown_only = valid and cited <= shown
    return {"valid_ids": valid, "shown_only": shown_only,
            "complete_support": shown_only and set(required) <= cited}
