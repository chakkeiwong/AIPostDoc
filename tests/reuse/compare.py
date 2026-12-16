"""Small offline comparison using the upstream implementations in sources.py."""

import argparse
from contextlib import closing, redirect_stdout
from io import BytesIO, StringIO
from itertools import zip_longest
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
import tarfile
import tempfile

from sources import CACHE, HERE, SURVEY, check_sources


RA_REV = "d9f53a12ee4394b629f64d9886789d97742cbb49"
READERS = ("sqlite", "ra", "guard")
COMBINATIONS = ("ra_guard", "guard_ra")


def read_with_ra(cases):
    # The neighboring worktree may contain a newer, uncommitted ranking implementation.
    repo = os.environ.get("RA_REPO", HERE.parents[2] / "ResearchAssistant")
    python = os.environ.get("RA_PYTHON", Path.home() / ".venvs/research-assistant-mcp/bin/python")
    tree = subprocess.check_output(
        ["git", "-C", repo, "archive", RA_REV, "src/research_assistant"]
    )
    with tempfile.TemporaryDirectory() as tmp:
        with tarfile.open(fileobj=BytesIO(tree)) as archive:
            archive.extractall(tmp, filter="data")
        return json.loads(subprocess.check_output(
            [python, "-I", "-B", HERE / "passages.py", Path(tmp) / "src"],
            input=json.dumps(cases), text=True,
        ))


def sqlite_rank(query, passages, limit=2):
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE VIRTUAL TABLE records USING fts5(passage)")
        db.executemany("INSERT INTO records VALUES (?)", [(text,) for text in passages])
        terms = " OR ".join(f'"{term}"' for term in re.findall(r"\w+", query))
        return [r[0] for r in db.execute(
            "SELECT rowid FROM records WHERE records MATCH ? ORDER BY rank, rowid LIMIT ?",
            (terms, limit),
        )]


def guard_rank(query, passages, *, distinct_text=False):
    from guard import _bm25_best

    # Upstream selects one candidate. Recompute on the remainder for the second slot.
    pool = list(range(1, len(passages) + 1))
    result = []
    for _ in range(2):
        hit = _bm25_best(query, pool, passages)
        if hit is None:
            break
        result.append(hit)
        if distinct_text:
            pool = [i for i in pool if passages[i-1] != passages[hit-1]]
        else:
            pool.remove(hit)
    return result


def alternate(first, second):
    picks = (x for row in zip_longest(first, second) for x in row if x is not None)
    return list(dict.fromkeys(picks))[:2]


def combine(first, second):
    return {k: alternate(first[k], second[k]) for k in first}


def retrieve(cases, readers=READERS + COMBINATIONS):
    needed = {part for name in readers for part in name.split("_")}
    ra = read_with_ra(cases) if "ra" in needed else {}
    runs = {}
    for name, rank in (("sqlite", sqlite_rank), ("guard", guard_rank)):
        if name in needed:
            runs[name] = {c["id"]: rank(c["question"], c["passages"]) for c in cases}
    if "ra" in needed:
        runs["ra"] = {k: v["selected"] for k, v in ra.items()}
    for name in COMBINATIONS:
        if name in readers:
            a, b = name.split("_")
            runs[name] = combine(runs[a], runs[b])
    runs = {name: runs[name] for name in readers}
    return runs, {k: v["status"] for k, v in ra.items()}


def two_searches(cases, queries, readers=READERS):
    if not isinstance(queries, dict) or set(queries) != {c["id"][:-2] for c in cases}:
        raise ValueError("Supply queries for every question family exactly once")
    for pair in queries.values():
        if not isinstance(pair, list) or len(pair) != 2 or not all(
            isinstance(q, str) and re.search(r"\w", q) for q in pair
        ):
            raise ValueError("Each family requires two nonempty search strings")
    assisted = {}
    for i in range(2):
        runs, _ = retrieve([
            {**c, "question": queries[c["id"][:-2]][i]} for c in cases
        ], readers)
        for name in readers:
            picks = assisted.setdefault(name, {})
            for k, ids in runs[name].items():
                picks.setdefault(k, []).extend(ids[:1])
    return assisted


def diagnostics(cases):
    """Reverse the input order and separately run two manually specified searches."""
    reversed_runs, _ = retrieve([{**c, "passages": c["passages"][::-1]} for c in cases])
    for selected in reversed_runs.values():
        for k, ids in selected.items():
            selected[k] = [5 - i for i in ids]  # Return original one-based passage IDs.
    queries = json.loads((HERE / "assisted_queries.json").read_text())
    return {"reverse_passage_order": reversed_runs, "manual_queries": two_searches(cases, queries)}


def pair_scores(passed):
    from consistency import compute_consistency_score
    from expect import Expect

    pairs = {k: [k[:-1] + "b"] for k in passed if k.endswith("_a")}
    groups = {k[:-2]: [passed[k], passed[b]] for k, (b,) in pairs.items()}
    check = Expect.aggregate(list(groups.values())).tolist()
    with redirect_stdout(StringIO()):
        # DROP indexes both maps even in its exact-match mode.
        percent = compute_consistency_score(pairs, passed, passed, passed, passed)
    if percent != (sum(check) / len(groups)) * 100:
        raise ValueError("CheckList and DROP disagree on pair consistency")
    return {"cases": sum(passed.values()), "pairs": sum(check),
            "misses": [k for k, ok in passed.items() if not ok]}


def support(picks, key):
    from scifact.metrics import contains_evidence

    return {k: contains_evidence(set(picks[k]), [set(row["evidence"])])
            for k, row in key.items()}


def orders(cases):
    for case in cases:
        for order in ("ab", "ba"):
            options = case["options"]
            yield {**case, "order": order, "options": options if order == "ab" else options[::-1]}


def check_picks(picks):
    if (not isinstance(picks, list) or len(picks) > 2
            or any(type(x) is not int or not 1 <= x <= 4 for x in picks)
            or len(set(picks)) != len(picks)):
        raise ValueError("Cite up to two distinct passage numbers from 1 to 4")


def selections(cases, paths):
    """Score other retrievers' saved rankings on the same two-slot budget."""
    if not 1 <= len(paths) <= 2:
        raise ValueError("Supply one or two selection files")
    runs = {}
    for name, path in zip(("first", "second"), paths):
        data = json.loads(path.read_text())
        if not isinstance(data, dict) or set(data) != {c["id"] for c in cases}:
            raise ValueError("Supply selections for every case, including empty lists")
        for picks in data.values():
            check_picks(picks)
        runs[name] = data
    if len(paths) == 2:
        runs["first_second"] = combine(runs["first"], runs["second"])
        runs["second_first"] = combine(runs["second"], runs["first"])
    return runs


def control_passages(cases, missing):
    # Deliberately supplied reader controls. Never provide these to a retriever.
    key = json.loads((HERE / "key.json").read_text())
    records = {c["id"]: c["passages"] for c in cases}
    selected = {}
    for k, texts in records.items():
        evidence = key[k]["evidence"]
        if missing:
            a, b = records[k[:-1] + "a"], records[k[:-1] + "b"]
            shared, = [i for i in evidence if a[i - 1] == b[i - 1]]
            distractor = next(i for i in range(1, len(texts) + 1) if i not in evidence)
            evidence = sorted([shared, distractor])
        selected[k] = evidence
    return selected


def advice(cases, name, queries, paths):
    """Expose only available evidence. The reader may need to withhold a decision."""
    if name == "all":
        selected = {c["id"]: range(1, len(c["passages"]) + 1) for c in cases}
    elif name in ("sufficient", "missing"):
        selected = control_passages(cases, name == "missing")
    elif paths:
        runs = selections(cases, paths)
        selected = runs["first_second"] if len(paths) == 2 else runs["first"]
    elif queries:
        selected = two_searches(cases, json.loads(queries.read_text()), (name,))[name]
    else:
        selected = retrieve(cases, (name,))[0][name]
    return [
        {"id": c["id"], "question": c["question"],
         "passages": {i: c["passages"][i - 1] for i in selected[c["id"]]},
         "task": "Use only the excerpts shown. Cite their numbers. If evidence is missing, "
                 "say what you need. Explain what the PI can conclude and suggest a next check."}
        for c in cases
    ]


def scipivot(predictions, key):
    from pivots import parse_choice

    expected = {(k, order) for k in key for order in ("ab", "ba")}
    ids = [(p["id"], p["order"]) for p in predictions]
    if set(ids) != expected or len(ids) != len(expected):
        raise ValueError("Supply exactly one answer per case and order")
    for field in ("condition", "engine", "model", "effort", "stage"):
        if len({p.get(field) for p in predictions}) != 1:
            raise ValueError(f"Mixed {field} values. Score each condition separately.")
    refs = [{"id": k, "reference_answer": v["reference_answer"]} for k, v in key.items()]
    with tempfile.TemporaryDirectory() as tmp:
        ref, pred = Path(tmp) / "key.json", Path(tmp) / "answers.json"
        ref.write_text(json.dumps(refs))
        # Supply one complete condition without the optional upstream stage filter.
        pred.write_text(json.dumps([
            {k: p[k] for k in ("id", "order", "response")} for p in predictions
        ]))
        summary = subprocess.check_output(
            [sys.executable, "-B", CACHE / "pivots.py", pred, "--questions", ref], text=True,
        )
    # The published CLI averages both orders. Also require correct answers to both.
    hits = {k: [] for k in key}
    for p in predictions:
        ref = key[p["id"]]["reference_answer"]
        choice = parse_choice(p["response"])
        hits[p["id"]].append(choice == (ref if p["order"] == "ab" else flip(ref)))
    accuracy = float(re.search(r"accuracy\s*:\s*([\d.]+)%", summary)[1])
    # SciPIvot prints percentages to one decimal place.
    if accuracy != float(f"{100 * sum(map(sum, hits.values())) / len(ids):.1f}"):
        raise ValueError("Published score disagrees with order handling")
    return accuracy, {k: all(v) for k, v in hits.items()}


def flip(choice):
    return {"A": "B", "B": "A"}[choice]


def score(predictions, key):
    accuracy, decisions = scipivot(predictions, key)
    evidence = {k: True for k in key}
    for p in predictions:
        picks = p["evidence"]
        check_picks(picks)
        k = p["id"]
        evidence[k] &= support({k: picks}, {k: key[k]})[k]
    return {"choice_percent": accuracy, "both_orders": pair_scores(decisions),
            "complete_evidence": pair_scores(evidence),
            "joint": pair_scores({k: decisions[k] and evidence[k] for k in key}),
            "explanation_and_next_action": "reader review required"}


def controls(cases):
    from aris import norm_doi
    from episode import grade
    from flaws import best_subspan_similarity

    records = {case["id"]: case for case in cases}
    citations = {}
    for k in ("citation_a", "citation_b"):
        link = records[k]["passages"][0].split()[-1].rstrip(".")
        citations[k] = norm_doi(link) == norm_doi("arXiv:2503.14499")
    # Two switches in a hypothetical assessment: correct answer and complete evidence.
    truth = {"00": 0, "01": 0, "10": 0, "11": 1}
    choice_only = {"00": 0, "01": 0, "10": 1, "11": 1}
    contrast = grade(truth, choice_only, {})
    bad = json.loads((SURVEY / "deliberately_wrong_explanation.json").read_text())
    target = bad["seeds_a"]["revision"].split(". ", 1)[1]
    return {"arxiv_id_matches": citations,
            "flaws_exact_span": best_subspan_similarity(target, [target], 1),
            "flaws_wrong_span": best_subspan_similarity("Both rows use seed 97701.", [target], 1),
            "whatworked_synthetic_interaction_error": contrast["interaction_mae"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--prompts", action="store_true", help="Print public cases in both orders")
    mode.add_argument("--questions", action="store_true", help="Print questions without evidence or options")
    mode.add_argument("--records", action="store_true", help="Print questions and passages for retrieval")
    mode.add_argument("--selections", type=Path, nargs="+", help="Compare one or two saved rankings")
    mode.add_argument("--queries", type=Path, help="Try two new searches per question family")
    mode.add_argument("--answers", type=Path, help="Score one condition from a JSON array")
    parser.add_argument("--advice", choices=("all", "sufficient", "missing", "selected", *READERS, *COMBINATIONS),
                        help="Export open questions with the passages returned by a retriever")
    args = parser.parse_args()
    cases = json.loads((HERE / "questions.json").read_text())
    if args.advice:
        if args.answers or args.prompts or args.questions or args.records:
            parser.error("--advice exports open questions independently of forced choices")
        if bool(args.selections) != (args.advice == "selected"):
            parser.error("Use --advice selected with --selections")
        if args.queries and args.advice not in READERS:
            parser.error("Two searches are supported for ra, guard and sqlite")
        if "guard" in args.advice:
            check_sources(only={"guard.py"})
            sys.path.insert(0, str(CACHE))
        print(json.dumps(advice(cases, args.advice, args.queries, args.selections), indent=2))
        return
    if args.records:
        print(json.dumps([{k: c[k] for k in ("id", "question", "passages")} for c in cases], indent=2))
        return
    if args.prompts:
        print(json.dumps(list(orders(cases)), indent=2))
        return
    if args.questions:
        print(json.dumps({c["id"][:-2]: c["question"] for c in cases}, indent=2))
        return
    if args.selections or args.answers:
        files = {"expect.py", "consistency.py", "metrics.py", "data.py"}
        if args.answers:
            files.add("pivots.py")
        check_sources(only=files)
    else:
        check_sources()
    sys.path.insert(0, str(CACHE))
    if args.queries or args.selections:
        runs = (selections(cases, args.selections) if args.selections
                else two_searches(cases, json.loads(args.queries.read_text())))
        key = json.loads((HERE / "key.json").read_text())
        result = {name: {"selected": selected, **pair_scores(support(selected, key))}
                  for name, selected in runs.items()}
    elif args.answers:
        key = json.loads((HERE / "key.json").read_text())
        answers = json.loads(args.answers.read_text())
        for row in answers:
            for field in ("explanation", "next_action"):
                if not isinstance(row.get(field), str) or not row[field].strip():
                    raise ValueError(f"Missing {field} for reader review")
        result = score(answers, key)
    else:
        runs, statuses = retrieve(cases)
        extra = diagnostics(cases)
        key = json.loads((HERE / "key.json").read_text())
        rows = [{"id": c["id"], "order": c["order"],
                 "response": key[c["id"]]["reference_answer"] if c["order"] == "ab"
                 else flip(key[c["id"]]["reference_answer"]),
                 "evidence": key[c["id"]]["evidence"]} for c in orders(cases)]
        bad = json.loads((SURVEY / "deliberately_wrong_explanation.json").read_text())
        planted = [
            {**r, "explanation": bad["seeds_a"]["revision"]} if r["id"] == "seeds_a" else r
            for r in rows
        ]
        result = {
            "ra_revision": RA_REV, "ra_status": statuses, "retrieved": runs,
            "complete_support": {name: pair_scores(support(picks, key)) for name, picks in runs.items()},
            "diagnostics": {
                test: {name: {"selected": selected, **pair_scores(support(selected, key))}
                       for name, selected in arms.items()} for test, arms in extra.items()
            },
            "answer_controls": {
                "supplied_key": score(rows, key),
                "false_explanation": score(planted, key),
                "always_A": score([{**r, "response": "A"} for r in rows], key),
                "reversed": score([{**r, "response": flip(r["response"])} for r in rows], key),
                "missing_one": score([{**r, "evidence": r["evidence"][:1]} for r in rows], key),
            },
            "additional_controls": controls(cases),
        }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
