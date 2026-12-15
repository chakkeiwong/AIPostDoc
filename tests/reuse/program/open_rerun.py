"""Clarified answerability measure on the frozen 38 open-advice prompts."""
import argparse
from datetime import datetime
import json
import os
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
import model

DEFINITION = (" Set answerable=yes if these excerpts provide enough evidence to decide the question, "
              "whether the conclusion is yes or no. Set answerable=no only if a decisive fact is missing. "
              "State the conclusion separately from this evidence-sufficiency label.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=Path)
    parser.add_argument("dest", type=Path)
    parser.add_argument("--until", required=True)
    args = parser.parse_args()
    if os.environ.get("CUDA_VISIBLE_DEVICES") != "-1":
        parser.error("CPU-only run required")
    deadline = datetime.fromisoformat(args.until.replace("Z", "+00:00"))
    if deadline.tzinfo is None or not 0 < deadline.timestamp() - time.time() <= 22 * 3600:
        parser.error("Set a timezone-aware deadline no more than 22 hours away")
    model_path = args.work / "models/qwen.gguf"
    model.verify_model(model_path)
    inputs = model.load_inputs(args.work)
    tasks = [row for row in model.tasks(inputs) if row[0] == "advice"]
    if len(tasks) != 76:
        raise ValueError(f"Expected 76 paired open-advice calls, found {len(tasks)}")
    from llama_cpp import Llama
    llm = Llama(model_path=str(model_path), chat_format="chatml", n_gpu_layers=0, n_ctx=2048,
                n_threads=6, n_threads_batch=6, seed=0, verbose=False)
    with args.dest.open("x") as output:
        for index, (task, arm, label, content, instruction, props) in enumerate(tasks):
            if time.time() >= deadline.timestamp():
                raise TimeoutError("Campaign deadline")
            props["citations"] = {"type": "array", "items": {"type": "integer"}, "uniqueItems": True}
            prompt = instruction + DEFINITION + (" " + model.CHECKLIST if arm == "checklist" else "") + "\n" + content
            schema = {"type": "json_object", "schema": {"type": "object", "properties": props,
                      "required": list(props), "additionalProperties": False}}
            llm.reset()
            start = time.monotonic()
            response = llm.create_chat_completion(messages=[{"role": "user", "content": prompt}],
                                                  response_format=schema, temperature=0,
                                                  max_tokens=320, seed=0)
            choice = response["choices"][0]
            record = {"task": task, "arm": arm, "label": label, "prompt": prompt,
                      "answer": choice["message"]["content"], "finish": choice["finish_reason"],
                      "limit": 320, "usage": response["usage"],
                      "seconds": round(time.monotonic() - start, 3)}
            output.write(json.dumps(record, ensure_ascii=False) + "\n")
            output.flush()
            print(index + 1, arm, label, choice["finish_reason"], flush=True)


if __name__ == "__main__":
    main()
