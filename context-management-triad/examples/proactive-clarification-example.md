# Proactive Clarification Example

## Fictional Situation

SoloCRM is a fictional lightweight CRM prototype for freelancers.

The user asks the AI to "clean up the customer import flow" but does not say whether the import should overwrite existing records or skip duplicates.

## User Request

```text
Use Context Management Triad before changing the SoloCRM import behavior.
```

## Expected Output

```markdown
I am missing one detail that affects the result: duplicate handling.

My safe default assumption is: do not overwrite existing contacts unless the user explicitly confirms it.

Please confirm:
1. Should imported contacts with the same email be skipped, merged, or overwritten?
2. Should the import produce a preview before saving changes?
```

## Notes

The clarification is narrow because duplicate handling changes data safety. The agent should not guess and silently overwrite records.
