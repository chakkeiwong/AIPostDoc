"""Run from the checkout. All downloads and environments stay under --work."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from urllib.request import urlopen
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SURVEY = ROOT / "docs/AIpostdoc/literature/ai_research_evaluation_2026_12_14"
GROUPS = {
    "bank": "numpy==2.1.3 pandas==3.0.5 scipy scikit-learn pytest ir-measures rank-bm25",
    "graph": "langgraph langgraph-checkpoint-sqlite autogen-agentchat agent-framework-core",
    "screen": "asreview==3.1.2",
    "local": "llama-cpp-python==0.3.16",
    "dense": "onnxruntime tokenizers numpy huggingface-hub",
    "openreview": "open-deep-research==0.0.16 mcp<2",
    "evo": "evoscientist==0.4.7",
    "client": "grobid-client-python==0.2.2",
    "inspect": "inspect-ai",
    "search": "pyterrier[java]==1.1.2",
    "qa": "paper-qa",
    "dspy": "dspy",
    "ragas": "ragas",
    "crew": "crewai",
    "storm": "knowledge-storm huggingface-hub==0.25.2",
    "gptr": "gpt-researcher langchain<1 langchain-community<0.4 langchain-openai<1",
    "scripts": "numpy scipy pandas pydantic nltk scikit-learn tqdm requests pyyaml beautifulsoup4 rapidfuzz regex loguru rich jsonlines bibtexparser<2 pypdf",
}
MODEL_ASSETS = {
    "qwen": {
        "url": "https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/resolve/91cad51170dc346986eccefdc2dd33a9da36ead9/qwen2.5-1.5b-instruct-q4_k_m.gguf",
        "sha256": "6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e",
        "size": 1117320736,
        "path": "models/qwen.gguf",
        "revision": "91cad51170dc346986eccefdc2dd33a9da36ead9",
    },
    "minilm_onnx": {
        "url": "https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/resolve/1110a243fdf4706b3f48f1d95db1a4f5529b4d41/onnx/model.onnx",
        "sha256": "6fd5d72fe4589f189f8ebc006442dbb529bb7ce38f8082112682524616046452",
        "size": 90405214,
        "path": "models/model.onnx",
        "revision": "1110a243fdf4706b3f48f1d95db1a4f5529b4d41",
    },
    "minilm_tokenizer": {
        "url": "https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/resolve/1110a243fdf4706b3f48f1d95db1a4f5529b4d41/tokenizer.json",
        "sha256": "be50c3628f2bf5bb5e3a7f17b1f74611b2561a3a27eeab05e5aa30f411572037",
        "size": 466247,
        "path": "models/tokenizer.json",
        "revision": "1110a243fdf4706b3f48f1d95db1a4f5529b4d41",
    },
}
SUPPORT_ASSETS = {
    "terrier": {
        "url": "https://repo.maven.apache.org/maven2/org/terrier/terrier-assemblies/5.11/terrier-assemblies-5.11-jar-with-dependencies.jar",
        "sha256": "6bd866e152573c1cb7e7ffbd731f13b48992dc926c0c34806f72e8c80935554c",
        "size": 104445177,
        "path": "jars/terrier-assemblies-5.11-jar-with-dependencies.jar",
        "revision": "5.11",
    },
    "terrier_helper": {
        "url": "https://repo.maven.apache.org/maven2/org/terrier/terrier-python-helper/0.0.8/terrier-python-helper-0.0.8.jar",
        "sha256": "87a8040827f26bc352aeb76c46aedfb12226566853838222b0fbd790e6c9df4c",
        "size": 37524,
        "path": "jars/terrier-python-helper-0.0.8.jar",
        "revision": "0.0.8",
    },
    "cl100k_base": {
        "url": "https://openaipublic.blob.core.windows.net/encodings/cl100k_base.tiktoken",
        "sha256": "223921b76ee99bde995b7ff738513eef100fb51d18c93597a113bcffe865b2a7",
        "size": 1681126,
        "path": "cache/tiktoken/9b5ad71b2ce5302211f9c61530b329a4922fc6a4",
        "revision": "cl100k_base from tiktoken 0.14.0",
    },
}
UV_RELEASE = {
    "version": "0.13.15",
    "url": "https://files.pythonhosted.org/packages/3c/02/3b4eb5ec9e7fa1dc7d195a09e46dbc828ba671f728d7fe257ae6ec77c7b5/uv-0.13.15-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl",
    "member": "uv-0.13.15.data/scripts/uv",
    "wheel_sha256": "58264a947daa2a6da71cd7d63542c0cb3369e70aec905fa13d936d7c67c93b28",
    "wheel_size": 18220893,
    "sha256": "47c768c92ed361f861eb2dad29f78737499b32cb5c4580cbac094fcba02d68b4",
}
SOURCE_COMPANIONS = {
    "deep": {
        "shared.py": "e6b75ae950802b5079375d0dd6e1f1278f9f7f3f4ab6754f5bf41b1030c9318d",
        "process_control.py": "6290d6bbd858f3fb53f4432b8539bb949282df510a5d7920a896ccbef9f0c3e0",
    },
}


def registry():
    rows = {}
    for folder in (SURVEY, SURVEY / "extension"):
        for line in (folder / "implementation_registry.jsonl").read_text().splitlines():
            row = json.loads(line)
            if row["id"] in rows:
                raise ValueError(f"Duplicated source {row['id']}")
            rows[row["id"]] = row
    return rows


def stage(name, work, deadline):
    row = registry()[name]
    if "revision" not in row:
        return {"source": row["source"], "access": row["status"]}
    dest = work / "sources" / name
    dest.mkdir(parents=True, exist_ok=True)
    records = {}
    pinned = [("file", row["source"], row["sha256"]),
              ("license", row.get("license_url"), row.get("license_sha256"))]
    pinned.extend((filename, row["source"].rsplit("/", 1)[0] + "/" + filename, digest)
                  for filename, digest in SOURCE_COMPANIONS.get(name, {}).items())
    for field, url, digest in pinned:
        if not url:
            continue
        path = dest / url.split("/")[-1]
        present = path.exists()
        if not present:
            with urlopen(url, timeout=min(45, remaining(deadline))) as response:
                data = response.read()
        else:
            data = path.read_bytes()
        if sha256(data).hexdigest() != digest:
            raise ValueError(f"Digest mismatch {url}")
        if not present:
            with path.open("xb") as stream:
                stream.write(data)
        records[field] = str(path.relative_to(work))
        if field != "file":
            records[field + "_sha256"] = digest
    return dict(records, revision=row["revision"], sha256=row["sha256"])


def stage_asset(name, row, work, deadline):
    target = work / row["path"]
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        digest = file_digest(target)
        if target.stat().st_size != row["size"] or digest != row["sha256"]:
            raise ValueError(f"Existing asset has wrong size or digest and was preserved: {target}")
        return dict(path=str(target.relative_to(work)), sha256=digest,
                    size=target.stat().st_size, revision=row["revision"],
                    url=row["url"], access="verified existing asset")

    downloads = work / "downloads"
    downloads.mkdir(parents=True, exist_ok=True)
    partial = downloads / f"{name}.{time.time_ns()}.partial"
    digest = sha256()
    total = 0
    try:
        with urlopen(row["url"], timeout=min(45, remaining(deadline))) as response, partial.open("xb") as output:
            while True:
                remaining(deadline)
                block = response.read(1024 * 1024)
                if not block:
                    break
                total += len(block)
                if total > row["size"]:
                    raise ValueError(f"Download exceeds recorded size: {name}")
                output.write(block)
                digest.update(block)
        if total != row["size"] or digest.hexdigest() != row["sha256"]:
            raise ValueError(f"Downloaded model asset failed size or digest check: {name}")
        if target.exists():
            raise FileExistsError(f"Refusing to replace model asset: {target}")
        partial.replace(target)
    except Exception as exc:
        raise RuntimeError(f"Download failed for {name}; partial file is {partial}: {exc}") from exc
    return dict(path=str(target.relative_to(work)), sha256=digest.hexdigest(),
                size=total, revision=row["revision"], url=row["url"], access="downloaded and verified")


def stage_model(name, work, deadline):
    return stage_asset(name, MODEL_ASSETS[name], work, deadline)


def remaining(deadline):
    seconds = deadline - time.time()
    if seconds < 1:
        raise TimeoutError("Reached run deadline")
    return seconds


def file_digest(path):
    digest = sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def stage_uv(work, deadline):
    target = work / "bootstrap/bin/uv"
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        digest = file_digest(target)
        if digest != UV_RELEASE["sha256"]:
            raise ValueError(f"Existing uv binary has wrong digest and was preserved: {target}")
        version = subprocess.check_output([target, "--version"], text=True).strip()
        if not version.startswith("uv " + UV_RELEASE["version"] + " "):
            raise ValueError(f"Existing uv version does not match its pinned release: {version}")
        return dict(path=str(target.relative_to(work)), sha256=digest,
                    version=version, url=UV_RELEASE["url"], access="verified existing binary")

    downloads = work / "downloads"
    downloads.mkdir(parents=True, exist_ok=True)
    archive_path = downloads / f"uv.{time.time_ns()}.whl"
    try:
        with urlopen(UV_RELEASE["url"], timeout=min(45, remaining(deadline))) as response, archive_path.open("xb") as output:
            while True:
                remaining(deadline)
                block = response.read(1024 * 1024)
                if not block:
                    break
                if output.tell() + len(block) > UV_RELEASE["wheel_size"]:
                    raise ValueError("uv wheel exceeds recorded size")
                output.write(block)
        if archive_path.stat().st_size != UV_RELEASE["wheel_size"] or file_digest(archive_path) != UV_RELEASE["wheel_sha256"]:
            raise ValueError("uv wheel size or published digest does not match")
        with ZipFile(archive_path) as archive:
            binary = archive.read(UV_RELEASE["member"])
        if sha256(binary).hexdigest() != UV_RELEASE["sha256"]:
            raise ValueError("Pinned uv binary digest does not match")
        with target.open("xb") as output:
            output.write(binary)
        target.chmod(0o755)
        version = subprocess.check_output([target, "--version"], text=True).strip()
        if not version.startswith("uv " + UV_RELEASE["version"] + " "):
            raise ValueError(f"Downloaded uv version does not match: {version}")
    except Exception as exc:
        raise RuntimeError(f"uv bootstrap failed; downloaded archive is {archive_path}: {exc}") from exc
    return dict(path=str(target.relative_to(work)), sha256=UV_RELEASE["sha256"],
                version=version, url=UV_RELEASE["url"], access="downloaded and verified")


def install(name, work, dest, deadline, python, lock_dir):
    uv = work / "bootstrap/bin/uv"
    env_name = "gptr_clean" if name == "gptr" else name
    env = work / "envs" / env_name
    exe = env / "bin/python"
    settings = dict(os.environ, UV_CACHE_DIR=str(work / "cache/uv"), UV_PYTHON_DOWNLOADS="never",
                    UV_CONCURRENT_DOWNLOADS="4", UV_CONCURRENT_BUILDS="1", UV_NO_PROGRESS="1",
                    UV_DEFAULT_INDEX="https://pypi.org/simple", UV_SYSTEM_CERTS="true",
                    CMAKE_BUILD_PARALLEL_LEVEL="4", CMAKE_ARGS="-DGGML_CUDA=OFF -DGGML_NATIVE=OFF")
    def run(*cmd):
        with (dest / f"{name}.log").open("a") as log:
            print(" ".join(map(str, cmd)), file=log, flush=True)
            return subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=log,
                                  text=True, env=settings, timeout=min(600, remaining(deadline))).stdout
    if not exe.exists():
        run(uv, "venv", "--python", python, env)
    lock = lock_dir / (name + ".txt") if lock_dir else None
    specs = ["-r", lock] if lock else GROUPS[name].split()
    wheels = [] if name in {"storm", "screen", "local", "scripts", "evo", "openreview"} else ["--only-binary", ":all:"]
    args = [uv, "pip", "install", "--python", exe, *wheels,
            "--torch-backend", "cpu", *specs]
    run(*args)
    freeze = run(uv, "pip", "freeze", "--python", exe)
    (dest / (name + ".txt")).write_text(freeze)
    if lock and set(freeze.splitlines()) != set(lock.read_text().splitlines()):
        raise ValueError(f"Installed package versions differ from {lock}")
    run(uv, "pip", "check", "--python", exe)
    return dict(environment=str(env.relative_to(work)), python=run(exe, "-V").strip(), requested=GROUPS[name],
                versions=freeze.splitlines(), check="passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", choices=["bootstrap", "sources", "install", "models", "support"])
    parser.add_argument("names", nargs="*")
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--until", required=True, help="Absolute ISO deadline with time zone")
    parser.add_argument("--python", default=sys.executable)
    parser.add_argument("--locks", type=Path)
    args = parser.parse_args()
    clock = datetime.fromisoformat(args.until.replace("Z", "+00:00"))
    if clock.tzinfo is None:
        parser.error("Include a timezone")
    deadline = clock.timestamp()
    if not 0 < deadline - time.time() <= 22 * 3600:
        parser.error("Set a future deadline no more than 22 hours away")
    work = args.work.resolve()
    sources = args.step == "sources"
    choices = (registry() if sources else GROUPS if args.step == "install"
               else MODEL_ASSETS if args.step == "models"
               else SUPPORT_ASSETS if args.step == "support" else {"uv": UV_RELEASE})
    names = args.names or list(choices)
    if len(set(names)) != len(names) or not set(names) <= choices.keys():
        parser.error("Expected unique known names")
    if os.environ.get("CUDA_VISIBLE_DEVICES") != "-1":
        parser.error("Use CUDA_VISIBLE_DEVICES=-1 for CPU-only runs")
    dest = work / (args.step + "-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ"))
    dest.mkdir(parents=True)
    print(dest, flush=True)
    def execute(name):
        start = time.time()
        try:
            if sources:
                result = stage(name, work, deadline)
            elif args.step == "models":
                result = stage_model(name, work, deadline)
            elif args.step == "support":
                result = stage_asset(name, SUPPORT_ASSETS[name], work, deadline)
            elif args.step == "bootstrap":
                result = stage_uv(work, deadline)
            else:
                result = install(name, work, dest, deadline, args.python, args.locks)
        except Exception as exc:
            result = {"error": str(exc)}
        result["seconds"] = round(time.time() - start, 3)
        (dest / (name + ".json")).write_text(json.dumps(result, indent=2) + "\n")
        print(name, result.get("error", result.get("access", "ok")), flush=True)
        return "error" in result
    with ThreadPoolExecutor(5 if sources else 2) as pool:
        failures = sum(pool.map(execute, names))
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
