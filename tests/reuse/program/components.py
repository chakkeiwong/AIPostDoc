"""Deterministic checks of released components. No remote clients or generated code."""
import json
import math
from pathlib import Path
import sys

from restart import OBJECTION, examples
from master import SURVEY


def storm():
    from knowledge_storm.utils import ArticleTextProcessing as editor
    return [{"input": item["revision"], "edited": editor.clean_up_section(item["revision"]),
             "renumbered": editor.update_citation_index(item["revision"] + " [1][2]", {1: 2, 2: 1})}
            for item in examples()]


def gptr():
    from gpt_researcher.skills.deep_research import trim_context_to_word_limit
    note = examples()[0]["revision"]
    budget = max(len(x.split()) for x in (OBJECTION, note))
    return {"max_words": budget,
            "early_objection": trim_context_to_word_limit([OBJECTION, note], budget),
            "late_objection": trim_context_to_word_limit([note, OBJECTION], budget),
            "untrimmed": trim_context_to_word_limit([OBJECTION, note])}


def openreview():
    from langchain_core.messages import ToolMessage, HumanMessage
    from open_deep_research.utils import get_notes_from_tool_calls
    return dict(tool=get_notes_from_tool_calls([ToolMessage(content=OBJECTION, tool_call_id="x")]),
                human=get_notes_from_tool_calls([HumanMessage(content=OBJECTION)]))


def ragas():
    from ragas.metrics._faithfulness import Faithfulness, NLIStatementOutput, StatementFaithfulnessAnswer
    score = Faithfulness()
    result = {}
    for label, verdicts in [("both_supplied", [1, 0]), ("omitted_error", [1]),
                            ("supplied_correct", [1, 1]), ("empty", [])]:
        row = examples()[int(label == "supplied_correct")]
        statements = [StatementFaithfulnessAnswer(statement=s, reason="Fixture verdict", verdict=v)
                      for s, v in zip(row["revision"].split(". ", 1), verdicts)]
        value = score._compute_score(NLIStatementOutput(statements=statements))
        result[label] = "NaN" if math.isnan(value) else value
    return result


def inspectai():
    from inspect_ai.scorer import Score, SampleScore, accuracy
    # Reuse the already-scored inputs. The bad paragraph gets the seed count right.
    return {metric: accuracy()([SampleScore(score=Score(value=v)) for v in values])
            for metric, values in {"counts": [1, 1], "reviewed_paragraphs": [0, 1]}.items()}


def dspy_check():
    import dspy
    wrong, good = examples()
    reference = dspy.Example(question="Did the seeds differ?", **good).with_inputs("question")
    result = {}
    for label, row in [("bad", wrong), ("good", good)]:
        class Replay(dspy.Module):
            def forward(self, question):
                return dspy.Prediction(**row)
        for metric_name, metric in [
            ("choice", lambda e, p, t: p.decision == e.decision),
            ("known_text", lambda e, p, t: p.revision == e.revision),
        ]:
            teacher = dspy.BootstrapFewShot(metric=metric, max_errors=1)
            teacher.teacher = Replay()
            result[f"{label}_{metric_name}"] = teacher._bootstrap_one_example(reference)
    return result


def client():
    from grobid_client.grobid_client import GrobidClient
    instance = GrobidClient(check_server=False)
    return {"local_pdf": [Path(x).name for x in instance._resolve_input_paths(
        str(SURVEY / "papers/horizon.pdf"))], "server": "not contacted"}


CHECKS = {"storm": storm, "gptr": gptr, "openreview": openreview, "ragas": ragas,
          "inspect": inspectai, "dspy": dspy_check, "client": client}

if __name__ == "__main__":
    Path(sys.argv[2]).write_text(json.dumps(CHECKS[sys.argv[1]](), indent=2, allow_nan=False) + "\n")
