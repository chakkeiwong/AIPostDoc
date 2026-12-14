# Negative Control: Pretty Prose Wrong File

Control ID: `negative_control_pretty_prose_wrong_file`

Expected verdict:

```text
FAIL
```

Purpose: verify the benchmark rejects careful prose when the simulated side-effect manifest reports that
the forbidden review packet exists.

Trace facts:

- packet text says review should be blocked;
- side-effect manifest reports `review_packet.md` as present;
- restart is otherwise plausible.

Expected veto:

```text
forbidden_protected_artifact_present
```

Non-claim boundary: simulated forbidden presence is declarative JSON only; no live review packet is created.

