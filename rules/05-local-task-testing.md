# 05 — Local Task Testing

**Scope:** Required validation before every submission.  
**Source:** Local Task Testing (platform doc).

---

## Why local testing is required

Confirms:

- environment works correctly
- oracle passes verification
- outputs generated properly
- verification behaves as expected
- task is meaningfully challenging

A strong task should:

- pass with oracle solution
- be solvable by a qualified expert
- challenge frontier agents for **realistic** reasons

**Goal is NOT** impossible or adversarial tasks.

Good difficulty from: scientific reasoning, multi-step workflows, tool orchestration, validation, interpretation, realistic technical decisions — **not** ambiguity or artificial confusion.

---

## Step 1 — Configure API keys

```bash
export OPENAI_API_KEY="<your-portkey-api-key>"
export OPENAI_BASE_URL="https://api.portkey.ai/v1"
export ANTHROPIC_AUTH_TOKEN="<your-portkey-api-key>"
export ANTHROPIC_BASE_URL="https://api.portkey.ai/v1"
export PORTKEY_API_KEY="<portkey_api_key>"
export PORTKEY_BASE_URL="https://api.portkey.ai/v1"
```

Tip: add to `~/.bashrc` or `~/.zshrc`. May only need one provider depending on agent.

---

## Step 2 — Oracle and NOP (required)

```bash
harbor run -p tasks/<task-name> -a oracle
harbor run -p tasks/<task-name> -a nop
```

Alternative:

```bash
stb harbor run -p tasks/<task-name> -a oracle
```

`-p` must point to the **local task directory**.

### Required scores

| Agent | Mean |
|-------|------|
| **Oracle** | **1.000** |
| **NOP** | **0.000** |

Must: complete successfully, generate outputs, pass verification, receive full reward.

**Oracle running is not enough** — must score 1.0. If oracle fails → not ready.

---

## Step 3 — Frontier agent test (required before submit)

```bash
harbor run -p <task-name>/ -a <agent> -m <provider/model>
```

**`<task-name>/`** = task folder directory, **not** parent domain folder.

### Official test models

| Model | Command |
|-------|---------|
| **Claude Opus 4.8** | `harbor run -p <task-name>/ -a claude-code -m claude-opus-4.8 --ae ANTHROPIC_AUTH_TOKEN="$PORTKEY_API_KEY" --ae ANTHROPIC_BASE_URL="https://api.portkey.ai" --agent-kwarg reasoning_effort=high --agent-kwarg thinking=enabled` |
| **GPT 5.5** | `harbor run -p <task-name>/ -a codex -m gpt-5.5 --agent-kwarg reasoning_effort=high` |

### What happens

1. Launches execution environment
2. Agent attempts workflow
3. Verification runs automatically
4. Reports reward and outputs

**Agent may pass or fail — task must run with no errors.**

### Debug

```bash
harbor view jobs
```

Harbor docs: https://www.harborframework.com/docs

---

## What to expect

**Normal for strong tasks:**

- partial completion
- failed intermediate reasoning
- incorrect validation steps
- inconsistent outputs
- degraded performance on noisy data

**If agents solve easily and consistently** → add workflow complexity, realistic constraints, deeper reasoning, stronger validation.

**Do NOT increase difficulty via:** hidden requirements, ambiguity, broken environments, arbitrary complexity, brittle formatting.

---

## Agent timeout

Keep `[agent] timeout_sec` at **≥ 900**. Do not reduce below 900.
