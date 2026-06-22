# 04 — Setup & Installation

**Scope:** Local toolchain before any task work.  
**Source:** Setup & Installation (platform doc).

---

## Prerequisites

- **Docker** installed and running
- **uv** package manager
- **Python 3.12 or 3.13** (required by Harbor)

---

## Install commands

### 1. Install uv

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2. Install Harbor

```bash
uv tool install harbor
```

Python 3.12 and 3.13 supported.

### 3. Install stb (Snorkel CLI)

```bash
uv tool install snorkelai-stb \
  --find-links https://snorkel-python-wheels.s3.us-west-2.amazonaws.com/stb/index.html \
  --python ">=3.12"
```

Restart terminal if `stb` not found.

### 4. Verify

```bash
stb --version
stb --help
```

### 5. Authenticate

```bash
stb login
```

Opens Experts platform → Generate Key → paste into terminal.

### 6. Configure API keys (Portkey)

**Same Portkey key** used for all exports below:

```bash
export OPENAI_API_KEY="<your-portkey-api-key>"
export OPENAI_BASE_URL="https://api.portkey.ai/v1"

export ANTHROPIC_AUTH_TOKEN="<your-portkey-api-key>"
export ANTHROPIC_BASE_URL="https://api.portkey.ai/v1"

export PORTKEY_API_KEY="<portkey_api_key>"
export PORTKEY_BASE_URL="https://api.portkey.ai/v1"
```

Refresh if exhausted or expired:

```bash
stb keys refresh
stb keys show
```

---

## Platform references

- **Experts platform:** https://experts.snorkel-ai.com/home
- **Project:** `CDG_Starfish_Pilot_uTYAV_Coding`
- **Task skeleton:** https://drive.google.com/drive/folders/0AAtHRTU4mKDyUk9PVA
- **Slack:** `#ec-starfish-coders-submissions`
