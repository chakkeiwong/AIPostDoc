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


class ClaimPairTests(unittest.TestCase):
    work = master.ROOT / "runs/example"
    cache = master.ROOT / "runs/old"

    def calls(self, *args, result=0):
        with patch.object(sys, "argv", ["campaign", "claim-pairs", *map(str, args)]), \
                patch.object(campaign.subprocess, "call", return_value=result) as call:
            self.assertEqual(campaign.main(), result)
            for invocation in call.call_args_list:
                self.assertEqual(invocation.kwargs["env"]["CUDA_VISIBLE_DEVICES"], "-1")
            return [invocation.args[0] for invocation in call.call_args_list]

    def test_review_uses_the_offline_runner_with_devices_hidden(self):
        with patch.object(sys, "argv", ["campaign", "review", "--reports"]), \
                patch.object(campaign.subprocess, "call", return_value=0) as call:
            self.assertEqual(campaign.main(), 0)
            args, kwargs = call.call_args
            self.assertEqual(args[0][:3], [sys.executable, "-B",
                                           master.ROOT / "tests/project_benchmark/review_protocols.py"])
            self.assertEqual(args[0][3:], ["--reports"])
            self.assertEqual(kwargs["env"]["CUDA_VISIBLE_DEVICES"], "-1")

    def test_portable_check_needs_no_workspace_or_cached_environment(self):
        runner = master.ROOT / "tests/project_benchmark/review_claim_pairs.py"
        example, isolate, screen = self.calls()
        self.assertEqual(example, [sys.executable, runner, "--example"])
        self.assertEqual(isolate, [sys.executable, runner, "--isolate"])
        self.assertEqual(screen[0], sys.executable)
        self.assertEqual(screen[1].name, "consistency_audit.py")
        self.assertEqual(screen[2].name, "pairs.tsv")
        self.assertEqual(len(screen), 3)

    def test_offline_replay_never_generates_and_stops_at_the_first_failure(self):
        calls = self.calls(self.work, "--cache", self.cache)
        self.assertFalse(any("generate" in str(arg) for command in calls for arg in command))
        self.assertIn([self.cache / "envs/inspect/bin/python",
                       master.ROOT / "tests/project_benchmark/repeat_tool_evidence.py",
                       self.work / "envelope-01"], [call[:3] for call in calls])
        self.assertEqual(calls[-1][0], self.cache / "envs/bank/bin/python")
        self.assertEqual(calls[-1][2:], [master.ROOT / "docs/AIpostdoc/results/reuse_2026_12_17/pairs.tsv",
                                         "--upstream"])
        self.assertEqual(calls[-2][-1], "--isolate")
        self.assertEqual(calls[-3][-1], "--upstream")
        self.assertEqual(len(self.calls(self.work, result=1)), 1)

    def test_explicit_generation_uses_the_cached_model_then_verifies(self):
        generate, verify = self.calls(self.work, "--stage", "generate", "--study", "transfer",
                                      "--cache", self.cache)
        self.assertEqual(generate[0], self.cache / "envs/local/bin/python")
        self.assertEqual(generate[2:], ["generate", self.work / "transfer-01"])
        self.assertEqual(verify[2:], ["verify", self.work / "transfer-01"])
        for stage in ("collect", "prepare", "retrieval", "pages", "envelope"):
            study = ["--study", "diagnostic"] if stage == "prepare" else []
            call, = self.calls(self.work, "--stage", stage, *study)
            self.assertEqual("--generate" in call, stage == "envelope")
        consistency, = self.calls(self.work, "--stage", "consistency", "--cache", self.cache)
        self.assertEqual(consistency[0], self.cache / "envs/bank/bin/python")
        self.assertEqual(consistency[1], master.ROOT / "tests/project_benchmark/consistency_audit.py")
        self.assertEqual(consistency[-1], "--upstream")
        self.assertEqual(consistency[-2].parent, self.work)
        self.assertRegex(consistency[-2].name, r"^consistency-\d+T\d+Z\.json$")
        isolate, verify_isolate = self.calls(self.work, "--stage", "isolate")
        self.assertEqual(isolate[2:], ["generate", self.work / "isolate-01"])
        self.assertEqual(verify_isolate[2:], ["verify", self.work / "isolate-01"])
        prepare, = self.calls(self.work, "--stage", "prepare-isolate")
        self.assertEqual(prepare[2:], ["prepare", "isolate", self.work / "isolate-01"])

    def test_invalid_combinations_do_not_start_any_stage(self):
        for flags in (["claim-pairs", "--stage", "collect"], ["claim-pairs", "work", "--until", "today"],
                      ["claim-pairs", "work", "--stage", "prepare"], ["claim-pairs", "--study", "transfer"],
                      ["claim-pairs", "work", "--stage", "full"], ["source-use", "work", "--stage", "pages"],
                      ["score"], ["setup", "work", "--cache", "cache"]):
            with self.subTest(flags=flags), patch.object(sys, "argv", ["campaign", *flags]), \
                    patch.object(sys, "stderr", io.StringIO()), self.assertRaises(SystemExit) as error:
                campaign.main()
            self.assertEqual(error.exception.code, 2)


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
