---
name: context-management-triad
description: "Apply a three-part context management method for long-running, multi-turn, or ambiguity-prone AI work: lightweight context summarization, structured memory, and proactive clarification. Use when Codex needs to preserve task intent across compaction or handoff, reduce token load, recover from messy conversation history, maintain project memory, ask for missing requirements before acting, or keep implementation/debugging/review work aligned over many turns."
---

# Context Management Triad

## Purpose

Use this skill to keep long tasks coherent without dragging the full conversation forward. Convert the active context into a compact working state, store durable facts in structure, and clarify gaps before guessing.

The method has three moves:

1. Context summarization: extract core dialogue information and reduce token cost.
2. Structured memory: store key information in structured form for accurate recall over long history.
3. Proactive clarification: when key information is missing, ask the user to confirm instead of hallucinating.

## Workflow

### 1. Summarize the live context

Create a brief working summary before continuing when the thread is long, noisy, or near a transition.

Capture only:

- User goal and latest requested outcome
- Current state of the work
- Decisions already made
- Constraints, preferences, and non-goals
- Files, commands, links, or artifacts that matter
- Open blockers and next concrete action

Do not include incidental chat, outdated guesses, repeated logs, private data, or secrets.

### 2. Write structured memory

Turn durable facts into a stable schema. Prefer key-value or short bullet structures over prose.

Use this schema when no project-specific memory format exists:

```markdown
## Goal
- ...

## Current State
- ...

## Decisions
- ...

## Constraints
- ...

## Artifacts
- ...

## Open Questions
- ...

## Next Actions
- ...
```

For coding tasks, include paths and verification status:

```markdown
## Files
- `path/to/file`: why it matters, current change state

## Checks
- `command`: passed/failed/not run, important output
```

Update memory when a fact becomes stale. Mark uncertainty explicitly with `Unconfirmed:` rather than storing it as fact.

### 3. Clarify proactively

Ask before acting when missing information would change the implementation, output, or safety profile.

Clarify when:

- The user goal has multiple plausible interpretations
- A required input, file, account, environment, deadline, audience, or output format is missing
- The next step could destroy or overwrite work
- The task involves secrets, credentials, money, legal/medical/financial stakes, or external communication
- Existing evidence conflicts with the user's statement

Keep clarification narrow. Ask one to three concrete questions, and include the default assumption only when it is safe to proceed after no answer.

Do not ask when the answer is discoverable from local files, command output, provided artifacts, or established project conventions. Search first.

## Operating Rules

- Preserve the user's latest instruction as the priority over older summaries.
- Treat summaries as lossy indexes, not proof. Re-open source files or logs before making risky edits.
- Store decisions and constraints separately from hypotheses.
- Prefer compact summaries over full transcript restatement.
- Never store secrets, tokens, private keys, `.env` values, or credentials in memory.
- When resuming after compaction or handoff, state the remembered goal, verify the next action, and continue.
- When debugging, record hypotheses, experiments, results, and the minimal fix.
- When implementing, record changed files and fastest relevant checks.

## Response Patterns

Use a short status block when the user asks for context, handoff, or continuation:

```markdown
**Context**
- Goal: ...
- Current state: ...
- Decisions: ...
- Constraints: ...
- Open questions: ...
- Next action: ...
```

Use a clarification block only when needed:

```markdown
I am missing one detail that affects the result: ...
My safe default assumption is: ...
Please confirm: ...
```

Use an end-of-work block for completed coding tasks:

```markdown
**Summary**
- ...

**Files Changed**
- `path/to/file`

**Verification**
- `command`: result
```

## Anti-Patterns

- Do not create a long memory document that is harder to use than the original thread.
- Do not bury open questions inside prose.
- Do not treat guesses from earlier turns as confirmed requirements.
- Do not continue a risky task just to avoid asking the user.
- Do not overwrite project conventions with generic process if the repo already has a better local pattern.
