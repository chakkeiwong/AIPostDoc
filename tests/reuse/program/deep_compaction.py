"""Test the pinned DeepScientist compactor with the same objection in two fields."""
import argparse
from importlib import import_module
import json
from pathlib import Path
import sys
import time
from types import ModuleType

from master import stage
from restart import OBJECTION


def probe(work, output):
    source = stage("deep", work, time.time() + 45)
    package = ModuleType("deepscientist")
    package.__path__ = [str(work / "sources/deep")]
    sys.modules[package.__name__] = package
    module = import_module("deepscientist.evidence_packets")
    cases = {"structured": {"blockers": [OBJECTION]}, "prose": {"notes": [OBJECTION]}}
    records = {}
    output.parent.mkdir(parents=True, exist_ok=True)
    for name, field in cases.items():
        payload = {"status": "Review pending", **field}
        compact, _ = module.compact_evidence_payload(payload, quest_root=output.parent,
            run_id="objection", tool_name="development.objection", item_id=name, force=True)
        packet = compact["evidence_packet"]
        saved = json.loads(Path(packet["sidecar_path"]).read_text())
        records[name] = {"input": payload, "summary": packet["summary"],
                         "key_blockers": packet["key_blockers"],
                         "exact_objection_in_summary": OBJECTION in packet["summary"],
                         "full_sidecar_equal": saved["payload"] == payload,
                         "payload_sha256": packet["payload_sha256"]}
    if not all(r["full_sidecar_equal"] for r in records.values()):
        raise ValueError("Compaction changed a saved source record")
    with output.open("x") as stream:
        json.dump({"source": source, "records": records}, stream, indent=2)
        stream.write("\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    probe(args.work, args.output)
