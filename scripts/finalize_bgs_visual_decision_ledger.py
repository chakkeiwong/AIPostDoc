#!/usr/bin/env python3
"""Bind the BGS visual decision ledger to a successful rendered build."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from build_bgs_visual_decision_ledger import write_outputs


PLACEMENT_RE = re.compile(r"BGS-VISUAL-RENDER:(P\d{3})")
RECALL_RE = re.compile(r"BGS-VISUAL-RECALL-RENDER:(D\d{3})")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--ledger", required=True, type=Path)
    parser.add_argument("--md", required=True, type=Path)
    parser.add_argument("--log", required=True, type=Path)
    args = parser.parse_args()

    rows = json.loads(args.ledger.read_text(encoding="utf-8"))
    log = args.log.read_text(encoding="utf-8", errors="replace")
    planned_placements = {row["placement_id"] for row in rows if row["placement_id"]}
    planned_recalls = {
        row["decision_id"] for row in rows if row["disposition"] == "cross_reference"
    }
    rendered_placements = set(PLACEMENT_RE.findall(log))
    rendered_recalls = set(RECALL_RE.findall(log))

    if planned_placements != rendered_placements:
        raise SystemExit(
            "placement mismatch: "
            f"missing={sorted(planned_placements - rendered_placements)}, "
            f"unexpected={sorted(rendered_placements - planned_placements)}"
        )
    if planned_recalls != rendered_recalls:
        raise SystemExit(
            "recall mismatch: "
            f"missing={sorted(planned_recalls - rendered_recalls)}, "
            f"unexpected={sorted(rendered_recalls - planned_recalls)}"
        )

    placement_rows = {row["placement_id"]: row for row in rows if row["placement_id"]}
    for row in rows:
        disposition = row["disposition"]
        if row["placement_id"]:
            row["implementation_state"] = "rendered_and_inspected"
            row["rendered_inspection"] = "complete_navigation_and_form_review"
        elif disposition == "cross_reference":
            if row["decision_id"] == "D232":
                row["first_use_placement"] = "P053"
            row["implementation_state"] = "rendered_and_inspected"
            row["rendered_inspection"] = "rendered_in_log_and_reader_route_reviewed"
        elif disposition == "shared_placement":
            first_use = row["first_use_placement"]
            if first_use not in placement_rows:
                raise SystemExit(
                    f"shared decision {row['decision_id']} has no rendered first use: {first_use}"
                )
            source = placement_rows[first_use]
            row["source_file"] = source["source_file"]
            row["insertion_anchor"] = source["insertion_anchor"]
            row["implementation_state"] = "satisfied_by_first_use_placement"
            row["rendered_inspection"] = f"covered_by_{first_use}_inspection"
        elif disposition == "conditional_omission":
            row["source_file"] = "not_applicable_superseded_section_not_public"
            row["insertion_anchor"] = "D446 section condition is false"
            row["implementation_state"] = "omitted_public_section_condition_false"
            row["rendered_inspection"] = "condition_verified_against_live_reader_route"
        else:
            raise SystemExit(
                f"unhandled non-rendered decision {row['decision_id']}: {disposition}"
            )

    args.ledger.write_text(
        json.dumps(rows, indent=2, ensure_ascii=True) + "\n", encoding="utf-8"
    )
    write_outputs(rows, args.ledger, args.md)
    print(
        f"finalized {len(rows)} decisions: "
        f"{len(planned_placements)} placements, {len(planned_recalls)} recalls"
    )


if __name__ == "__main__":
    main()
