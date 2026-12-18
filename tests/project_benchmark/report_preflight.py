"""Token-count every frozen report prompt with the exact local model runtime."""
import importlib.metadata
import json
import os
from pathlib import Path
import sys

from collect_tool_outputs import read_json
import transfer_worker as worker
from report_transfer import ARMS, bank_context
from ra_sources import check
from run_model import digest
from ra_chain import MODEL, MODEL_DIR, CONTEXT, MARGIN, DECODING, THREADS, WEIGHTS, save


def main(folder):
    folder = Path(folder)
    check(all(os.environ.get(k) == v for k, v in worker.ENV.items()), "CPU environment mismatch")
    check(importlib.metadata.version("llama-cpp-python") == "0.3.16", "Unexpected llama.cpp version")
    inputs = read_json(folder / "all_inputs.json")
    meta = read_json(folder / "manifest.json")
    _, bank_info, _, _, _, _ = bank_context(meta["bank"])
    tasks = [task for arm in inputs for task in inputs[arm]]
    expected = len(ARMS) * sum(len(topic["variants"]) for topic in bank_info["topics"])
    if bank_info.get("copies"):
        copies = read_json(worker.ROOT / bank_info["copies"])
        expected += 3 * (len(copies) + sum(bool(c.get("repair")) for c in copies))
    check(len(tasks) == expected and len({task["id"] for task in tasks}) == expected,
          "Wrong prompt roster")
    for filename, expected in WEIGHTS.items():
        check(digest(MODEL_DIR / filename) == expected, "Model weight changed: " + filename)
    from llama_cpp import Llama

    model = Llama(model_path=str(MODEL_DIR / (MODEL + ".gguf")), chat_format="chatml",
                  n_ctx=CONTEXT, n_gpu_layers=0, n_threads=THREADS,
                  n_threads_batch=THREADS, seed=0, verbose=False)
    sizes = worker.measure(model, {task["id"]: {"first": task["prompt"]} for task in tasks})
    maximum = max(entry["first"]["prompt_tokens"] for entry in sizes.values())
    check(maximum < CONTEXT - MARGIN - DECODING["max_tokens"],
          f"Prompt overflow ({maximum} tokens)")
    save(folder / "preflight_sizes.json", dict(
        prompts=len(tasks), maximum_prompt_tokens=maximum, context=CONTEXT, margin=MARGIN,
        max_completion_tokens=DECODING["max_tokens"], model=MODEL, weights=WEIGHTS,
        llama_cpp="0.3.16", threads=THREADS, gpu="intentionally hidden",
        token_counts={uid: item["first"]["prompt_tokens"] for uid, item in sizes.items()},
        prompt_hashes={uid: item["first"]["prompt_sha256"] for uid, item in sizes.items()}))
    model.close()
    print(json.dumps(dict(prompts=len(tasks), maximum_prompt_tokens=maximum), indent=2))


if __name__ == "__main__":
    main(sys.argv[1])
