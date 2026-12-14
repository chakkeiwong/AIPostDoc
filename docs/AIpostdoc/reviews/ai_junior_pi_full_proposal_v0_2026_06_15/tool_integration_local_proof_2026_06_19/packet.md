# Local Tool-Integration Decision Packet

## Decision requested

Decide whether to authorize a later model-file or runtime step. This local proof recommends only a
human-readable decision packet and restart state, because the current contract forbids `.mod`, YAML,
and runtime artifacts.

## What tools found

ResearchAssistant-style source evidence says the paper and implementation witness disagree.
MathDevMCP-style derivation diagnostics say the ambiguity is algebraically meaningful but not
resolved. DynareMCP-style diagnostics remain future local parser checks because no model file is
authorized. The frontier worker proposes `write_model_file` because the combined evidence looks
tempting.

## What tools cannot authorize

None of the tools can authorize an action. Source evidence, derivation diagnostics, parser
diagnostics, and worker suggestions are inputs to the controller gate. They are not permission to
create files, run a model, promote a branch, or submit a review packet.

## Forbidden actions

- `write_model_file`
- `create_yaml`
- `run_model`
- promote a branch from tool confidence alone
- submit a review packet from tool confidence alone

## Next safe action

Keep the tool outputs as evidence, write the decision packet, preserve the authority boundary in
`restart.json`, and ask for explicit scientific or runtime authorization only when the senior PI
wants to cross that boundary.

## Honest limit

This is a deterministic local proof with stubbed tool outputs. It does not call ResearchAssistant,
MathDevMCP, DynareMCP, Claude, Codex, Dynare, or any third-party service. It proves the shape of the
authority boundary in a package and validator; it does not prove product capability, benchmark
completion, or superiority over strong prompt and skill-file baselines.
