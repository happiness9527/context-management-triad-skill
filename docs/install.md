# Installation

## Manual Install

1. Download or clone this repository.
2. Copy the `context-management-triad/` folder into your AI agent's local skills directory.
3. Start a new AI agent session.
4. Ask the agent to use `$context-management-triad`.

## Prompt an Agent to Install It

```text
Please install the Context Management Triad skill from this repository:
https://github.com/YOUR_NAME/context-management-triad-skill

Keep the skill folder name as context-management-triad.
After installing, show me where SKILL.md was placed.
```

Replace `YOUR_NAME` after publishing.

## Verify Installation

Ask:

```text
Use $context-management-triad to summarize this current task and list any open questions.
```

If the skill is not detected, restart the AI agent session. Some tools load local skills only at session start.
