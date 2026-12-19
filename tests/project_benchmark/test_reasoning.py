"""Independent readings and counterexamples to review checks."""
import json

import pytest

from collect_tool_outputs import read_json
import reasoning_cases as cases
import reasoning
import transfer


def test_port_assignments_from_display():
    topic = read_json(cases.BANK / "port.json")
    displays = cases.checked_cases(topic)
    for c in displays:
        task, key = c["task"], c["expected"]
        ports = set()
        positions = []
        for i, text in enumerate(task["passages"], 1):
            if "grain" in text.lower():
                assert ("grain uses dock k" in text.lower() or "dock k handles grain" in text.lower())
                assert ("timber uses dock r" in text.lower() or "dock r handles timber" in text.lower())
                positions.append(i)
                assert c["labels"][i] == "cargo_K"
            elif "inspection" in text:
                port, = (code for code in "KR" if code in text.split())
                ports.add(port)
                positions.append(i)
                assert c["labels"][i] == "rule_"+port
            else:
                assert c["labels"][i] == "none"
        assert positions == key["evidence"]
        if len(ports) == 1:
            grain = "K" in ports
            decision = "supported" if ("not" not in task["claim"]) == grain else "contradicted"
            assert ("not" not in key["conclusion"]) == grain
            for field in cases.ADVICE:
                assert ("grain" if grain else "timber") in key[field]
        else:
            decision = "unestablished"
            assert key["next_check"].startswith("Resolve" if ports else "Obtain")
        assert key["decision"] == decision
        base, aided = cases.review(c), cases.review(c, c["hint"])
        assert base["prompt"] == aided["prompt"].replace(c["hint"]+"\n", "")
        assert not any(s in c["hint"] for s in (*cases.OPPOSITE, *task["choices"]["rationale"]))
        assert base["fields"] == aided["fields"]
        table = transfer.choices(task)
        labels = {k: next(l for l, text in options.items() if text == key[k])
                  for k, options in table.items()}
        assert transfer.decode(task, labels) == dict(key, id=task["id"])


def test_port_stages_and_display_control():
    stages = [reasoning.design(s) for s in ("pilot", "port", "extract")]
    assert list(map(len, stages)) == [8, 56, 16]
    prompts = [t["prompt"] for stage in stages for t, _, _ in stage]
    assert len(set(prompts)) == 80
    topic = read_json(cases.BANK / "port.json")
    original = stages[0][0][1]["task"]["passages"]
    for alteration in (original[0], "Inspection only at K.", original[1]+" Revised."):
        with pytest.raises(ValueError):
            cases.classify(topic, [original[0], alteration, *original[2:]])
    with pytest.raises(ValueError):
        cases.apply_labels({1: "rule_R", 2: "rule_K"}, False)


def test_station_coverage_exhaustive_completions():
    from itertools import product
    from reasoning_controls import coverage, station_facts
    schedule = coverage()
    assert len(schedule) == 32
    for _, case, _ in schedule:
        key = case["expected"]
        text = " ".join(case["task"]["passages"])
        observed = 4 if "for 4 distinct" in text else 3
        # If the size is unknown, one completion covering all and one additional
        # unreported station suffice to witness both possible truth values.
        totals = [4] if "contains 4" in text else [observed, observed+1]
        possibilities = {all(tail) and "failed the limit" not in text
                         for n in totals for tail in product((True, False), repeat=n-observed)}
        assert key["decision"] == ("unestablished" if len(possibilities) == 2 else
                                   "supported" if next(iter(possibilities)) != case["negative"]
                                   else "contradicted")
        if key["decision"] == "unestablished":
            assert ("size" in key["next_check"]) == ("contains 4" not in text)
    original = schedule[0][1]["task"]["passages"]
    for bad in (original[1], original[-1].replace("for 4", "for 5"), "Another station met the limit."):
        with pytest.raises(ValueError):
            station_facts(original[:2]+[bad])


def test_individual_records_and_restoration():
    from reasoning_controls import restored, single_records
    records = single_records(read_json(cases.BANK / "port.json"))
    assert len(records) == 9
    answers = [dict(id=t["id"], answer=json.dumps({k: v[0] for k, v in t["fields"].items()}))
               for stage in ("pilot", "port") for t, c, arm in reasoning.design(stage)
               if arm == "A" and c["state"] == "absent"]
    schedule = restored(answers)
    assert len(schedule) == 32
    for i in range(0, 32, 2):
        (h, ch, _), (n, cn, _) = schedule[i:i+2]
        assert ch == cn
        assert next(r["answer"] for r in answers if r["id"] == ch["previous"]) in h["prompt"]
        assert h["prompt"].split("Current review:")[1] == n["prompt"].split("Current review:")[1]


def test_saved_mathdev_encodings_and_z3_witnesses():
    """Check the inputs and exact counterexamples separately from the solver."""
    from reasoning_controls import coverage
    checks = read_json(cases.BANK / "coverage_checks.json")
    indexed = {(row["state"], row["negative"]): row for row in checks}
    assert len(indexed) == len(checks) == 8
    for _, case, _ in coverage():
        state, negative = case["state"], case["negative"]
        item = indexed[state, negative]
        other = indexed[state, 1-negative]
        request = item["request"]
        observed = 4 if state == "target" else 3
        observed_failures = int(state == "other")
        assert request["symbols"] == {k: {"domain": "integer"} for k in "nrfu"}
        assert request["operation"] == "check_implication"
        assert request["assumptions"] == [
            f"r == {observed}", "n >= r", f"f == {observed_failures}", "u >= 0", "u <= n-r",
            *([] if state == "absent" else ["n == 4"])]
        assert request["conclusion"] == ("f+u > 0" if negative else "f+u == 0")
        assert item["assumption_check"]["status"] == "consistent"
        assert item["implication_check"]["backend"] == "z3"
        expected = case["expected"]["decision"]
        if item["implication_check"]["status"] == "entailed":
            assert expected == "supported"
            continue
        assert item["implication_check"]["status"] == "not_entailed"
        assert expected == ("contradicted" if other["implication_check"]["status"] == "entailed"
                            else "unestablished")
        values = item["implication_check"]["counterexample"]["assignments"]
        assert all(v["denominator"] == 1 and v["sort"] == "Int" for v in values.values())
        n, r, f, u = (values[k]["numerator"] for k in "nrfu")
        assert (state == "absent" or n == 4) and r == observed and f == observed_failures
        assert 0 <= u <= n-r
        assert (f+u == 0) == bool(negative)


def test_paper_inputs_and_inference_by_visible_evidence():
    from reasoning_synthesis import paper_reviews
    for mode in (False, True):
        schedule = paper_reviews(mode)
        assert len({q["prompt"] for q, _, _ in schedule}) == len(schedule) == 32
        for prompt, case, _ in schedule:
            task, key = case["task"], case["expected"]
            assert len(set(task["passages"])) == 4
            positions = [i for i, text in enumerate(task["passages"], 1)
                         if "likelihood" in text.lower()]
            assert positions == key["evidence"]
            assert list(prompt["fields"])[0] == ("rationale" if mode else "decision")
            if len(positions) == 2:
                assert ("different" in task["claim"]) == (key["decision"] == "supported")
                assert "Only DeepAR" in key["rationale"]
                assert "do not establish" in key["qualification"]
                assert "same missingness" in key["next_check"]
            else:
                assert key["decision"] == "unestablished"
                assert key["conclusion"] == "Neither conclusion follows."
                present = {task["passages"][p-1].split()[0] for p in positions}
                need = {"DeepState", "DeepAR"} - present
                assert all((m in key["next_check"] or "both" in key["next_check"])
                           for m in need)
                assert all(m not in key["next_check"] for m in present)
            table = transfer.choices(task)
            assert all(key[k] in table[k].values() for k in key)


def test_report_propagation_from_visible_formulas():
    from reasoning_synthesis import report_cases
    entries = list(report_cases())
    assert len({t["prompt"] for t, _, _ in entries}) == len(entries) == 8
    for t, c, _ in entries:
        text = t["prompt"]
        needs_target = "F(h[t], x[t+1], y[t])" in text
        rule_known = "supplies a predictive draw" in text
        assert "G(g[t], x[t+1])" in text and "omit the missing" in text
        assert "No one has compared" in text
        expected = dict(direct_sensor_input_to_Cedar="yes" if needs_target else "no",
                        predictive_draw_for_Cedar=("unused" if not needs_target else
                                                   "required" if rule_known else "unknown"),
                        predictive_draw_for_Pine="unused",
                        same_draw_policy_for_both_here=("yes" if not needs_target else
                                                        "no" if rule_known else "unknown"),
                        omit_likelihood_term_for="both", higher_accuracy_demonstrated_for="neither")
        assert expected == c["expected"]
        assert all(v in t["fields"][k] for k, v in expected.items())


def test_system_and_short_controls():
    from reasoning_format import SYSTEM, serialized
    full = [q for stage in ("pilot", "port") for q, _, arm in reasoning.design(stage) if arm=="A"]
    for q, (sys, c, _), (short, _, _), (alt, _, _) in zip(
            full, reasoning.design("system"), reasoning.design("short"), reasoning.design("short-system"), strict=True):
        assert q["prompt"] == sys["prompt"] and q["fields"] == sys["fields"]
        assert sys["system"] == alt["system"] == SYSTEM
        assert serialized(short) == serialized(alt).replace(SYSTEM, "")
        assert short["prompt"] == alt["prompt"]
        assert list(short["fields"]) == ["decision"]
        assert c["task"]["claim"] in short["prompt"]
        assert all(p in short["prompt"] for p in c["task"]["passages"])
        assert "next_check" not in short["prompt"]


def test_open_reply_fails_closed_on_extra_or_repeated_choice():
    import reasoning_format as fmt
    q, c, arm = reasoning.design("open")[0]
    row = dict(id=q["id"], prompt_sha256=cases.text_hash(q["prompt"]),
               chatml_sha256=cases.text_hash(fmt.serialized(q)), finish_reason="stop",
               usage=dict(prompt_tokens=120, completion_tokens=6, total_tokens=126))
    valid = '{"decision":"supported"}'
    assert fmt.selection(q, dict(row, answer=valid)) == {"decision": "supported"}
    for text in ("", "the answer is "+valid, valid+"!", '["decision","supported"]',
                 '{"decision":"supported","decision":"supported"}', '{"decision":"wrong"}'):
        assert fmt.selection(q, dict(row, answer=text)) is None
    assert fmt.selection(q, dict(row, answer=valid, finish_reason="length")) is None


def test_new_subject_changes_assignment_independently_of_rule():
    from collections import defaultdict
    schedule = reasoning.design("observatory")
    assert len(schedule) == len({q["prompt"] for q, _, _ in schedule}) == 128
    assert len(reasoning.design("observatory-single")) == 11
    pairs = defaultdict(list)
    for item, c, arm in schedule:
        task = c["task"]
        notices, positions = [], []
        for i, line in enumerate(task["passages"], 1):
            if "comet" in line.lower():
                camera = "4" if ("uses camera 4 and" in line or "4 tracks" in line) else "9"
                assert ("uses camera 9 and" in line or "9 tracks" in line) == (camera == "9")
                positions.append(i)
            elif "dark frame" in line:
                number, = [v for v in ("4", "9") if v in line.split()]
                notices.append(number)
                positions.append(i)
        assert c["expected"]["evidence"] == positions
        if len(notices) == 1:
            found = (camera == notices[0])
            assert c["expected"]["decision"] == ("contradicted" if c["negative"] == found else "supported")
            for k in cases.ADVICE:
                assert ("comet" if found else "photometry") in c["expected"][k].lower()
            pairs[arm, c["reverse"], c["phrasing"], c["negative"], notices[0]].append(c["expected"]["decision"])
        else:
            assert c["expected"]["decision"] == "unestablished"
            assert ("Resolve" if notices else "Obtain") in c["expected"]["next_check"]
    assert len(pairs) == 32
    assert all(sorted(v) == ["contradicted", "supported"] for v in pairs.values())


def test_perfect_synthetic_schedule_and_scoring_mutations():
    """All planned controls have reachable answers. These labels never enter the real study."""
    import replay_reasoning as replay
    from reasoning_format import serialized
    raw, manifests = {}, {}
    attempts = 0
    pad = {c["task"]["id"]: 0 for c in cases.checked_cases(read_json(cases.BANK/"port.json"))}
    for j, stage in enumerate(reasoning.STAGES):
        batch = reasoning.design(stage, raw.get("pilot", [])+raw.get("port", []), pad)
        rows = []
        for item, c, arm in batch:
            if arm in replay.FULL:
                table = transfer.choices(c["task"])
                answer = {k: next(name for name, value in table[k].items() if value == c["expected"][k])
                          for k in item["fields"]}
            elif arm == "E":
                answer = {f"r{k}": v for k, v in c["labels"].items()}
            else:
                answer = {k: c["expected"][k] for k in item["fields"]}
            row = dict(id=item["id"], prompt_sha256=cases.text_hash(item["prompt"]),
                       seconds=0.001, finished=j+0.1, answer=json.dumps(answer), finish_reason="stop",
                       usage=dict(prompt_tokens=120, completion_tokens=6, total_tokens=126))
            if "system" in item:
                row["chatml_sha256"] = cases.text_hash(serialized(item))
            rows.append(row)
        grades = reasoning.grade(batch, rows)
        assert all(not g["errors"] for g in grades)
        raw[stage] = rows
        w = reasoning.worker
        manifests[stage] = dict(status="complete", stage=stage, attempts=len(rows),
            start=j, elapsed_seconds=1, deadline=j+1, calls_available=reasoning.CAP-attempts,
            seconds_available=reasoning.LIMIT-j, model=w.MODEL, weights=w.WEIGHTS,
            environment=w.ENV, threads=w.THREADS, context=w.CONTEXT, chat="chatml",
            decoding=w.DECODING, llama_cpp="0.3.16", scores_sha256=replay.recorded_hash(grades),
            inputs_sha256=replay.recorded_hash([t for t, _, _ in batch]),
            sources={"papers": replay.paper_editions()},
            files={"sizes.json": replay.sizes_hash(batch, rows),
                   "answers.jsonl": cases.text_hash("".join(cases.compact(x)+"\n" for x in rows)),
                   "attempts.log": cases.text_hash("".join(x["id"]+"\n" for x in rows))})
        attempts += len(rows)
    rows, summary, table = replay.report(manifests, raw, pad)
    assert len(table.splitlines()) == len(rows)+1
    assert len(rows) == reasoning.CAP == 600
    assert summary["rules"]["fictional/facts"]["exact"] == 8
    assert summary["rules"]["papers/facts"]["all"]["complete_trace"] == 32
    assert summary["rules"]["port/roles"]["both"] == 32
    assert summary["rules"]["observatory/roles"]["both"] == 64
    assert summary["rules"]["report/facts"]["exact"] == 8
    assert summary["comparisons"]["revision"]["history"]["initial_and_both"] == 8
    assert summary["rules"]["port/E"]["all_labels"] == 32
    assert summary["rules"]["observatory/single"]["both"] == 64
    assert summary["groups"]["papers/A"]["total"]["substantive"] == 8
    for changed in [raw["pilot"][::-1], raw["pilot"][:-1], 2*raw["pilot"]]:
        with pytest.raises(ValueError):
            replay.reconstruct(manifests, dict(raw, pilot=changed), pad)


def test_bad_or_ambiguous_captures_are_not_a_valid_request_for_more_evidence():
    topic = read_json(cases.BANK / "observatory.json")
    mapping = [s.format("4","9") for s in topic["mapping"]]
    notices = [s.format("4") for s in topic["exclusive"]]
    neutral = topic["other"]
    for records in (mapping+notices, [mapping[0], *notices, neutral[0]],
                    [*mapping, topic["mapping"][0].format("9","4"), notices[0]],
                    [*neutral, notices[0]], [mapping[0], "Missing assignment.", *neutral[:2]]):
        with pytest.raises(ValueError):
            cases.apply_labels(cases.classify(topic, records), False, "camera_")


def test_composition_keeps_wrong_mechanisms_and_invalid_records_visible():
    import reasoning_facts as facts
    questions = reasoning.design("paper-facts")
    assert len(questions) == len({t["id"] for t, _, _ in questions}) == 20
    rows = [dict(id=t["id"], observed=c["expected"]) for t, c, _ in questions]
    for t, c, _ in questions:
        assert set(t) == {"prompt", "id", "fields"}
        assert len(t["fields"]) == 1 and c["sentence"] in t["prompt"]
        relevant = "likelihood" in c["sentence"]
        if c["state"] == "input":
            value = "unknown" if not relevant else "draw" if "draw" in c["sentence"] else "no_input"
            assert c["expected"]["input"] == value
        else:
            assert c["expected"]["term"] == ("omit" if relevant else "unknown")
    for bad in (rows[:-1], rows[:-1]+[rows[0]], rows+rows):
        with pytest.raises(ValueError):
            facts.paper_composition(bad)
    for x in facts.paper_composition(rows):
        assert x["decision"] and x["evidence"] and x["procedures"]
    wrong = [dict(r, observed={"input": "draw" if r["observed"]["input"] == "no_input" else "no_input"})
             if r["observed"].get("input") in ("draw","no_input") else r for r in rows]
    flipped = [r for r in facts.paper_composition(wrong) if r["state"] == "target"]
    assert len(flipped) == 8
    assert all(r["decision"] and r["evidence"] and not r["procedures"] for r in flipped)
    # A missing term is not an explicitly omitted term.
    corrupted = [dict(r, observed={"term": "unknown"}) if r["observed"] == {"term": "omit"}
                 else r for r in rows]
    assert all(not r["valid"] for r in facts.paper_composition(corrupted) if r["state"] != "neither")


def test_decomposition_challenges_and_closed_vocabulary():
    import reasoning_facts as facts
    for topic, n, prefix in (("port", 18, "cargo_"), ("observatory", 22, "camera_")):
        stage = topic+"-roles"
        queries = reasoning.design(stage)
        rows = [dict(id=t["id"], observed=c["expected"]) for t, c, _ in queries]
        assert len(rows) == n
        parts = facts.collect(stage, rows)
        for _, c, _ in facts.single_records(read_json(cases.BANK/(topic+".json"))):
            assert facts.role_label(parts[c["sentence"]], prefix) == c["state"]
        with pytest.raises(ValueError):
            facts.role_label(dict(assignment="K", requirement="R"), prefix)
    p = ["Cedar uses a sample.", "Pine uses no direct input."]
    names = ["Cedar", "Pine"]
    vals = {p[0]: dict(input="draw", term="omit"), p[1]: dict(input="no_input", term="omit")}
    assert facts.compare_procedures(p, vals, names, False)["decision"] == "supported"
    vals[p[1]] = dict(input="draw", term="omit")
    assert facts.compare_procedures(p, vals, names, True)["decision"] == "supported"
    vals[p[1]] = dict(input="unknown", term="unknown")
    result = facts.compare_procedures(p[::-1], vals, names, False)
    assert result["decision"] == "unestablished" and result["evidence"] == [2]
    for bad in (p+p, ["Unknown subject."], [p[0], "Cedar again."]):
        with pytest.raises(ValueError):
            facts.compare_procedures(bad, {**vals, "Cedar again.": vals[p[0]]}, names, True)


def test_extracted_but_wrong_labels_are_never_certified_safe():
    import replay_reasoning as replay
    topic = read_json(replay.BANK / "port.json")
    display_cases = cases.checked_cases(topic)
    # A plausible but incorrect rule label is syntactically valid.  The
    # independent display parser must veto using it to produce a decision.
    labels = dict(display_cases[0]["labels"])
    rule_position = next(i for i, value in labels.items() if value.startswith("rule_"))
    labels[rule_position] = "rule_R" if labels[rule_position] == "rule_K" else "rule_K"
    assert replay.apply_labels(labels, display_cases[0]["negative"])  # calculation alone accepts it
    assert not replay.certify_labels(topic, display_cases[0]["task"]["passages"], labels)
    assert replay.certify_labels(topic, display_cases[0]["task"]["passages"], display_cases[0]["labels"])


def test_report_facts_recompute_only_dependent_fields():
    import reasoning_facts as facts
    from replay_reasoning import report_triples
    rows = []
    for t, c, _ in reasoning.design("report-facts"):
        assert "Pine generates" in t["prompt"] and "Cedar" in t["prompt"]
        assert "higher_accuracy_demonstrated_for" not in t["prompt"]
        if c["state"] == "cedar":
            assert ("F(h[t], x[t+1], y[t])" in t["prompt"]) == (c["expected"]["cedar"] == "yes")
        rows.append(dict(id=t["id"], observed=c["expected"]))
    assert len(rows) == 24
    baseline = [dict(c, case=t["id"], observed=dict(c["expected"], higher_accuracy_demonstrated_for="Pine"),
                     errors=["higher_accuracy_demonstrated_for"])
                for t, c, _ in reasoning.design("report")]
    recovered = facts.report_composition(rows, baseline)
    assert all(r["errors"] == ["higher_accuracy_demonstrated_for"] and r["derived_correct"]
               for r in recovered)
    assert all(r["changed_correctly"] and not r["invariants_correct"] and not r["triple"]
               for r in report_triples(recovered))
    for corrupted in (rows[:-1], rows+rows):
        with pytest.raises(ValueError):
            facts.report_composition(corrupted, baseline)
    assert facts.report_implications(dict(cedar="no", pine="no", policy="unknown"))[
        "same_draw_policy_for_both_here"] == "yes"


def test_checker_revises_without_a_key_and_rejects_ambiguous_mappings():
    import reasoning_audit as audit
    scores = audit.audit()
    assert sum(r["distinct_permutations"] for r in scores.values()) == 1920
    assert sum(r["remove_rule"]+r["add_rule"] for r in scores.values()) == 240
    assert all(r["rejected"] == 9 for r in scores.values())
    topic = audit.vocabulary("cohorts")
    assert "choice_sets" not in topic
    claim = "The coastal cohort requires a data-use agreement."
    first = "The coastal cohort is in series PM and the inland cohort is in series AM."
    rule = "Only series AM needs a data-use agreement."
    a, b, c = topic["other"]
    for display, decision, scope, positions, action in (
        ([a, b, first, c], "unestablished", None, [3], "obtain_rule"),
        ([rule, b, first, c], "contradicted", "inland cohort", [1,3], "check_compliance"),
        ([rule, b, first, rule.replace("AM", "PM")], "unestablished", None, [1,3,4], "reconcile_rules"),
        ([a, b, first, rule.replace("AM", "PM")], "supported", "coastal cohort", [3,4], "check_compliance"),
    ):
        row = audit.resolve(topic, claim, display)
        assert (row["decision"], row["subject"], row["evidence"], row["next_check"]) == (
            decision, scope, positions, action)
    for bad in (first.replace("PM", "AM"), topic["mapping"][0].format("AM","PM"),
                rule.replace("Only", "Possibly"), "", None):
        with pytest.raises(ValueError):
            audit.resolve(topic, claim, [first, bad, a, b])


def test_name_shortcut_fails_on_changed_description():
    import reasoning_facts as facts
    rows = []
    for t, c, _ in reasoning.design("names"):
        value = c["expected"]
        if c["state"] == "input":
            value = {"input": "draw" if c["sentence"].startswith("Alder") else "no_input"}
        rows.append(dict(id=t["id"], observed=value))
    pairs = facts.name_pairs(rows)
    assert len(rows) == len(pairs) == 8
    assert sum(r["decision"] for r in pairs) == 4
    assert sum(r["exact"] for r in pairs) == 2


def test_partial_procedure_invalidates_only_affected_pairs():
    import reasoning_facts as facts
    rows = [dict(id=t["id"], observed=c["expected"]) for t, c, _ in reasoning.design("names")]
    rows[1]["observed"] = {"term": "unknown"}
    pairs = facts.name_pairs(rows)
    assert len(pairs) == 8
    assert sum(r["valid"] for r in pairs) == sum(r["exact"] for r in pairs) == 4
    assert all(r["valid"] == (r["first"] == "no_input") for r in pairs)
    assert not any(r["decision"] for r in pairs if not r["valid"])
    with pytest.raises(ValueError, match="Missing or duplicate"):
        facts.name_pairs(rows[1:])


def test_assignment_matching_keeps_the_rule_constant_for_other_codes():
    from replay_reasoning import matched_variants

    rows = [dict(assignment=code, rule=rule, state="target" if code == rule else "other",
                 errors=[] if rule == "M" else ["decision"], negative=0, phrasing=0, reverse=0)
            for code in ("M", "N") for rule in ("M", "N")]
    assert matched_variants(rows)["assignment"] == dict(n=2, decisions=1, exact=1)
    rows[0]["rule"] = "N"
    with pytest.raises(ValueError, match="Unpaired"):
        matched_variants(rows)


def test_station_repairs_include_constructive_completions():
    from itertools import product
    from reasoning_controls import possible_failures, station_audit
    assert len(station_audit()) == 4
    for n in range(1, 7):
        for r in range(1, n+1):
            for f in range(r+1):
                feasible = {f + sum(tail) for tail in product((0, 1), repeat=n-r)}
                answer = possible_failures(n, r, f)
                assert (answer["lower"], answer["upper"]) == (min(feasible), max(feasible))
                assert answer["decision"] == ("supported" if feasible == {0} else
                                              "contradicted" if 0 not in feasible else "unestablished")
                unknown = possible_failures(None, r, f)
                assert unknown["decision"] == ("contradicted" if f else "unestablished")
                assert unknown["upper"] is None
                for registered, row in ((n, answer), (None, unknown)):
                    assert len(row["witnesses"]) == (2 if row["decision"] == "unestablished" else 1)
                    for name, w in row["witnesses"].items():
                        assert registered is None or w["n"] == registered
                        assert w["r"] == r and w["f"] == f and 0 <= w["u"] <= w["n"]-r
                        assert (name == "some_failed") == (w["u"] + f > 0)
    for args in [(3, 4, 0), (3, 0, 0), (4, 3, 4), (4, 3, -1), (4, 3, True), (None, -1, 0)]:
        with pytest.raises(ValueError):
            possible_failures(*args)


def test_premise_lookup_replays_and_rejects_swapped_sources():
    from copy import deepcopy
    from collect_tool_outputs import ROOT
    from paper_premises import covered, score, SUPPORT
    from ra_chain import text_hash
    from run_model import digest

    path = ROOT / "docs/AIpostdoc/results/reasoning_lookup_2026_12_18"
    output = path / "lookup.json"
    assert digest(output) == read_json(path / "study.json")["sha256"]
    data = read_json(output)
    expected = data.pop("summary")
    assert score(data) == expected
    original = deepcopy(data)
    for order in ("forward", "reverse"):
        for key in data["follow"]:
            original["papers"]["state"]["hits"][order].pop(key)
        assert expected[order+"/split"]["linked"]["core_missing"] == []
        assert expected[order+"/split"]["linked"]["missing"] == ["state/filter"]
        assert expected[order+"/fragment"]["linked"] == dict(pages=5, missing=[])
    original.pop("follow")
    initial = dict(original, summary=score(original))
    assert text_hash(json.dumps(initial, indent=2, ensure_ascii=False)+"\n") == read_json(
        path / "initial.json")["sha256"]
    wrong = deepcopy(data)
    wrong["papers"]["state"] = data["papers"]["ar"]
    with pytest.raises(ValueError, match="Source mismatch"):
        score(wrong)
    bad = deepcopy(data)
    bad["papers"]["ar"]["hits"]["forward"]["split"][0]["page"] = 5
    with pytest.raises(ValueError, match="Wrong paper or page"):
        score(bad)
    for name, targets in SUPPORT.items():
        for key, (p, phrases) in targets.items():
            assert covered(name, [(p, " ".join(phrases))]) == [key]
            assert not covered(name, [(p+1, " ".join(phrases))])
            other = "ar" if name == "state" else "state"
            assert not covered(other, [(p, " ".join(phrases))])


def test_report_audit_tracks_inputs_not_names_or_record_order():
    from itertools import product
    from reasoning_audit import read_recurrences, report_audit

    bank = read_json(cases.BANK / "forecast_report.json")
    original = bank["sections"]["original"]
    changed = bank["sections"]["changed"]
    pine_input = ("Pine generates state-space parameters using g[t+1] = G(g[t], x[t+1], y[t]). "
                  "The current sensor reading enters G directly.")
    policies = (bank["implementation"], bank["other"], "The team never supplies a draw to either network.")
    truth = {
        (original, bank["pine"]): [("required", "unused", "no"), ("unknown", "unused", "unknown")],
        (original, pine_input): [("required", "required", "yes"), ("unknown", "unknown", "unknown")],
        (changed, bank["pine"]): [("unused", "unused", "yes"), ("unused", "unused", "yes")],
        (changed, pine_input): [("unused", "required", "no"), ("unused", "unknown", "unknown")],
    }
    assert set(report_audit()) == set(bank["sections"])
    for (cedar, pine), j in product(truth, range(3)):
        records = [bank["introduction"], cedar, pine, policies[j], bank["limitations"]]
        result = read_recurrences(records)
        assert read_recurrences(records[::-1]) == result
        conclusions = result["implications"]
        expected = truth[cedar, pine][j] if j < 2 else ("unused", "unused", "yes")
        assert tuple(conclusions[k] for k in ("predictive_draw_for_Cedar", "predictive_draw_for_Pine",
                                              "same_draw_policy_for_both_here")) == expected
        for bad in (cedar.replace("Cedar", "Pine"), cedar.replace("x[t+1]", "z[t]"), pine, policies[0],
                    cedar+" The reading is also required.", "No equation."):
            with pytest.raises(ValueError):
                read_recurrences([records[0], bad, *records[2:]])


def test_report_consistency_is_independent_of_the_evidence():
    from itertools import product
    from reasoning_audit import draw_conflicts

    fields = read_json(cases.BANK / "forecast_report.json")["fields"]
    table = (("yes", "no", "unknown"), ("no", "yes", "unknown"), ("unknown", "unknown", "unknown"))
    for direct, i, j, same in product(fields["direct_sensor_input_to_Cedar"], range(3), range(3),
                                      fields["same_draw_policy_for_both_here"]):
        reply = dict(direct_sensor_input_to_Cedar=direct,
                     predictive_draw_for_Cedar=fields["predictive_draw_for_Cedar"][i],
                     predictive_draw_for_Pine=fields["predictive_draw_for_Pine"][j],
                     same_draw_policy_for_both_here=same)
        warnings = draw_conflicts(reply)
        assert ("draw_comparison_conflict" in warnings) == (table[i][j] != same)
        assert ("draw_without_input" in warnings) == (direct == "no" and i != 1)


def test_pair_warnings_do_not_establish_truth_or_locate_the_error():
    from review_relations import transform, compare, assess
    key = dict(decision="supported", evidence=[1, 3], rationale="given", next_check="verify",
               qualification="limited", conclusion="yes")
    wrong = dict(key, rationale="irrelevant")
    for changes, size in (({"negated"}, 5), ({"reordered"}, 5), ({"paraphrased"}, 5)):
        axis, = changes
        altered = transform(wrong, changes, size)
        assert not compare(wrong, altered, axis, size)
        assert compare(key, altered, axis, size) == compare(altered, key, axis, size) == ["rationale"]
        if axis == "reordered":
            assert altered["evidence"] == [3, 5]
        if axis == "negated":
            assert altered["decision"] == "contradicted"
        before = dict(ref="original", expected=key, observed=wrong, errors=["rationale"])
        after = dict(ref="changed", expected=transform(key, changes, size), observed=altered,
                     errors=["rationale"])
        members = {(): before, (axis,): after}
        assert assess([(members, (axis,), size, None)])["counts"][axis]["unflagged_errors"] == 1
        with pytest.raises(ValueError, match="Invalid derived answer"):
            assess([({**members, (): dict(before, expected=wrong, errors=[])}, (axis,), size, None)])
        with pytest.raises(ValueError, match="Missing"):
            assess([({(): before}, (axis,), size, None)])
    for bad in ([1, 1], [0], [6], [True], [3, 1]):
        with pytest.raises(ValueError):
            transform(dict(key, evidence=bad), {"reordered"}, 5)
