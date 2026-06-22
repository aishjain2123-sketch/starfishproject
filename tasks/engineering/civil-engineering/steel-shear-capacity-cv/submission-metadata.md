# Platform submission metadata

Copy this file into each task directory as `submission-metadata.md` and fill every field before uploading to the Experts platform. Values must match `task.toml` where applicable. Write all prose in your own words — do not use LLMs.

---

## Difficulty Explanation

Why is this task hard for frontier agents **and** for humans?

The task requires the agent to correctly preprocess raw civil engineering data, identify and drop collinear variables (`r`), and train linear and random forest models. Crucially, the agent must implement a custom adapted cross-validation scheme that groups samples by unique parameter combinations (`t`, `Lsl`) instead of standard random splits, demonstrating how spatial/parameter leakage can corrupt structural engineering model performance evaluation.

---

## Solution Explanation (platform summary)

Short summary of `solution/solution_explanation.md` — approach and key insights.

Four regression models (default Random Forest, tuned Random Forest, full OLS, and log-linear OLS with interaction) are trained to predict the shear buckling capacity of steel channels. These models are evaluated using standard random 9-fold cross-validation and a custom parameter-grouped 9-fold cross-validation. The results demonstrate that Random Forest models overfit to configuration parameters under traditional random splits due to parameter leakage, but fail to extrapolate under out-of-distribution adapted splits, while the log-linear interaction model exhibits superior generalizability.

---

## Verification Explanation

Holistic overview of how tests verify correctness.

The test verification suite checks that the outputs `/app/output/results.csv` and `/app/output/report.md` are correctly generated. It validates that the CSV has the expected schema and columns, and asserts that the computed cross-validation RMSE and MAE metrics match the expected oracle metrics within a small tolerance (to allow for minor float rounding or scikit-learn version differences).

---

## Workflow

Choose one:

- [ ] Hypothesis-driven experimental
- [ ] Observational / field-study
- [ ] Theoretical research
- [ ] Systematic review / meta-analysis
- [ ] Computational modeling
- [x] Data science / ML
- [ ] Engineering design-and-test
- [ ] Comparative

**Selected:** Data science / ML

---

## Task Types

**Selected:** Benchmark and error analysis; Feature selection and engineering

---

## Domain

- [ ] Mathematics
- [ ] Physics
- [ ] Chemistry
- [ ] Biology
- [x] Engineering

**Selected:** Engineering

---

## Subdomains

Select all that apply:

- [ ] Mechanical Engineering
- [ ] Electrical Engineering
- [ ] Computer Engineering
- [x] Civil Engineering
- [ ] Chemical Engineering
- [ ] Materials Engineering
- [ ] Biomedical Engineering
- [ ] Industrial Engineering
- [ ] Aerospace Engineering
- [ ] Environmental Engineering

**Selected:** Civil Engineering

---

## Skills

Select all that apply:

- [x] Reasoning
- [ ] Processing Multi-modal Data
- [ ] Processing Time-series Data
- [x] File Interaction
- [x] Tool-use
- [x] Long-horizon
- [ ] DB Interaction (Database Interaction)

**Selected:** Reasoning; File Interaction; Tool-use; Long-horizon

---

## Tool Types

Select all that apply:

- [x] Scientific Computing Tools
- [ ] Literature Survey Tools
- [ ] Scientific APIs
- [ ] Databases
- [ ] Research Communication Tools

**Selected:** Scientific Computing Tools

---

## Number of Steps (`num_of_steps`)

**Value:** 28

---

## Additional Tags

Individual words or short phrases, semicolon-separated.

**Tags:** civil-engineering; machine-learning; cross-validation; benchmarking

---

## References (optional)

APA citations plus one sentence each on relevance. Leave blank if not needed.

**References:**
Zaker Esteghamati, M., Bean, B., Burton, H. V., & Naser, M. Z. (2025). Beyond development: Challenges in deploying machine learning models for structural engineering applications. Journal of Structural Engineering, 151(6), 04025059.
This paper provides the original structural engineering dataset for cold-formed steel shear capacity benchmarking and outlines the standard versus adapted cross-validation schemes.

---

## Time estimates (minutes)

| Field | Minutes |
|-------|---------|
| Independent domain expert to complete the task | 60 |
| Your time to build this submission (include revisions) | 360 |

---

## `task.toml` sync checklist

- [x] `[task] name` = `snorkel/steel-shear-capacity-cv`
- [x] `metadata.domain`, `subdomain`, `workflow`, `outcome_type`, `task_types`, `skills`, `tool_types`
- [x] `metadata.num_of_steps`, `difficulty`, `difficulty_explanation`
- [x] `metadata.expert_time_estimate_min`, `junior_time_estimate_min`
- [x] `metadata.tags` aligned with Additional Tags
- [x] `[verifier] timeout_sec` = 900
- [x] `[agent] timeout_sec` = 900
- [x] `[environment] allow_internet` = true
- [x] `solution/solution_explanation.md` present (≥500 words)
- [x] `solve.sh` uses `set -e` (or `set -euo pipefail`)
