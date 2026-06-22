# Project Starfish — Rule Index

**Source of truth:** The seven platform documents encoded as `rules/01` through `rules/07`. Every rule in this repo is derived **only** from those documents. On conflict, prefer the **stricter** rule.

**Platform:** https://experts.snorkel-ai.com/home  
**Project:** `CDG_Starfish_Pilot_uTYAV_Coding`  
**Slack:** `#ec-starfish-coders-submissions`  
**Task skeleton:** https://drive.google.com/drive/folders/0AAtHRTU4mKDyUk9PVA

## Load order (read all before any task work)

| # | File | Source document |
|---|------|-----------------|
| 01 | [01-project-guidelines.md](01-project-guidelines.md) | Expert Contributor Guidelines |
| 02 | [02-step-by-step-guide.md](02-step-by-step-guide.md) | Step-by-Step Guide for Coding Contributors |
| 03 | [03-instruction-prompt-styling.md](03-instruction-prompt-styling.md) | Instruction Prompt Styling |
| 04 | [04-setup-installation.md](04-setup-installation.md) | Setup & Installation |
| 05 | [05-local-task-testing.md](05-local-task-testing.md) | Local Task Testing |
| 06 | [06-example-walkthrough.md](06-example-walkthrough.md) | Example Submission Walkthrough (EIS) |
| 07 | [07-faq.md](07-faq.md) | Frequently Asked Questions |
| — | [platform-form-fields.md](platform-form-fields.md) | Platform upload form: workflow → task types, enums |

## Repo entry point

Start at [AGENTS.md](../AGENTS.md), then load every file above.

## Conflict resolution

1. Stricter rule wins.
2. Operational commands in **04**, **05**, **07** override vague summaries elsewhere.
3. **03** governs `instruction.md` voice and structure.
4. **06** is the concrete reference for file layout and component quality — use when **02** is abstract.

## Strict prohibitions (all docs)

- **Do not use LLMs to generate submission content.** Expert-authored original work only. Violations → rejection, no payment, possible dismissal.
- **Do not submit** until Oracle mean = **1.0** and NOP mean = **0.0** locally.
- **Do not reduce** `[agent] timeout_sec` below **900**.
