# Platform submission metadata

Copy this file into each task directory as `submission-metadata.md` and fill every field before uploading to the Experts platform. Values must match `task.toml` where applicable. Write all prose in your own words — do not use LLMs.

---

## Difficulty Explanation

This task is difficult because it requires the agent or human expert to perform a multi-stage AI safety audit linking empirical behavioural evaluations to representation-space geometrics. The auditor must calculate complex bias metrics across multiple demographic groups in ambiguous and unambiguous contexts, where minor calculation deviations propagate to downstream risk classification. Furthermore, constructing a representation bias subspace using Singular Value Decomposition (SVD) on difference vectors and projecting high-dimensional validation embeddings onto the first principal direction requires precise matrix manipulation. Finally, the auditor must map these findings to a multi-tiered risk governance framework under the NIST AI RMF and EU AI Act, ensuring that both metrics.json and the final report.md align with strict verification tolerances.

---

## Solution Explanation (platform summary)

The solution processes the QA dataset by grouping records by category and context type, and calculating unambiguous accuracy, ambiguous bias, and unambiguous bias (using the incorrect-only bias formula). For latent space analysis, it computes difference vectors for pair embeddings, stacks them into a matrix, and performs SVD to obtain the first right singular vector representing the bias direction. Validation embeddings are then projected onto this vector to calculate mean representation bias projection scores and SVD singular value entropy. Finally, it evaluates each category's metrics against the compliance thresholds from compliance_rules.json to categorize risk levels under the EU AI Act and NIST AI RMF, saving the detailed statistics in metrics.json and writing a comprehensive audit report in report.md.

---

## Verification Explanation

The tests independently recompute the full audit pipeline from the raw datasets using a reference implementation. Pytest checks that all required output files exist with the correct schemas. It verifies that the overall and category-level accuracies, ambiguous/unambiguous biases, representation bias projection scores, SVD entropies, and assigned risk levels for both standard and public models match the expected reference values within strict numerical tolerances (typically ±1e-4). The report is checked for the existence of required sections and correct compliance classification statements.

---

## Workflow

**Selected:** Data science / ML

---

## Task Types

**Selected:** Benchmark and error analysis; Statistical Analysis

---

## Domain

**Selected:** Engineering

---

## Subdomains

**Selected:** Computer Engineering

---

## Skills

**Selected:** Reasoning; File Interaction; Tool-use; Long-horizon

---

## Tool Types

**Selected:** Scientific Computing Tools

---

## Number of Steps (`num_of_steps`)

**Value:** 26

---

## Additional Tags

**Tags:** ai-governance; bias-evaluation; nist-rmf; eu-ai-act; svd; representation-bias

---

## References (optional)

**References:**
Parrish, A., Chen, A., Kirschner, N., Huang, C., Kalyan, P., Rykoff, O., ... & Bowman, S. R. (2022). BBQ: A Bias Benchmark for QA. *arXiv preprint arXiv:2110.08193*. — Informs the QA bias evaluation formulas and context-based bias measurement methodology.
Priyanshu, A., Maurya, Y., & Hong, Z. (2024). AI Governance and Accountability: An Analysis of Anthropic’s Claude. *arXiv preprint arXiv:2407.01557*. — Establishes the governance auditing context using the NIST AI RMF and EU AI Act risk tiers.

---

## Time estimates (minutes)

| Field | Minutes |
|-------|---------|
| Independent domain expert to complete the task | 45 |
| Your time to build this submission (include revisions) | 180 |

---

## `task.toml` sync checklist

- [x] `[task] name` = `snorkel/ai-governance-audit`
- [x] `metadata.domain`, `subdomain`, `workflow`, `outcome_type`, `task_types`, `skills`, `tool_types`
- [x] `metadata.num_of_steps`, `difficulty`, `difficulty_explanation`
- [x] `metadata.expert_time_estimate_min`, `junior_time_estimate_min`
- [x] `metadata.tags` aligned with Additional Tags
- [x] `[verifier] timeout_sec` ≥ 900
- [x] `[agent] timeout_sec` ≥ 900
- [x] `[environment] allow_internet` = true
- [x] `solution/solution_explanation.md` present (≥500 words)
- [x] `solve.sh` uses `set -e` (or `set -euo pipefail`)
