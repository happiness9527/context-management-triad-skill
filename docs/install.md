# Installation

## Manual Install

1. Download or clone this repository.
2. Copy the `contextline/` folder into your AI agent's local skills directory.
3. Start a new AI agent session.
4. Ask the agent to use `$contextline`.

## Prompt an Agent to Install It

```text
Please install the ContextLine skill from this repository:
https://github.com/happiness9527/contextline-skill

Keep the skill folder name as contextline.
After installing, show me where SKILL.md was placed.
```

## Verify Installation

Ask:

```text
Use $contextline to summarize this current task and list any open questions.
```

If the skill is not detected, restart the AI agent session. Some tools load local skills only at session start.
