"""Offline checks for the pinned download and isolation entry points."""
import hashlib
import io
from pathlib import Path
import sys
import tempfile
import time
import unittest
from unittest.mock import patch
from zipfile import ZipFile

import campaign
import master


class SourceUseTests(unittest.TestCase):
    def test_offline_default_and_stage_dependencies(self):
        work = master.ROOT / "runs/example"
        inputs = work / "inputs-01"
        folder = master.ROOT / "tests/project_benchmark"
        script = folder / "ra_source_use.py"
        deadline = "2026-12-17T07:16:00+08:00"
        cases = [
            ([], [folder / "review_source_use.py", inputs, work / "full-01"]),
            (["--stage", "collect", "--until", deadline], [script, "collect", inputs, "--until", deadline]),
            (["--stage", "preflight"], [script, "preflight", inputs, work / "preflight-01"]),
            (["--stage", "pilot"], [script, "pilot", inputs, work / "pilot-01", "--previous", work / "preflight-01"]),
            (["--stage", "full"], [script, "full", inputs, work / "full-01", "--previous", work / "pilot-01"]),
        ]
        for flags, expected in cases:
            with self.subTest(flags=flags), patch.object(sys, "argv", ["campaign", "source-use", str(work), *flags]), \
                    patch.object(campaign.subprocess, "call", return_value=1) as call:
                self.assertEqual(campaign.main(), 1)
                self.assertEqual(call.call_args.args[0], [sys.executable, *expected])
                env = call.call_args.kwargs["env"]
                self.assertEqual(env["CUDA_VISIBLE_DEVICES"], "-1")
                self.assertEqual(env["OMP_NUM_THREADS"], "6")

    def test_deadline_cannot_be_omitted_or_reset(self):
        for flags in (["full", "work"], ["source-use", "work", "--stage", "collect"],
                      ["source-use", "work", "--stage", "full", "--until", "later"]):
            with self.subTest(flags=flags), patch.object(sys, "argv", ["campaign", *flags]), \
                    patch.object(sys, "stderr", io.StringIO()), self.assertRaises(SystemExit) as error:
                campaign.main()
            self.assertEqual(error.exception.code, 2)


class DownloadTests(unittest.TestCase):
    def test_model_download_checks_size_digest_and_keeps_target_inside_work(self):
        body = b"small test model"
        spec = {"url": "https://example.invalid/model", "sha256": hashlib.sha256(body).hexdigest(),
                "size": len(body), "path": "models/test.bin", "revision": "test-revision"}
        with tempfile.TemporaryDirectory() as folder, patch.dict(master.MODEL_ASSETS, {"test": spec}), \
                patch.object(master, "urlopen", return_value=io.BytesIO(body)):
            result = master.stage_model("test", Path(folder), time.time() + 60)
            target = Path(folder) / spec["path"]
            self.assertEqual(target.read_bytes(), body)
            self.assertEqual(result["sha256"], spec["sha256"])
            self.assertEqual(result["access"], "downloaded and verified")

    def test_model_digest_failure_does_not_publish_target(self):
        spec = {"url": "https://example.invalid/model", "sha256": "0" * 64,
                "size": 3, "path": "models/test.bin", "revision": "test-revision"}
        with tempfile.TemporaryDirectory() as folder, patch.dict(master.MODEL_ASSETS, {"test": spec}), \
                patch.object(master, "urlopen", return_value=io.BytesIO(b"bad")):
            with self.assertRaises(RuntimeError):
                master.stage_model("test", Path(folder), time.time() + 60)
            self.assertFalse((Path(folder) / spec["path"]).exists())

    def test_uv_bootstrap_verifies_extracted_binary_before_install(self):
        binary = b"#!/bin/sh\necho 'uv 9.8.7 (x86_64-unknown-linux-gnu)'\n"
        digest = hashlib.sha256(binary).hexdigest()
        release = {"version": "9.8.7", "url": "https://example.invalid/uv.whl",
                   "member": "uv-9.8.7.data/scripts/uv", "sha256": digest}
        archive_buffer = io.BytesIO()
        with ZipFile(archive_buffer, "w") as archive:
            archive.writestr(release["member"], binary)
        release["wheel_size"] = len(archive_buffer.getvalue())
        release["wheel_sha256"] = hashlib.sha256(archive_buffer.getvalue()).hexdigest()
        with tempfile.TemporaryDirectory() as folder, patch.object(master, "UV_RELEASE", release), \
                patch.object(master, "urlopen", return_value=io.BytesIO(archive_buffer.getvalue())):
            result = master.stage_uv(Path(folder), time.time() + 60)
            self.assertEqual(result["sha256"], digest)
            self.assertTrue((Path(folder) / "bootstrap/bin/uv").is_file())


if __name__ == "__main__":
    unittest.main()
