# Use Cases

## New-Chat Handoff

Use when a long AI session needs to continue in a new chat.

Output should include the current goal, what changed, what is verified, what remains uncertain, and the next safe action.

## Product Manager Review

Use when a non-engineer needs to understand whether the AI's "done" claim is supported by evidence.

Output should separate claims, evidence, risks, and questions.

## Multi-Agent Continuation

Use when switching from one AI agent to another.

Output should be compact enough to paste into the next agent and specific enough to avoid repeating discovery.

## Debugging Threads

Use when debugging has produced many hypotheses and terminal outputs.

Output should record hypotheses, experiments, results, and the minimal next fix.

## Requirement Clarification

Use when a task can be interpreted in multiple ways and the choice affects behavior, data safety, or user experience.

Output should ask one to three concrete questions.
