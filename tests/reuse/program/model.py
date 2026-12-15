"""Stateless local predictions. This file never opens the answer key."""
import argparse
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import time

CHECKLIST = "Identify the two observations needed separately. Check the actual record against the criterion. Distinguish a missing fact from a negative result."
SHA = "6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e"


def tasks(inputs):
    string = {"type": "string"}
    for mode in ("plain", "checklist"):
        for family, question in inputs["questions"].items():
            yield "query", mode, family, question, "Write two short search strings for a local project archive to answer this question.", {"first": string, "second": string}
    for mode in ("plain", "checklist"):
        for c in inputs["choice"]:
            text = c["question"] + "\n" + "\n".join(f"[{i}] {s}" for i, s in enumerate(c["passages"], 1))
            text += "\nA. " + c["options"][0] + "\nB. " + c["options"][1]
            yield "choice", mode, c["id"] + "/" + c["order"], text, "Choose A or B. Cite exactly two different passage numbers, explain briefly and suggest a next check.", {
                "response": {"enum": ["A", "B"]},
                "evidence": {"type": "array", "items": {"enum": [1, 2, 3, 4]}, "minItems": 2, "maxItems": 2},
                "explanation": string, "next_action": string}
    for mode in ("plain", "checklist"):
        for source in ("sufficient", "missing", "ra_guard", "transfer"):
            for c in inputs[source]:
                if source == "missing" and c["id"].endswith("_b"):
                    continue
                text = c["question"] + "\n" + "\n".join(f"[{i}] {s}" for i, s in c["passages"].items())
                yield "advice", mode, source + "/" + c["id"], text, "Use only these excerpts. Can the question be settled? State what follows, cite passage numbers and propose the next check. Request any missing fact.", {
                    "answerable": {"enum": ["yes", "no"]}, "explanation": string, "next_action": string}


def load_inputs(work):
    inputs = {name: json.loads((work / "inputs" / (name + ".json")).read_text())
              for name in ("questions", "choice", "sufficient", "missing", "ra_guard")}
    inputs["transfer"] = [
        {"id": key, "question": "Does this Python interpreter meet the project's declared Python version range?",
         "passages": {"1": 'Project metadata requires Python >=3.11,<3.12.',
                      "2": text}} for key, text in (
            ("inside", "The active interpreter is Python 3.11.7."),
            ("outside", "The active interpreter is Python 3.12.0."),
            ("unknown", "The Python path is /usr/bin/python3."))]
    return inputs


def verify_model(path):
    with path.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    if digest != SHA:
        raise ValueError("Unexpected model file digest")


def make_prompt(mode, content, instruction):
    return instruction + (" " + CHECKLIST if mode == "checklist" else "") + "\n" + content


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=Path)
    parser.add_argument("dest", type=Path)
    parser.add_argument("--until", required=True)
    parser.add_argument("--tokens", type=int, choices=(160, 320), default=160)
    args = parser.parse_args()
    if os.environ.get("CUDA_VISIBLE_DEVICES") != "-1":
        parser.error("Use CPU only")
    from llama_cpp import Llama
    clock = datetime.fromisoformat(args.until.replace("Z", "+00:00"))
    if clock.tzinfo is None:
        parser.error("Include a timezone")
    deadline = clock.timestamp()
    if not 0 < deadline - time.time() <= 22 * 3600:
        parser.error("Choose a deadline in the next 22 hours")
    model = args.work / "models/qwen.gguf"
    verify_model(model)
    inputs = load_inputs(args.work)
    llm = Llama(model_path=str(model), chat_format="chatml", n_gpu_layers=0, n_ctx=2048,
                n_threads=6, n_threads_batch=6, seed=0, verbose=False)
    with args.dest.open("x") as out:
        for index, (task, mode, label, content, instruction, props) in enumerate(tasks(inputs)):
            if time.time() >= deadline:
                raise TimeoutError("Campaign deadline")
            prompt = make_prompt(mode, content, instruction)
            response_format = {"type": "json_object", "schema": {
                "type": "object", "properties": props, "required": list(props), "additionalProperties": False}}
            start = time.monotonic()
            llm.reset()
            answer = llm.create_chat_completion(messages=[{"role": "user", "content": prompt}],
                       response_format=response_format, temperature=0, max_tokens=args.tokens, seed=0)
            choice = answer["choices"][0]
            print(json.dumps(dict(task=task, mode=mode, label=label, prompt=prompt,
                  answer=choice["message"]["content"], finish=choice["finish_reason"],
                  limit=args.tokens, usage=answer["usage"], seconds=round(time.monotonic()-start, 3))), file=out, flush=True)
            print(index+1, task, mode, choice["finish_reason"], flush=True)


if __name__ == "__main__":
    main()
