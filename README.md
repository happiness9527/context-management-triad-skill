# ContextLine

Languages: [English](README.md) | [中文](README.zh-CN.md)

> A Codex skill for keeping long AI work on track with compact summaries, structured memory, and timely clarification.

Long-running AI sessions often fail for a simple reason: the important context gets buried.

ContextLine keeps the throughline of a long AI session visible:

- Summarize the live context before it becomes too large or noisy.
- Store durable facts in structured memory instead of prose blobs.
- Ask narrow clarification questions before making risky assumptions.

## What It Is

ContextLine is a local skill for AI coding agents such as Codex.

It does not add a database, background service, telemetry, or external API call. It is a compact workflow skill that helps an agent preserve intent, decisions, constraints, artifacts, open questions, and next actions across long conversations.

## Who It Is For

This skill is useful for:

- Product managers coordinating long AI coding sessions
- Solo builders working across many chats
- Developers who want cleaner handoffs between agents
- Teams that need lightweight project memory without adding new infrastructure
- Anyone who wants an AI agent to ask before guessing when key context is missing

## Core Workflow

| Capability | Purpose | Typical Output |
| --- | --- | --- |
| Context Summarization | Reduce token load and preserve the current task state | Goal, current state, decisions, constraints, blockers, next action |
| Structured Memory | Make important facts easy to recall and update | Stable sections for decisions, constraints, artifacts, checks, open questions |
| Proactive Clarification | Prevent hallucinated requirements and unsafe assumptions | One to three concrete questions with a safe default assumption when possible |

## 30-Second Example

User prompt:

```text
Use ContextLine to prepare a handoff for this TutorFlow prototype.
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
Act as ContextLine.
Summarize the current task, extract structured memory, and ask only the clarification questions needed before continuing.

Conversation or project notes:
[paste content here]
```

## Installation

Clone or download this repository, then copy the `contextline/` folder into the local skills directory used by your AI agent.

For Codex-style local skills, the target is commonly:

```text
~/.codex/skills/contextline/
```

After copying, start a new agent session and ask it to use `$contextline`.

## Demo Screenshot

This public demo uses only fictional project content:

![ContextLine demo](demo/contextline-demo.svg)

## Ask an AI Agent to Install It

```text
Please install the ContextLine skill from this repository:
https://github.com/happiness9527/contextline-skill

Keep the skill folder name as contextline.
After installing, show me where SKILL.md was placed.
```

## Local Checks

Run from the repository root:

```bash
python3 contextline/scripts/doctor.py
python3 -m py_compile contextline/scripts/*.py
git diff --check
```

If you have Codex's skill creator validation script available, you can also run:

```bash
python3 /path/to/quick_validate.py contextline
```

## Examples

- [Session handoff example](contextline/examples/session-handoff-example.md)
- [Clarification example](contextline/examples/proactive-clarification-example.md)
- [Structured memory example](contextline/examples/structured-memory-example.md)

All examples use fictional projects and fictional project details.

## Documentation

- [Install guide](docs/install.md)
- [How it works](docs/how-it-works.md)
- [Use cases](docs/use-cases.md)
- [Roadmap](docs/roadmap.md)
- [GitHub publish guide](docs/github-publish-guide.md)

## What This Skill Is Not

ContextLine is not a replacement for tests, code review, user research, or product judgment.

It helps the agent manage context and uncertainty. It should still reopen source files, rerun relevant checks, and ask for confirmation when a decision depends on missing information.

## License

MIT. See [LICENSE](LICENSE).
