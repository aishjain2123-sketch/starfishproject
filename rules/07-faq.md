# 07 — FAQ

**Scope:** Troubleshooting AutoEval, Harbor, auth, submission status, limits.  
**Source:** Frequently Asked Questions (platform doc).

---

## AutoEval & evaluation

### Build status: FAILED — check first

Open **Coder Editor** (not just Review tab). Common errors:

- Oracle failure
- Docker build failure
- missing files
- incorrect paths
- dependency issues
- broken tests

### No useful feedback in Review tab

Failed **before** human review. Locally: run task, confirm Oracle = 1.0, NOP = 0.0, check Coder Editor logs.

### Oracle passes locally but AutoEval fails

Confirm Oracle **mean = 1.0** (not just runs). Confirm NOP **mean = 0.0**.

Then check: missing data in zip, wrong output folders, Docker differences, dependency issues, path mismatches.

### Returned as BASIC difficulty

Frontier agents solve too much too consistently — even partial test failures may still be too easy.

Fix with: realistic research complexity, validation stages, competing methods, interpretation.

**Do NOT:** hidden requirements or brittle tests.

### AutoEval wants examples revealing answer logic

Do not blindly add examples exposing hardest reasoning step. Explain why they leak logic; request human/engineering review.

### Timeout failures

1. Confirm clean local run
2. Check slow installs, hanging tests, infinite loops, large downloads, long Docker builds
3. If local clean and repeated timeouts → share **task ID** + **Build ID**

### Repeated infrastructure errors

Collect: task ID, submission ID, Build ID, exact error. S3 timeouts, CodeBuild failures, Modal sandbox errors, stale Harbor extraction → may need engineering review.

---

## Harbor & ZIP issues

### Harbor could not discover task

ZIP packaged incorrectly. On unzip, Harbor must immediately see:

```
instruction.md
task.toml
environment/
solution/
tests/
```

No unexpected wrapper folder.

### Still can't discover after repackaging

If structure is correct and previously worked → share task ID, submission UID, OS, prior Build ID.

### Static checks pass, Harbor fails

Static checks validate structure/metadata. Harbor extracts zip and discovers task — packaging path issues can pass static but fail Harbor.

---

## Local validation

### Run Oracle

```bash
stb harbor run -p tasks/<task-name> -a oracle
# or
harbor run -p tasks/<task-name> -a oracle
```

`-p` → local task directory.

### Required scores

| Agent | Mean |
|-------|------|
| Oracle | **1.0** |
| NOP | **0.0** |

### Oracle runs — is that enough?

**No.** Must score **1.0**. Otherwise fix setup, outputs, or tests.

### Why validate locally?

Catches Dockerfile problems, missing `/app/data`, incorrect paths, broken tests, wrong output locations, Oracle failures before AutoEval.

---

## Authentication & local setup

### Gemini API key?

Yes for Gemini CLI. Without Gemini → validate with Oracle and GPT.

### Gemini auth errors

Check `GEMINI_API_KEY` inside container, or `/root/.gemini/settings.json` mounted correctly.

### 401 with fresh keys

Keys may exist on host but not in container. Echo env vars inside container; confirm auth files present.

---

## Submission status & reviews

- Dashboard may lag — share **submission ID** in `#ec-starfish-coders-submissions` for status
- Pending = automated eval, human review, or payout processing
- Payouts only after acceptance
- Resubmitted with no new feedback → may still be in queue; share submission ID

---

## Limits & configuration

| Limit | Value |
|-------|-------|
| Daily submissions | **10 tasks/day** |
| Revisions | Count toward daily limit |
| Max in Needs Revision | **5 tasks** |
| `[agent] timeout_sec` | **≥ 900** — do not reduce below |
