# Platform submission metadata

Copy this file into each task directory as `submission-metadata.md` and fill every field before uploading to the Experts platform. Values must match `task.toml` where applicable. Write all prose in your own words — do not use LLMs.

---

## Difficulty Explanation

Why is this task hard for frontier agents **and** for humans?

_(2–4 sentences. Focus on cascading dependencies, domain judgment, noisy data, validation — not trick wording.)_

---

## Solution Explanation (platform summary)

Short summary of `solution/solution_explanation.md` — approach and key insights.

_(3–6 sentences. Not a step-by-step command list.)_

---

## Verification Explanation

Holistic overview of how tests verify correctness.

_(2–4 sentences. Independent recomputation, tolerances, what is / is not checked.)_

---

## Workflow

Choose one:

- [ ] Hypothesis-driven experimental
- [ ] Observational / field-study
- [ ] Theoretical research
- [ ] Systematic review / meta-analysis
- [ ] Computational modeling
- [ ] Data science / ML
- [ ] Engineering design-and-test
- [ ] Comparative

**Selected:**

---

## Task Types

> **Workflow-dependent.** See `output.md` for full matrix. Copy options shown after selecting Workflow.

**Selected:**

_(fill per workflow — example for Computational modeling: Parameter estimation; Forecasting; Inverse data/signal reconstruction)_

---

## Domain

- [ ] Mathematics
- [ ] Physics
- [ ] Chemistry
- [ ] Biology
- [ ] Engineering

**Selected:**

---

## Subdomains

Select all that apply:

- [ ] Mechanical Engineering
- [ ] Electrical Engineering
- [ ] Computer Engineering
- [ ] Civil Engineering
- [ ] Chemical Engineering
- [ ] Materials Engineering
- [ ] Biomedical Engineering
- [ ] Industrial Engineering
- [ ] Aerospace Engineering
- [ ] Environmental Engineering

**Selected:**

---

## Skills

Select all that apply:

- [ ] Reasoning
- [ ] Processing Multi-modal Data
- [ ] Processing Time-series Data
- [ ] File Interaction
- [ ] Tool-use
- [ ] Long-horizon
- [ ] DB Interaction (Database Interaction)

**Selected:**

---

## Tool Types

Select all that apply:

- [ ] Scientific Computing Tools
- [ ] Literature Survey Tools
- [ ] Scientific APIs
- [ ] Databases
- [ ] Research Communication Tools

**Selected:**

---

## Number of Steps (`num_of_steps`)

**Value:**

---

## Additional Tags

Individual words or short phrases, semicolon-separated.

**Tags:**

---

## References (optional)

APA citations plus one sentence each on relevance. Leave blank if not needed.

**References:**

---

## Time estimates (minutes)

| Field | Minutes |
|-------|---------|
| Independent domain expert to complete the task | |
| Your time to build this submission (include revisions) | |

---

## `task.toml` sync checklist

- [ ] `[task] name` = `snorkel/<task-name>`
- [ ] `metadata.domain`, `subdomain`, `workflow`, `outcome_type`, `task_types`, `skills`, `tool_types`
- [ ] `metadata.num_of_steps`, `difficulty`, `difficulty_explanation`
- [ ] `metadata.expert_time_estimate_min`, `junior_time_estimate_min`
- [ ] `metadata.tags` aligned with Additional Tags
- [ ] `[verifier] timeout_sec` ≥ 900
- [ ] `[agent] timeout_sec` ≥ 900
- [ ] `[environment] allow_internet` = true
- [ ] `solution/solution_explanation.md` present (≥500 words)
- [ ] `solve.sh` uses `set -e` (or `set -euo pipefail`)
