# Contributing

Thanks for helping improve ContextLine.

## Scope

This project is a lightweight AI agent skill for context summarization, structured memory, and proactive clarification.

Good contributions include:

- Clearer context memory templates
- Better fictional examples
- Safer clarification rules
- Documentation for installing the skill in different AI agent systems
- Improvements to local validation checks

## Before Opening a Pull Request

Run:

```bash
python3 contextline/scripts/doctor.py
python3 -m py_compile contextline/scripts/*.py
git diff --check
```

Do not include private company names, customer data, credentials, internal paths, or real project logs.
