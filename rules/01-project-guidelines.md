# 01 — Project Guidelines

**Scope:** Task philosophy, difficulty, domains, quality bar.  
**Source:** Expert Contributor Guidelines v1.0 (Jun 11, 2026).

---

## Purpose

Starfish tasks evaluate whether frontier AI agents can complete **realistic, expert-level STEM research workflows** in a terminal environment. Tasks are reviewed for:

- scientific authenticity
- difficulty
- clarity
- objective verifiability

**The goal is not an exam question.** Design work a scientist, engineer, or quantitative researcher might actually perform using data, tools, code, files, and reasoning.

---

## Five things before you write anything

1. **Real research work** — not homework or an exam
2. **Multiple steps** — early mistakes affect later results
3. **Clear, checkable correct answer** — not a vague open essay
4. **Genuinely hard for AI** — not confusing or poorly worded
5. **Self-contained** — everything the agent needs is inside the task

---

## Complete task package must include

- realistic research workflow
- deterministic verification (unless not objectively verifiable)
- Dockerized execution environment
- oracle/reference solution
- structured outputs and validation

You must be able to explain:

- what real research workflow it represents
- what domain expertise is required
- why it is difficult for frontier AI agents
- what files, tools, or data are needed
- what a correct final answer or output looks like
- how correctness is verified through deterministic tests

---

## Difficulty bands (frontier agent success rate)

| Band | Success rate |
|------|--------------|
| **Frontier** | ≤ 20% |
| **Advanced Plus** | 20–40% |
| **Advanced** | 40–60% |
| **Core** | 60–80% |

Difficulty must come from **real expertise and multi-step execution** — not confusion, underspecification, or arbitrary complexity.

### Avoid difficulty from

- ambiguous instructions
- missing necessary data
- hidden assumptions
- excessive boilerplate
- trick wording
- artificially obscure constraints
- overly brittle formatting requirements
- tests expecting exact phrasing instead of correct scientific results

### Good difficulty from

- long-horizon workflows with dependent steps
- cascading errors corrupting later conclusions
- realistic scientific datasets or artifacts
- specialized domain knowledge
- scientific tool use
- complex data cleaning, analysis, modeling, or interpretation
- choosing among plausible methods
- validating results against objective expectations

### Logical steps (target ≥ 25)

| Activity | ~Steps |
|----------|--------|
| Load and inspect a file | 1–2 |
| Handle data quality issues | 3–5 |
| Choose and justify method | 2–3 |
| Run analysis or computation | 3–5 |
| Validate intermediate outputs | 2–4 |
| Interpret vs domain expectations | 2–3 |
| Produce structured output files | 2–3 |
| Write summary with evidence | 2–4 |

One clean dataset + one obvious method + one output ≈ **10–12 steps max**. For 25+, need multiple files, non-obvious decisions, validation stages, and dependent reasoning chains.

---

## Domains and classification

**Supported domains:** Mathematics, Physics, Chemistry, Biology, Engineering.

**Not standalone:** Computer science. Frame data science within a STEM domain (e.g. bioinformatics → Biology).

Each task: **one primary domain**, one or more subdomains. Classify by domain, subdomain, workflow type, task type, skills, tool types, number of steps, outcome type, and difficulty.

### Workflow types

- Hypothesis-driven experimental
- Observational or field-study
- Computational modeling
- Data science / machine learning
- Engineering design-and-test
- Theoretical research
- Systematic review / meta-analysis
- Comparative

Lean into your strongest expertise. A few excellent authentic tasks beat many shallow ones.

---

## Research workflow expectations

Should take a **domain expert several hours**.

**Strong tasks require:** scientific judgment, evidence interpretation, approach selection, tradeoff analysis, reasoning under uncertainty.

**Weak tasks:** simple file transformations, pure data cleaning, converting instructions into code, straightforward predefined calculations.

---

## Task quality bar

A high-quality task is:

- drawn from real scientific research workflow
- something a domain expert might be paid to complete
- solvable with provided data, environment, tools, instructions
- difficult for frontier agents for meaningful reasons
- clear to a qualified expert
- not over-prescribed (non-expert cannot follow rote steps)
- objectively verifiable through deterministic tests
- reproducible in Docker
- robust to alternative correct solution paths
- supported by references where appropriate

---

## Two task styles

### 1. Deterministic tasks

When final output can be checked programmatically.

Examples: parameter estimates, signal reconstruction with error bounds, tolerance-based numerical files, analysis pipelines, model fitting with metrics.

→ Requires **deterministic tests**.

### 2. Open-ended but objectively verifiable

When answer involves scientific reasoning, literature analysis, hypothesis evaluation, design tradeoffs, or expert interpretation — not reducible to one number.

Examples: biomarker validation study design, protocol comparison, evidence synthesis from literature snapshots, mechanism identification, ranking interventions by predefined criteria.

→ Requires **LLM-as-judge rubric**: atomic, grounded, non-overlapping, pass/fail wherever possible.

---

## Strong task patterns

**Real Data → Analysis → Validated Output** — noisy inputs, multiple stages, tool use, objective outputs, cascading failure risk.

**Evidence → Synthesis → Decision** — reconcile multiple sources under objective constraints.

### Strong vs weak (summary)

| Area | Weak | Strong |
|------|------|--------|
| Style | Textbook / exam / coding exercise | Authentic research work |
| Reasoning | Single-step | Multi-stage + validation |
| Workflow | One action | Dependent stages |
| Tools | Minimal | Meaningful scientific tools |
| Data | Toy / clean | Noisy, incomplete, multi-source |
| Decisions | Obvious path | Plausible method choice |
| Validation | None | Check outputs and assumptions |
| Difficulty | Ambiguity / tricks | Workflow complexity |
| Verification | Subjective / brittle | Objective, tolerant of valid paths |
| Instructions | Over-prescribed | Clear goals, methodological freedom |
| Outputs | Vague | Explicit formats |
| Authenticity | Recall | Real researcher workflows |

### Weak tasks include

direct lookup, one formula, one short script, generic summarization, straightforward plotting only, little interpretation, overly narrow workflows.

---

## Final reminder

Best tasks are difficult because they require **expertise, reasoning, tool use, interpretation, validation, realistic workflows** — not because they are confusing, obscure, or adversarial.

### ⚠️ Prohibited

**Using LLMs for your submission is strictly prohibited.** Your own ideas and expertise only. LLM-generated or plagiarized work → rejection, no payment, dismissal from project and/or Snorkel collaboration.
