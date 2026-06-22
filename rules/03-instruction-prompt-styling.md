# 03 — Instruction Prompt Styling

**Scope:** `instruction.md` — the primary agent interface.  
**Source:** Instruction Prompt Styling (platform doc).

---

## Core philosophy

Instructions should feel like how researchers prompt terminal agents (Claude Code, Gemini CLI, Unix session).

Give the agent **what** (scientific problem + expected output) — not **how** (no step-by-step guidance, no tool hints, no methodology spoilers).

Researchers write differently — some precise, some terse. Capture that range naturally.

### #1 failure mode

An instruction that **reads like a solution**. If someone could reproduce the oracle without scientific reasoning → too prescriptive. Cut it.

### Voice

Must **not sound LLM-generated**. Avoid "GPT style": overly polished, repetitive, padded context.

---

## Seven core requirements

1. **Well-specified** — goal clear to human and agent; no ambiguous interpretation-only prompts
2. **Interesting and domain-relevant** — meaningful to scientists in that STEM field
3. **No hints, answers, or success criteria** — state what output must be; not how to produce it; not intermediate states; not annotated methods. Reads like a one-shot researcher request — not rubric, tutorial, or methods section
4. **Multi-step by nature** — ≥25 agent steps in practice; complexity from the **problem**, not listing 25 todos
5. **Absolute paths only** — e.g. `/root/data/expression_manifest.tsv`, `/app/data/...` — never `../data/`
6. **No excessive markdown** — real ask, not documentation with headers and long bullet lists
7. **Natural sounding** — write as you normally would to an LLM

---

## What belongs in instruction vs what doesn't

| Include | Do NOT include |
|---------|----------------|
| What the scientific problem is | How to solve it |
| Where input data lives | What tools or libraries to use |
| What output file should contain | What intermediate files/states look like |
| Output format and column names | Steps the agent should follow |
| Problem constraints (exclusion radii, validity rules) | Constraints hinting at solution approach |

**Stop if you write:** numbered steps, "Guidance" section, "First…", "Then…", "Finally…" — those belong in the oracle.

---

## Format guidance

- **150–250 words** for most tasks
- Heavier data tasks may run longer only if every sentence is load-bearing
- Long instruction usually means solution guidance crept in
- Markdown OK for clarity: short output-schema table, formula in code block
- **Formulas OK** when they define scoring/evaluation objective precisely — scoring function is requirement; derivation walkthrough is not

### Nuance: evaluation metrics vs verifier logic

**Allowed in instruction** (define the scientific objective): metric definitions like NRMSE, scoring formulas, output schema, problem constraints.

**Not allowed in instruction** (belong in tests/rubric): pass/fail thresholds, grading criteria, acceptance conditions, what verifier checks.

---

## Style reference

| Avoid | Prefer |
|-------|--------|
| "You are an expert bioinformatician. Your goal is to..." | "Six anonymized biopsy cohorts have missing clinical annotations..." |
| 500+ word intro with tool suggestions | <500 words: data, task, expected output |
| "First, load CSV using pandas, then normalize..." | "Expression matrices are in `/root/data/`. Write results to `/root/results/`." |
| Numbered solution steps | Clear problem statement + output spec |
| "Check for batch effects before treating signal as biological" | "At least one cohort has technical batch structure that is not the biological target" |
| Bold on exact solution values | Outputs by scientific meaning, not implementation |

---

## Golden example patterns (from platform)

### QSM / imaging (Biology)

- States scientific problem and realistic context (7T, calcification, streaking)
- Data under `/app/data/sub-1/anat/`
- Output path and format specified (ppm, nii, dimensions)
- Evaluation metrics listed as **objective definitions** — not verifier pass thresholds
- No tool suggestions, no walkthrough

### Cross-docking (Chemistry/Physics)

- Problem self-contained; input schema fully described
- Scoring formula included because no other way to specify objective
- Method implied by problem, not prescribed step-by-step
- Output: `/root/results/docked_poses.sdf`

---

## Anti-patterns

### Overprescribed walkthrough

Fails when instruction lists exact methods (train classifier, run PCA, apply batch correction, project embeddings) — that is the oracle, not the prompt.

### Over-structured markdown

Fails when `## Task Overview`, `## Your Approach`, `## Notes` turn a prompt into documentation/rubric.

---

## Common errors

- **Walkthroughs as requirements** — "First load… Then normalize… Then PCA…"
- **Hint sections** — "Guidance", "Hints", "What to look for"
- **Listing success criteria** — what passing looks like, what to verify along the way
- **Over-prescribed code structure** — function signatures, class names, module layout
- **Bold on exact values** — thresholds, constants, paths that help cheat
- **LLM voice** — polished role-play openings

---

## Audit checklist

- [ ] ≈ 150–250 words (or every extra word justified)
- [ ] All paths absolute
- [ ] No task name, no canary strings, no placeholders
- [ ] No numbered steps or "Guidance" section
- [ ] No verifier pass/fail criteria
- [ ] Reader cannot derive oracle without scientific reasoning
- [ ] Natural researcher tone
- [ ] Output paths match tests, Dockerfile, solve.sh
