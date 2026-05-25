# Session Handoff Example

## Fictional Situation

TutorFlow is a fictional prototype for creating after-school lesson plans.

The user has been working with an AI agent for several turns. The agent says it updated the lesson planner, but the user needs a clean handoff before starting a new chat.

## User Request

```text
Use Context Management Triad to prepare a handoff for TutorFlow.
The AI changed the lesson planner and says it is ready, but I do not know what was verified.
```

## Expected Output

```markdown
**Context**
- Goal: Prepare a new-chat handoff for the TutorFlow lesson planner prototype.
- Current state: The previous AI claims it updated the planner flow.
- Decisions: Treat "ready" as unverified until there is run output, test output, or a screenshot.
- Constraints: Keep the handoff short enough to paste into a new chat.
- Artifacts: The relevant area is the fictional lesson planner flow.
- Open questions: What files changed? What command or browser check was run?
- Next action: Ask for verification evidence before adding features.
```

## Notes

The output separates confirmed facts from unverified claims. It does not invent file names, commands, customers, or business requirements.
