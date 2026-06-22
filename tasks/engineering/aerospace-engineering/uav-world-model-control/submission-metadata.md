# Platform submission metadata

Copy this file into each task directory as `submission-metadata.md` and fill every field before uploading to the Experts platform. Values must match `task.toml` where applicable. Write all prose in your own words — do not use LLMs.

---

## Difficulty Explanation

Why is this task hard for frontier agents **and** for humans?

This task is challenging because it requires both advanced physical system modeling (planar quadrotor aerodynamics) and numerical control optimization (MPC) based on identified model parameters. The agent must process noisy multi-dimensional time-series data to decouple drag and thrust coefficients, reason about generalization errors under out-of-distribution (OOD) wind disturbances, and construct a multi-step trajectory planner where early control errors cascade and lead to waypoint misses.

---

## Solution Explanation (platform summary)

Short summary of `solution/solution_explanation.md` — approach and key insights.

The solution starts by loading the noisy flight trajectory datasets and using linear least squares (on acceleration estimates computed via finite differences) to fit the drag coefficients ($c_x, c_z, c_{\theta}$) and wind coupling parameters ($d_x, d_z$). Next, the PINN model (physics-informed integration) and the black-box MLP model are evaluated on the OOD validation set, showing that the PINN model has significantly lower prediction RMSE because its physical equations correctly extrapolate to extreme wind conditions. Finally, the identified PINN dynamics are utilized in a Model Predictive Control (MPC) trajectory planner optimized via `scipy.optimize.minimize` to guide the UAV sequentially through three waypoints under a dynamic wind field.

---

## Verification Explanation

Holistic overview of how tests verify correctness.

The test suite checks for the existence, structure, and schema correctness of all output files. It verifies that the predicted model RMSEs for both PINN and MLP models match the correct calculated values within a strict tolerance ($10^{-3}$). Additionally, the tests simulate the quadrotor's trajectory under the planned control inputs and verify that the quadrotor successfully passes within $0.1$ meters of each of the three targeted waypoints at steps 20, 40, and 60.

---

## Workflow

Choose one:

- [ ] Hypothesis-driven experimental
- [ ] Observational / field-study
- [ ] Theoretical research
- [ ] Systematic review / meta-analysis
- [x] Computational modeling
- [ ] Data science / ML
- [ ] Engineering design-and-test
- [ ] Comparative

**Selected: Computational modeling**

---

## Task Types

> **Workflow-dependent.** See `output.md` for full matrix. Copy options shown after selecting Workflow.

**Selected: Control-system identification; Parameter estimation; Simulation**

---

## Domain

- [ ] Mathematics
- [ ] Physics
- [ ] Chemistry
- [ ] Biology
- [x] Engineering

**Selected: Engineering**

---

## Subdomains

Select all that apply:

- [x] Mechanical Engineering
- [ ] Electrical Engineering
- [ ] Computer Engineering
- [ ] Civil Engineering
- [ ] Chemical Engineering
- [ ] Materials Engineering
- [ ] Biomedical Engineering
- [ ] Industrial Engineering
- [x] Aerospace Engineering
- [ ] Environmental Engineering

**Selected: Aerospace Engineering; Mechanical Engineering**

---

## Skills

Select all that apply:

- [x] Reasoning
- [ ] Processing Multi-modal Data
- [x] Processing Time-series Data
- [x] File Interaction
- [x] Tool-use
- [x] Long-horizon
- [ ] DB Interaction (Database Interaction)

**Selected: Reasoning; Processing Time-series Data; File Interaction; Tool-use; Long-horizon**

---

## Tool Types

Select all that apply:

- [x] Scientific Computing Tools
- [ ] Literature Survey Tools
- [ ] Scientific APIs
- [ ] Databases
- [ ] Research Communication Tools

**Selected: Scientific Computing Tools**

---

## Number of Steps (`num_of_steps`)

**Value: 28**

---

## Additional Tags

Individual words or short phrases, semicolon-separated.

**Tags: aerospace-engineering; uav-control; world-models; model-predictive-control; system-identification**

---

## References (optional)

APA citations plus one sentence each on relevance. Leave blank if not needed.

**References:**
Zidan, A. H., Pan, Y., Jiang, H., Yan, R., Ruan, W., Wu, Z., Chen, L., You, W., et al. (2026). World Models: A Comprehensive Survey of Architectures, Methodologies, Reasoning Paradigms, and Applications. IEEE Access. (ArXiv preprint arXiv:2606.00133).
*Note: This survey paper provides the categorization and theoretical framing of world models (architecture taxonomy and dynamics formulations) evaluated in this task.*

---

## Time estimates (minutes)

| Field | Minutes |
|-------|---------|
| Independent domain expert to complete the task | 60 |
| Your time to build this submission (include revisions) | 180 |

---

## `task.toml` sync checklist

- [x] `[task] name` = `snorkel/uav-world-model-control`
- [x] `metadata.domain`, `subdomain`, `workflow`, `outcome_type`, `task_types`, `skills`, `tool_types`
- [x] `metadata.num_of_steps`, `difficulty`, `difficulty_explanation`
- [x] `metadata.expert_time_estimate_min`, `junior_time_estimate_min`
- [x] `metadata.tags` aligned with Additional Tags
- [x] `[verifier] timeout_sec` ≥ 900
- [x] `[agent] timeout_sec` ≥ 900
- [x] `[environment] allow_internet` = true
- [x] `solution/solution_explanation.md` present (≥500 words)
- [x] `solve.sh` uses `set -e` (or `set -euo pipefail`)
