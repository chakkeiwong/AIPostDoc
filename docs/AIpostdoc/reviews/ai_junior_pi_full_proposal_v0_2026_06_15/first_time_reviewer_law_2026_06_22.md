# First-Time Reviewer Law

Date: 2026-06-22

## The Law

```text
The reviewer knows the field, not our history.
```

The main proposal must be understandable to a smart, senior, fair, skeptical reader who is opening the
project for the first time. That reader has no obligation to know our plan IDs, file names, reset memos,
fixture codes, local proof packages, prior failures, or internal vocabulary.

## The Purpose

A proposal is not a record of what we did. It is a guided change in the reader's belief.

Internal history is useful only when it becomes a scene the reader can understand: a senior PI asks for
a candidate model from a damaged paper; an agent wants to collapse ambiguity; the system refuses to
write the model file. Internal history is not useful when it asks the reader to decode our archive.

## Operational Rules

1. No private noun appears in the main proposal until it is translated into ordinary human meaning.
2. No file path appears in the main proposal unless it is inside a clearly marked evidence drawer or
   supplement pointer.
3. No fixture code is the first name of a test. Use the human situation first; put codes in parentheses
   only where they help builders or evidence auditors.
4. No artifact is mentioned merely because it exists. State the skeptical reader question it answers.
5. Every mechanism section begins with a human scene, then states the product behavior, then gives
   implementation detail.
6. Evidence drawers must feel like rewards for curiosity, not punishment for skepticism.
7. If a detail does not help the reviewer understand, believe, feel curiosity, or make a decision, move
   it out of the main persuasive path.

## Layer Rule

The law is not a ban on implementation detail. A serious proposal needs builder evidence. The rule is
sequence:

```text
human situation -> product behavior -> reviewer belief -> builder/evidence detail
```

File names, schemas, commands, test codes, and local paths may appear only after the reader already
knows the human situation and the product behavior they prove. If they appear before that, they are
archive residue. If they appear after that, inside a builder blueprint or evidence drawer, they can be
proof.

## Failure Signs

Use these as draft blockers:

```text
first_time_reviewer_private_memory_required
archive_visible_before_argument
artifact_existence_substituted_for_reader_purpose
fixture_code_before_human_scene
file_path_as_persuasion
governance_language_where_product_language_is_needed
evidence_drawer_as_storage_room
same_artifact_repair_missing
```

## Passing Test

A first-time reviewer should be able to answer, without asking what an internal artifact means:

- What problem is being solved?
- What product is being built?
- What does it do that a prompt, skill file, reset memo, or existing tool does not automatically do?
- What is the first thing a builder would implement?
- What benchmark could make the project lose?
- What decision is requested?

If the proposal cannot pass that test, the next action is not another evidence packet. The next action is
same-proposal repair.
