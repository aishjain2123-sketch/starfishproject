# Platform upload form — field reference

**Source:** `output.md` at repo root (workflow → task type matrix). **Not included in ZIP.**

## Form order

1. **Workflow** — select first; **Task Types list updates**
2. **Domain** — filters subdomains
3. Fill remaining fields; mirror values in `task.toml` and `submission-metadata.md`

---

## Workflows → Task Types

### Computational modeling
Stability analysis; Catalyst active-site modeling; Simulation; Forecasting; Control-system identification; Inverse problem formulation; Inverse data/signal reconstruction; Parameter estimation; Graph alignment

### Hypothesis-driven experimental
Reaction mechanism elucidation; Pathway perturbation analysis; Structure–property mapping; Biomarker validation study design; Hypothesis validation

### Observational / field-study
Signal extraction from noisy detector data; Field sampling campaign design; Attribution analysis; Survey design; Profiling; Event identification and monitoring; Network deployment planning

### Theoretical research
Asymptotic limit derivation; Algorithmic complexity analysis; Proof strategy construction; Convergence analysis; Derivations; Identifiability analysis

### Systematic review / meta-analysis
Evidence synthesis; Literature survey related analysis; Standards and benchmark comparison; Hazard evidence mapping; Intervention outcome synthesis; Reviews

### Data science / ML
Classification; Anomaly detection; Predictive maintenance modeling; Benchmark and error analysis; Identifiability and uncertainty quantification; Probabilistic Modeling; Optimization operations; Feature selection and engineering; Data cleaning and processing; Ablation studies; Visualization; Statistical Analysis; Curve fitting

### Engineering design-and-test
Route optimization; Circuit design; Process parameter optimization; Failure mode and tolerance analysis; Distributed system architecture design; System design; Control loop tuning and validation experiments

### Comparative
Design tradeoffs; Cross-species mapping; Intervention prioritization; Component substitution evaluation; Scenario ranking; Site prioritization; Protocol transferability assessment; Catalyst selection; Model discrimination

---

## Domain

Mathematics; Physics; Chemistry; Biology; Engineering

## Engineering subdomains (select all that apply)

Mechanical Engineering; Electrical Engineering; Computer Engineering; Civil Engineering; Chemical Engineering; Materials Engineering; Biomedical Engineering; Industrial Engineering; Aerospace Engineering; Environmental Engineering

## Skills (select all that apply)

Reasoning; Processing Multi-modal Data; Processing Time-series Data; File Interaction; Tool-use; Long-horizon; DB Interaction (Database Interaction)

## Tool Types (select all that apply)

Scientific Computing Tools; Literature Survey Tools; Scientific APIs; Databases; Research Communication Tools

## Other fields

| Field | Notes |
|-------|--------|
| Difficulty Explanation | Why hard for agents and humans |
| Solution Explanation | Summary of `solution/solution_explanation.md` |
| Verification Explanation | Holistic test overview |
| Number of Steps | `num_of_steps`, usually ≥25 |
| Additional Tags | Semicolon-separated |
| References | Optional, APA + relevance |
| Expert time | Minutes |
| Your submission time | Minutes including revisions |

## `task.toml` sync

Copy exact platform labels into `metadata.task_types`, `metadata.workflow`, `metadata.skills`, `metadata.tool_types`.
