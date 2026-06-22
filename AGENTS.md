# AGENTS.md — Project Starfish

> Read this first, then load **every** file in [`rules/index.md`](rules/index.md) before any task work.

## What this repo is

Local task-factory for **CDG_Starfish_Pilot_uTYAV_Coding** on the Snorkel Experts platform. Build Harbor-format **STEM research workflow** tasks — not exam questions, coding puzzles, or textbook exercises.

| Resource | Link |
|----------|------|
| Platform | https://experts.snorkel-ai.com/home |
| Slack | `#ec-starfish-coders-submissions` |
| Task skeleton | https://drive.google.com/drive/folders/0AAtHRTU4mKDyUk9PVA |

## Rules (source of truth)

All rules derive **only** from the seven platform documents in `rules/01`–`rules/07`:

```
rules/
├── index.md
├── 01-project-guidelines.md       # philosophy, difficulty, domains, quality
├── 02-step-by-step-guide.md       # build steps 1–10, checklist, failure modes
├── 03-instruction-prompt-styling.md
├── 04-setup-installation.md
├── 05-local-task-testing.md
├── 06-example-walkthrough.md      # EIS reference task
└── 07-faq.md
```

## How to work here

1. Load all `rules/01`–`07`
2. Start from a real research workflow in a supported STEM domain
3. Build under `tasks/<domain>/<subdomain>/<task-name>/`
4. Write `instruction.md` per **03** (150–250 words, absolute paths, no walkthrough)
5. Fill platform form fields in `output.md` or `tasks/.../submission-metadata.md` per **02** Step 8 (not in ZIP)
6. Oracle mean = **1.0**, NOP mean = **0.0** per **05**
7. Test GPT 5.5 and Claude Opus 4.8 per **05**
8. Zip flat-root to `tasksubmit/` per **02** Step 10
9. **Never use LLMs to generate submission content**

## Repo layout

```
Starfish/
├── AGENTS.md
├── rules/                         # rules 01–07 (only source of truth)
├── Starfish Coding Submission Guidelines.md   # duplicate of rules/01 (reference)
├── tasks/<domain>/<subdomain>/<task-name>/
├── tasksubmit/
├── templates/
│   ├── default-template/
│   └── submission-metadata-template.md
└── jobs/                          # gitignored
```

## Quick commands

```bash
# Setup (rules/04)
curl -LsSf https://astral.sh/uv/install.sh | sh
uv tool install harbor
uv tool install snorkelai-stb \
  --find-links https://snorkel-python-wheels.s3.us-west-2.amazonaws.com/stb/index.html \
  --python ">=3.12"
stb login

# Test (rules/05)
harbor run -p tasks/<domain>/<subdomain>/<task-name> -a oracle
harbor run -p tasks/<domain>/<subdomain>/<task-name> -a nop
harbor run -p <task-name>/ -a codex -m gpt-5.5 --agent-kwarg reasoning_effort=high

# Zip (rules/02 Step 10) — structure only, no submission-metadata.md
cd "tasks/<domain>/<subdomain>/<task-name>" && \
  zip -r "../../../../tasksubmit/<task-name>.zip" \
    instruction.md task.toml environment solution tests \
    -x "**/__pycache__/*" "**/*.pyc" "**/submission-metadata.md"
```

Full checklist: [`rules/02-step-by-step-guide.md`](rules/02-step-by-step-guide.md) (Submission Checklist section).

## Strict prohibitions

- LLM-generated or plagiarized task content
- Submit before Oracle = 1.0 and NOP = 0.0
- `[agent] timeout_sec` below 900
- Exam questions, toy problems, hidden requirements, trick difficulty
