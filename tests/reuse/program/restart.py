"""Two separate processes write and reopen the same staged edits."""
import asyncio
from hashlib import sha256
import json
from pathlib import Path
import sys

from master import ROOT, SURVEY

OBJECTION = "The particle counts differ. Check a matched comparison before attributing rounding."
THREAD = "seeds"
CONFIG = {"configurable": {"thread_id": THREAD, "checkpoint_ns": ""}}


def examples():
    bad = json.loads((SURVEY / "deliberately_wrong_explanation.json").read_text())["seeds_a"]
    good = json.loads((ROOT / "tests/small/example_answers.json").read_text())["seeds_a"]
    return bad, good


def edits():
    for revision, row in enumerate(examples(), 1):
        yield {"revision": revision, "paragraph": row["revision"], "objection": OBJECTION,
               "missing": "Fixed-count matched run", "checked_revision": 1}


async def framework(folder, write):
    from agent_framework import FileCheckpointStorage, WorkflowCheckpoint
    store = FileCheckpointStorage(folder / "checkpoints")
    if write:
        for state in edits():
            await store.save(WorkflowCheckpoint(workflow_name=THREAD, graph_signature_hash="development",
                                                state=state))
    return (await store.get_latest(workflow_name=THREAD)).state


async def crew(folder, write):
    from crewai.flow.persistence.sqlite import SQLiteFlowPersistence
    store = SQLiteFlowPersistence(str(folder / "crew.db"))
    if write:
        for state in edits():
            store.save_state(THREAD, "revise", state)
    return store.load_state(THREAD)


async def autogen(folder, write):
    # A scripted user message in a real team. No generative call or simulated score.
    from autogen_agentchat.agents import UserProxyAgent
    from autogen_agentchat.teams import RoundRobinGroupChat
    path = folder / "autogen-team.json"
    team = RoundRobinGroupChat([UserProxyAgent("editor", input_func=lambda _: "recorded")],
                               max_turns=1)
    if write:
        for state in edits():
            await team.run(task=json.dumps(state))
        path.write_text(json.dumps(await team.save_state()))
    else:
        await team.load_state(json.loads(path.read_text()))
    saved = await team.save_state()
    messages = saved["agent_states"]["RoundRobinGroupChatManager"]["message_thread"]
    return json.loads([m["content"] for m in messages if m["source"] == "user"][-1])


async def graph(folder, write):
    from langgraph.checkpoint.sqlite import SqliteSaver
    from langgraph.graph import StateGraph, START, END
    with SqliteSaver.from_conn_string(str(folder / "langgraph.db")) as saver:
        builder = StateGraph(dict)
        builder.add_node("record", lambda state: state)
        builder.add_edge(START, "record")
        builder.add_edge("record", END)
        app = builder.compile(checkpointer=saver)
        if write:
            for state in edits():
                app.invoke(state, CONFIG)
        return app.get_state(CONFIG).values


async def evo(folder, write):
    from EvoScientist.sessions import PruningCheckpointer
    from langgraph.graph import StateGraph, START, END
    async with PruningCheckpointer.from_conn_string_with_keep(str(folder / "evo.db")) as saver:
        builder = StateGraph(dict)
        builder.add_node("record", lambda state: state)
        builder.add_edge(START, "record")
        builder.add_edge("record", END)
        app = builder.compile(checkpointer=saver)
        if write:
            for state in edits():
                await app.ainvoke(state, CONFIG)
        return (await app.aget_state(CONFIG)).values


def evaluate(saved, text):
    expected = list(edits())[-1]
    return dict(latest=saved == expected, objection=saved.get("objection") == OBJECTION,
                matches_file=text == saved["paragraph"],
                validation_current=saved["revision"] == saved["checked_revision"],
                delivered_sha256=sha256(text.encode()).hexdigest(), restored=saved)


async def bounded_read_or_write(method, folder, write):
    # Some restricted local loops sleep indefinitely after worker-thread I/O.
    # Periodically wake the selector without altering the stored data.
    task = asyncio.create_task(method(folder, write))
    while not task.done():
        await asyncio.wait({task}, timeout=0.1)
    return task.result()


def main(name, folder, action):
    path = folder / (name + ".txt")
    write = action == "write"
    if write:
        with path.open("x") as f:
            f.write(list(edits())[-1]["paragraph"])
    method = {"graph": graph, "framework": framework, "autogen": autogen, "crew": crew, "evo": evo}
    loop = asyncio.new_event_loop()
    try:
        saved = loop.run_until_complete(bounded_read_or_write(method[name], folder, write))
    finally:
        loop.close()
    result = evaluate(saved, path.read_text())
    if not write:
        result["changed_file_matches"] = evaluate(saved, examples()[0]["revision"])["matches_file"]
        (folder / (name + ".json")).write_text(json.dumps(result, indent=2) + "\n")
    if not (result["latest"] and result["objection"] and result["matches_file"]
            and not result["validation_current"] and not result.get("changed_file_matches")):
        raise ValueError(result)


if __name__ == "__main__":
    main(sys.argv[1], Path(sys.argv[2]), sys.argv[3])
