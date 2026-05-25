# How It Works

Context Management Triad turns long AI work into a small working state.

## 1. Context Summarization

The agent extracts only the active task state:

- Goal
- Current state
- Decisions
- Constraints
- Artifacts
- Open blockers
- Next action

This reduces context load and prevents old discussion from dominating the next step.

## 2. Structured Memory

The agent stores durable facts in sections instead of long prose.

Good memory separates:

- Confirmed decisions
- Constraints
- Hypotheses
- Unconfirmed claims
- Open questions
- Verification status

This keeps the next agent from treating guesses as facts.

## 3. Proactive Clarification

The agent asks before acting when missing information changes the outcome or risk.

Good clarification is narrow. It should not become a long interview. The agent should first search local files, logs, and existing instructions before asking.

## Design Principles

- Keep memory short.
- Mark uncertainty explicitly.
- Do not store secrets.
- Prefer source evidence over old summaries.
- Preserve the user's latest instruction over older context.
