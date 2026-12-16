"""Check that a stopped comparison cannot be counted as complete."""

import json
from pathlib import Path
import tempfile
import unittest

from run_model import digest
from structure_tool_outputs import field_index
from verify_tool_evidence import checked_answers


class EvidenceReviewTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.file = Path(directory.name) / "answers.jsonl"
        self.ids = ["a", "b"]
        self.manifest = {"task_ids": self.ids, "task_count": 2, "completed_tasks": 1, "status": "partial"}
        self.record = {
            "id": "a", "finish_reason": "stop",
            "answer": json.dumps(dict(decision="x", evidence_refs=[], uncertainties=[], next_check="y")),
        }
        self.write(self.record)

    def write(self, *rows):
        self.file.write_text("".join(json.dumps(r) + "\n" for r in rows))

    def test_partial_only_with_explicit_permission_and_an_intact_prefix(self):
        with self.assertRaises(ValueError):
            checked_answers(self.file, self.manifest, self.ids)
        self.assertEqual(
            checked_answers(self.file, self.manifest, self.ids, True, interrupted=True),
            [self.record],
        )
        self.write(dict(self.record, id="b"))
        with self.assertRaises(ValueError):
            checked_answers(self.file, self.manifest, self.ids, True, interrupted=True)

    def test_wrong_count_and_duplicate_task_rejected(self):
        self.manifest["completed_tasks"] = 2
        with self.assertRaises(ValueError):
            checked_answers(self.file, self.manifest, self.ids, True, interrupted=True)
        self.write(self.record, self.record)
        with self.assertRaises(ValueError):
            checked_answers(self.file, self.manifest, self.ids, True, interrupted=True)

    def test_running_manifest_requires_recorded_outer_interruption(self):
        running = dict(self.manifest, status="running")
        with self.assertRaises(ValueError):
            checked_answers(self.file, running, self.ids, True)
        self.assertEqual(
            checked_answers(self.file, running, self.ids, True, interrupted=True),
            [self.record],
        )

    def test_truncated_and_invalid_answers_rejected(self):
        for change in (dict(finish_reason="length"), dict(answer="{}")):
            self.write(dict(self.record, **change))
            with self.assertRaises(ValueError):
                checked_answers(self.file, self.manifest, self.ids, True, interrupted=True)

    def test_complete_run_needs_every_answer_and_matching_digest(self):
        self.manifest.update(status="complete", output_sha256=digest(self.file))
        with self.assertRaises(ValueError):
            checked_answers(self.file, self.manifest, self.ids, True)
        self.write(self.record, dict(self.record, id="b"))
        self.manifest["completed_tasks"] = 2
        with self.assertRaises(ValueError):
            checked_answers(self.file, self.manifest, self.ids)
        self.manifest["output_sha256"] = digest(self.file)
        self.assertEqual(len(checked_answers(self.file, self.manifest, self.ids)), 2)

    def test_nested_paper_ids_are_indexed_as_tool_evidence(self):
        index = field_index({"tool_result": {
            "base_identifier": {"papers": [{"paper_id": "version_one"}]},
            "explicit_v2": {"paper": {"paper_id": "version_two"}},
        }})
        self.assertIn("/tool_result/base_identifier/papers/0/paper_id",
                      index["tool_evidence"])
        self.assertIn("/tool_result/explicit_v2/paper/paper_id",
                      index["tool_evidence"])
