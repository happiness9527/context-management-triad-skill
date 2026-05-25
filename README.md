# Context Management Triad

Languages: [English](README.md) | [中文](README.zh-CN.md)

> A Codex skill for keeping long AI work coherent with compact summaries, structured memory, and proactive clarification.

Long-running AI sessions often fail for a simple reason: the important context gets buried.

Context Management Triad gives an AI agent a repeatable way to keep work aligned:

- Summarize the live context before it becomes too large or noisy.
- Store durable facts in structured memory instead of prose blobs.
- Ask narrow clarification questions before making risky assumptions.

## What It Is

Context Management Triad is a local skill for AI coding agents such as Codex.

It does not add a database, background service, telemetry, or external API call. It is a compact workflow skill that helps an agent preserve intent, decisions, constraints, artifacts, open questions, and next actions across long conversations.

## Who It Is For

This skill is useful for:

- Product managers coordinating long AI coding sessions
- Solo builders working across many chats
- Developers who want cleaner handoffs between agents
- Teams that need lightweight project memory without adding new infrastructure
- Anyone who wants an AI agent to ask before guessing when key context is missing

## The Three Moves

| Move | Purpose | Typical Output |
| --- | --- | --- |
| Context Summarization | Reduce token load and preserve the current task state | Goal, current state, decisions, constraints, blockers, next action |
| Structured Memory | Make important facts easy to recall and update | Stable sections for decisions, constraints, artifacts, checks, open questions |
| Proactive Clarification | Prevent hallucinated requirements and unsafe assumptions | One to three concrete questions with a safe default assumption when possible |

## 30-Second Example

User prompt:

```text
Use Context Management Triad to prepare a handoff for this TutorFlow prototype.
The AI changed the lesson planner and says it is ready, but I am not sure what was verified.
```

Expected style:

```markdown
**Context**
- Goal: Prepare a handoff for the TutorFlow lesson planner prototype.
- Current state: The AI claims the planner was changed.
- Decisions: Treat "ready" as unverified until there is run output or a screenshot.
- Constraints: Keep the next handoff short and actionable.
- Open questions: What command was run? Was the planner tested in the browser?
- Next action: Ask for verification evidence before adding new features.
```

## Try Without Installing

Paste this into your AI coding agent:

```text
Act as Context Management Triad.
Summarize the current task, extract structured memory, and ask only the clarification questions needed before continuing.

Conversation or project notes:
[paste content here]
```

## Installation

Clone or download this repository, then copy the `context-management-triad/` folder into the local skills directory used by your AI agent.

For Codex-style local skills, the target is commonly:

```text
~/.codex/skills/context-management-triad/
```

After copying, start a new agent session and ask it to use `$context-management-triad`.

## Demo Screenshot

This public demo uses only fictional project content:

![Context Management Triad demo](demo/context-management-triad-demo.svg)

## Ask an AI Agent to Install It

```text
Please install the Context Management Triad skill from this repository:
https://github.com/happiness9527/context-management-triad-skill

Keep the skill folder name as context-management-triad.
After installing, show me where SKILL.md was placed.
```

## Local Checks

Run from the repository root:

```bash
python3 context-management-triad/scripts/doctor.py
python3 -m py_compile context-management-triad/scripts/*.py
git diff --check
```

If you have Codex's skill creator validation script available, you can also run:

```bash
python3 /path/to/quick_validate.py context-management-triad
```

## Examples

- [Session handoff example](context-management-triad/examples/session-handoff-example.md)
- [Clarification example](context-management-triad/examples/proactive-clarification-example.md)
- [Structured memory example](context-management-triad/examples/structured-memory-example.md)

All examples use fictional projects and fictional project details.

## Documentation

- [Install guide](docs/install.md)
- [How it works](docs/how-it-works.md)
- [Use cases](docs/use-cases.md)
- [Roadmap](docs/roadmap.md)
- [GitHub publish guide](docs/github-publish-guide.md)

## What This Skill Is Not

Context Management Triad is not a replacement for tests, code review, user research, or product judgment.

It helps the agent manage context and uncertainty. It should still reopen source files, rerun relevant checks, and ask for confirmation when a decision depends on missing information.

## License

MIT. See [LICENSE](LICENSE).
