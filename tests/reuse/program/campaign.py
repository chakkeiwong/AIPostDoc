"""Prepare, exercise, and score the AIPostDoc public development bank."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import platform
import shlex
import shutil
import subprocess
import sys
import time

import master

SOURCE_STAGES = ("collect", "preflight", "pilot", "full", "verify")
PAIR_STAGES = ("collect", "prepare", "generate", "prepare-isolate", "isolate",
               "envelope", "retrieval", "pages", "verify", "consistency")


def claim_pairs(work, stage, study, cache):
    """No directory means portable checks. A directory defaults to read-only local replay."""
    folder = master.ROOT / "tests/project_benchmark"
    review = folder / "review_claim_pairs.py"
    screen = [folder / "consistency_audit.py", master.ROOT / "docs/AIpostdoc/results/reuse_2026_12_17/pairs.tsv"]
    env = dict(os.environ, CUDA_VISIBLE_DEVICES="-1", PYTHONDONTWRITEBYTECODE="1",
               OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="6", MKL_NUM_THREADS="1",
               AIPOSTDOC_REUSE_CACHE=str(cache / "pinned_bank"))
    python = sys.executable
    bank, inspect, model = [cache / "envs" / name / "bin/python" for name in ("bank", "inspect", "local")]
    if work is None:
        commands = [[python, review, "--example"], [python, review, "--isolate"], [python, *screen]]
    elif stage == "collect":
        commands = [[python, folder / "claim_sources.py", "collect", work / "sources-01"]]
    elif stage in ("prepare", "generate", "prepare-isolate", "isolate"):
        current = "isolate" if stage in ("prepare-isolate", "isolate") else study
        path = work / (current + "-01")
        commands = ([[python, folder / "claim_pairs.py", "prepare", current, path]]
                    if stage in ("prepare", "prepare-isolate")
                    else [[model, folder / "claim_pairs.py", "generate", path],
                          [python, folder / "claim_pairs.py", "verify", path]])
    elif stage == "envelope":
        commands = [[inspect, folder / "repeat_tool_evidence.py", work / "envelope-01", "--generate", model]]
    elif stage == "retrieval":
        commands = [[python, folder / "paper_retrieval.py", "run", work / "retrieval-01",
                     "--cache", cache, "--ra", python]]
    elif stage == "pages":
        commands = [[python, folder / "page_context.py", "run", work / "pages-01"]]
    elif stage == "consistency":
        output = work / f"consistency-{datetime.now(timezone.utc):%Y%m%dT%H%M%S%fZ}.json"
        commands = [[bank, *screen, output, "--upstream"]]
    else:
        commands = [[python, folder / "claim_sources.py", "verify", work / "sources-01"]]
        commands.extend([python, folder / "claim_pairs.py", "verify", work / (name + "-01")]
                        for name in ("format", "diagnostic", "isolate", "transfer"))
        commands.extend([[inspect, folder / "repeat_tool_evidence.py", work / "envelope-01"],
                         [python, folder / "paper_retrieval.py", "verify", work / "retrieval-01"],
                         [python, folder / "page_context.py", "verify", work / "pages-01"],
                         [bank, review, "--work", work, "--upstream"],
                         [bank, review, "--work", work, "--upstream", "--isolate"],
                         [bank, *screen, "--upstream"]])
    for command in commands:
        result = subprocess.call(command, cwd=master.ROOT, env=env)
        if result:
            return result
    return 0


def source_use(work, stage, until):
    """Run one local stage with the caller's interpreter and the original deadline."""
    folder = master.ROOT / "tests/project_benchmark"
    inputs = work / "inputs-01"
    if stage == "verify":
        command = [folder / "review_source_use.py", inputs, work / "full-01"]
    else:
        command = [folder / "ra_source_use.py", stage, inputs]
        if stage == "collect":
            command.extend(["--until", until])
        else:
            command.append(work / f"{stage}-01")
            if stage in ("pilot", "full"):
                previous = "preflight" if stage == "pilot" else "pilot"
                command.extend(["--previous", work / f"{previous}-01"])
    env = dict(os.environ, CUDA_VISIBLE_DEVICES="-1", PYTHONDONTWRITEBYTECODE="1",
               OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="6")
    return subprocess.call([sys.executable, *command], cwd=master.ROOT, env=env)


def main():
    if sys.argv[1:2] == ["replay-reasoning"]:
        runner = master.ROOT / "tests/project_benchmark/replay_reasoning.py"
        return subprocess.call([sys.executable, "-B", runner, *sys.argv[2:]],
                               env=dict(os.environ, CUDA_VISIBLE_DEVICES="-1"))
    if sys.argv[1:2] == ["reasoning"]:
        runner = master.ROOT / "tests/project_benchmark/reasoning.py"
        return subprocess.call([sys.executable, "-B", runner, *sys.argv[2:]],
                               env=dict(os.environ, CUDA_VISIBLE_DEVICES="-1"))
    if sys.argv[1:2] == ["replay-review"]:
        runner = master.ROOT / "tests/project_benchmark/replay_review.py"
        return subprocess.call([sys.executable, "-B", runner, *sys.argv[2:]],
                               env=dict(os.environ, CUDA_VISIBLE_DEVICES="-1"))
    if sys.argv[1:2] == ["expand-pages"]:
        runner = master.ROOT / "tests/project_benchmark/expand_pages.py"
        return subprocess.call([sys.executable, "-B", runner, *sys.argv[2:]],
                               env=dict(os.environ, CUDA_VISIBLE_DEVICES="-1"))
    if sys.argv[1:2] == ["transfer"]:
        runner = master.ROOT / "tests/project_benchmark/transfer.py"
        return subprocess.call([sys.executable, "-B", runner, *sys.argv[2:]],
                               env=dict(os.environ, CUDA_VISIBLE_DEVICES="-1",
                                        OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1"))
    if sys.argv[1:2] == ["report"]:
        runner = master.ROOT / "tests/project_benchmark/report_transfer.py"
        return subprocess.call([sys.executable, "-B", runner, *sys.argv[2:]],
                               env=dict(os.environ, CUDA_VISIBLE_DEVICES="-1",
                                        OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1"))
    if sys.argv[1:2] == ["review"]:
        runner = master.ROOT / "tests/project_benchmark/review_protocols.py"
        return subprocess.call([sys.executable, "-B", runner, *sys.argv[2:]],
                               env=dict(os.environ, CUDA_VISIBLE_DEVICES="-1",
                                        OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1"))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("setup", "smoke", "full", "score", "source-use", "claim-pairs", "review", "transfer", "report", "expand-pages", "replay-review", "reasoning", "replay-reasoning"),
                        help="Run review --help for cross-topic exercises and offline scoring.")
    parser.add_argument("work", type=Path, nargs="?", help="Omit only for the portable claim-pairs checks")
    parser.add_argument("--stage", choices=sorted(set(SOURCE_STAGES + PAIR_STAGES)),
                        help="Source-use or claim-pairs only. Defaults to offline verification.")
    parser.add_argument("--study", choices=("format", "diagnostic", "transfer"),
                        help="Select a claim-pairs study for prepare or generate")
    parser.add_argument("--cache", type=Path, help="Cached survey directory for local claim-pairs replay")
    parser.add_argument("--until", help="Absolute deadline with timezone. For source-use, set only at collection.")
    parser.add_argument("--python311", type=Path, help="CPython 3.11 for setup")
    parser.add_argument("--python313", type=Path, help="CPython 3.13 for setup")
    args = parser.parse_args()
    if args.phase == "claim-pairs":
        stage = args.stage or "verify"
        if args.until or args.python311 or args.python313 or stage not in PAIR_STAGES:
            parser.error("Use claim-pairs stages with the fixed campaign deadline and cached interpreters")
        if (stage in ("prepare", "generate")) != bool(args.study):
            parser.error("--study is required for prepare and generate only. Isolate is fixed.")
        if args.work is None and (stage != "verify" or args.cache):
            parser.error("Provide the local work directory for this claim-pairs command")
        cache = args.cache or master.ROOT / "runs/reuse_2026_12_15/replay-clean-02"
        return claim_pairs(args.work and args.work.resolve(), stage, args.study, cache.resolve())
    if args.work is None or args.cache or args.study:
        parser.error("Provide a work directory. Only claim-pairs uses --cache or --study")
    if args.phase == "source-use":
        if args.stage and args.stage not in SOURCE_STAGES:
            parser.error("Invalid source-use stage")
        if (args.stage == "collect") != (args.until is not None):
            parser.error("Source-use requires --until at collection only")
        if args.python311 or args.python313:
            parser.error("Run source-use with the interpreter for the selected stage")
        return source_use(args.work.resolve(), args.stage or "verify", args.until)
    if args.stage or args.until is None:
        parser.error("The survey phases require --until and do not accept --stage")
    until = datetime.fromisoformat(args.until.replace("Z", "+00:00"))
    if until.tzinfo is None or not 1 < until.timestamp() - time.time() <= 22 * 3600:
        parser.error("Set a timezone-aware deadline no more than 22 hours away")
    if args.phase == "setup" and (args.python311 is None or args.python313 is None):
        parser.error("Provide --python311 and --python313 for setup")

    work = args.work.resolve()
    here = master.HERE
    launch = work / f"{args.phase}-{datetime.now(timezone.utc):%Y%m%dT%H%M%S%fZ}"
    launch.mkdir(parents=True)
    print(launch, flush=True)
    env = dict(os.environ, CUDA_VISIBLE_DEVICES="-1", PYTHONDONTWRITEBYTECODE="1",
               PYTHONPATH=str(master.ROOT / "src"),
               AIPOSTDOC_REUSE_CACHE=str(work / "pinned_bank"),
               HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1", HF_HUB_DISABLE_TELEMETRY="1",
               OTEL_SDK_DISABLED="true", CREWAI_DISABLE_TELEMETRY="true",
               XDG_CACHE_HOME=str(work / "cache"), HF_HOME=str(work / "cache/huggingface"),
               TIKTOKEN_CACHE_DIR=str(work / "cache/tiktoken"),
               OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")
    java = shutil.which("java")
    if java:
        env.setdefault("JAVA_HOME", str(Path(java).resolve().parents[1]))
    manifest = {"phase": args.phase, "start_utc": datetime.now(timezone.utc).isoformat(),
                "deadline": until.isoformat(), "platform": platform.platform(), "gpu_hidden": True,
                "data": "tests/reuse/questions.json and key.json",
                "model_seed": 0, "screening_seeds": list(range(20261215, 20261220)),
                "checkout": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=master.ROOT,
                                                    text=True).strip(), "commands": []}
    manifest_path = launch / "manifest.json"

    def save():
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")

    def run(label, command, stdout=None, cwd=master.ROOT):
        command = list(map(str, command))
        log_path = launch / (label + ".log")
        record = {"label": label, "command": command, "cwd": str(cwd),
                  "log": log_path.name, "status": "running"}
        manifest["commands"].append(record)
        save()
        start = time.monotonic()
        try:
            with log_path.open("x") as log:
                print(shlex.join(command), file=log, flush=True)
                if stdout is None:
                    process = subprocess.run(command, env=env, cwd=cwd, stdout=log, stderr=log,
                                             timeout=master.remaining(until.timestamp()))
                else:
                    with stdout.open("x") as stream:
                        process = subprocess.run(command, env=env, cwd=cwd, stdout=stream, stderr=log,
                                                 timeout=master.remaining(until.timestamp()))
            record.update(status="passed" if process.returncode == 0 else "failed",
                          exit_code=process.returncode)
        except (OSError, subprocess.TimeoutExpired) as error:
            record.update(status="failed", error=str(error))
        record["seconds"] = round(time.monotonic() - start, 3)
        save()
        print(label, record["status"], flush=True)
        return record["status"] == "passed"

    def interpreter(name):
        return work / "envs" / ("gptr_clean" if name == "gptr" else name) / "bin/python"

    end = ("--until", args.until)
    if args.phase == "setup":
        start = [sys.executable, here / "master.py"]
        tail = ["--work", work, *end]
        if run("bootstrap", [*start, "bootstrap", *tail]):
            locks = ["--locks", here / "locks", "--python"]
            bank_ok = run("install-bank", [*start, "install", "bank", *tail, *locks, args.python313.absolute()])
            groups_ok = run("install-311", [*start, "install", *(n for n in master.GROUPS if n != "bank"),
                                             *tail, *locks, args.python311.absolute()])
            if bank_ok and groups_ok:
                run("capture-environments", [sys.executable, here / "capture_envs.py",
                                               work, launch / "locks"])
        run("sources", [*start, "sources", *tail])
        run("bank-sources", [sys.executable, here.parent / "sources.py"])
        run("models", [*start, "models", *tail])
        run("support", [*start, "support", *tail])
        if not (work / "inputs").is_dir():
            run("prepare", [sys.executable, here / "prepare.py", work])
    elif args.phase in ("smoke", "full"):
        env["RA_PYTHON"] = str(args.python311.absolute() if args.python311 else interpreter("graph"))
        env["AIPOSTDOC_REUSE_PYTHON"] = str(interpreter("bank"))
        (launch / "home").mkdir()
        env.update(HOME=str(launch / "home"), LITELLM_LOCAL_MODEL_COST_MAP="True")
        env.pop("AIPOSTDOC_ANSWERS", None)
        run("fixtures", [interpreter("bank"), "-m", "pytest", "-q", "tests/reuse", "tests/test_mission_control.py"])
        for label, answers in (("edit-control", master.ROOT / "tests/small/example_answers.json"),
                               ("edit-error", master.SURVEY / "deliberately_wrong_explanation.json")):
            env["AIPOSTDOC_ANSWERS"] = str(answers)
            run(label, [interpreter("bank"), "-m", "pytest", "-s", "-q", "tests/small"])
        env.pop("AIPOSTDOC_ANSWERS")
        run("rules", [interpreter("bank"), here / "rule_checks.py", work, launch / "rules.json"])
        baseline_path = launch / "replay.json"
        baseline_ok = run("original-bank", [interpreter("bank"), here.parent / "compare.py"], stdout=baseline_path)
        if baseline_ok:
            baseline_ok = run("baseline-match", ["cmp", here.parent / "baseline.json", baseline_path])
        for name in ("bank", "qa", "dense"):
            run(name + "-retrieval", [interpreter(name), here / "retrieval.py", name, work, launch / (name + ".json")])
        run("terrier", [interpreter("search"), here / "terrier.py", work, launch / "search.json"])
        run("screening", [interpreter("screen"), here / "screening.py", launch / "screen.json"], cwd=launch)
        run("deep", [interpreter("scripts"), here / "deep_compaction.py", work, launch / "deep/compaction.json"])
        run("source-helpers", [interpreter("scripts"), here / "source_checks.py", work, launch / "source-checks.json"])
        for name in ("storm", "client", "gptr", "openreview", "ragas", "inspect", "dspy"):
            folder = launch / name
            folder.mkdir()
            run(name, [interpreter(name), here / "components.py", name, folder / "result.json"], cwd=folder)
        for name, env_name in (("graph", "graph"), ("framework", "graph"), ("autogen", "graph"),
                               ("crew", "crew"), ("evo", "evo")):
            folder = launch / "restart"
            folder.mkdir(exist_ok=True)
            command = [interpreter(env_name), here / "restart.py", name, folder]
            if run(name + "-write", [*command, "write"], cwd=folder):
                run(name + "-read", [*command, "read"], cwd=folder)
        if args.phase == "full" and baseline_ok:
            # Use the same output layout expected by the existing scoring commands.
            for name in ("matched-01", "matched-02"):
                (work / name).mkdir(exist_ok=False)
            for name in ("bank", "dense", "search", "qa"):
                source = launch / (name + ".json")
                if source.exists():
                    (work / "matched-01" / source.name).write_bytes(source.read_bytes())
            with (work / "replay.json").open("xb") as destination:
                destination.write(baseline_path.read_bytes())
            model_320_ok = False
            for limit in (160, 320):
                passed = run(f"model-{limit}", [interpreter("local"), here / "model.py", work,
                             work / f"matched-01/{limit}.jsonl", "--tokens", limit, *end])
                if limit == 320:
                    model_320_ok = passed
            run("open", [interpreter("local"), here / "open_rerun.py", work, work / "matched-01/open-320.jsonl", *end])
            if model_320_ok:
                run("routes", [interpreter("local"), here / "pipeline_replay.py", work,
                    work / "matched-01/320.jsonl", work / "matched-02/route-balanced-320.jsonl", *end])
    else:
        env["RA_PYTHON"] = str(args.python311.absolute() if args.python311 else interpreter("graph"))
        run("analyze", [interpreter("bank"), here / "analyze.py", work, launch])
        run("evaluate", [sys.executable, here / "evaluate_outputs.py", work, launch])
        run("controls", [sys.executable, here / "route_controls.py",
                         work / "matched-02/route-balanced-320.jsonl", launch / "route_controls.json"])

    manifest["stop_utc"] = datetime.now(timezone.utc).isoformat()
    manifest["status"] = "passed" if all(r["status"] == "passed" for r in manifest["commands"]) else "partial"
    save()
    return int(manifest["status"] != "passed")


if __name__ == "__main__":
    sys.exit(main())
