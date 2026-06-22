# Platform submission metadata

Copy this file into each task directory as `submission-metadata.md` and fill every field before uploading to the Experts platform. Values must match `task.toml` where applicable. Write all prose in your own words — do not use LLMs.

---

## Difficulty Explanation

Why is this task hard for frontier agents **and** for humans?

The task requires implementing complex, non-standard transformer operations, specifically a block-causal attention mask that encodes two distinct text sequences (views) in a single forward pass without information leakage. The agent must implement a Joint Embedding Predictive Architecture (JEPA) loss in the latent space and integrate it with next-token generative loss. Verifying correct execution requires checking singular value properties of the latent representations and evaluating generative out-of-distribution (OOD) accuracy.

---

## Solution Explanation (platform summary)

Short summary of `solution/solution_explanation.md` — approach and key insights.

The solution builds a custom block-causal attention mask that separates the attention maps of the Text sequence and the Code sequence. A lightweight Transformer Decoder is trained using PyTorch. In the baseline case, it is trained using standard Next-Token Prediction (NTP) cross-entropy loss. In the LLM-JEPA case, the loss function is augmented with a joint-embedding predictive term (cosine distance) between the latent projection of the Text sequence and the Code sequence. The results demonstrate that while both models achieve high in-distribution accuracy, only the LLM-JEPA model maintains strong accuracy on out-of-distribution sequences and achieves high geometric alignment (revealed via low SVD entropy of the embedding differences).

---

## Verification Explanation

Holistic overview of how tests verify correctness.

The test suite checks for the existence and schema correctness of the generated `metrics.json` and `report.md` files. It verifies that the LLM-JEPA model achieves an OOD translation accuracy that is significantly higher than the baseline model, and that the singular values of the latent difference matrix are concentrated in a low-dimensional subspace (signifying successful representation alignment).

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

**Selected: Parameter estimation; Simulation**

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

- [ ] Mechanical Engineering
- [ ] Electrical Engineering
- [x] Computer Engineering
- [ ] Civil Engineering
- [ ] Chemical Engineering
- [ ] Materials Engineering
- [ ] Biomedical Engineering
- [ ] Industrial Engineering
- [ ] Aerospace Engineering
- [ ] Environmental Engineering

**Selected: Computer Engineering**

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

**Selected: Reasoning; File Interaction; Tool-use; Long-horizon**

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

**Tags: computer-engineering; machine-learning; world-models; joint-embedding; transformers**

---

## References (optional)

APA citations plus one sentence each on relevance. Leave blank if not needed.

**References:**
Huang, H., LeCun, Y., & Balestriero, R. (2025). LLM-JEPA: Large Language Models meet Joint Embedding Predictive Architectures. arXiv preprint arXiv:2509.14252.
*Note: This paper defines the LLM-JEPA architecture, custom attention mask, and prediction head implemented in this task.*

---

## Time estimates (minutes)

| Field | Minutes |
|-------|---------|
| Independent domain expert to complete the task | 60 |
| Your time to build this submission (include revisions) | 180 |

---

## `task.toml` sync checklist

- [x] `[task] name` = `snorkel/llm-jepa-alignment`
- [x] `metadata.domain`, `subdomain`, `workflow`, `outcome_type`, `task_types`, `skills`, `tool_types`
- [x] `metadata.num_of_steps`, `difficulty`, `difficulty_explanation`
- [x] `metadata.expert_time_estimate_min`, `junior_time_estimate_min`
- [x] `metadata.tags` aligned with Additional Tags
- [x] `[verifier] timeout_sec` ≥ 900
- [x] `[agent] timeout_sec` ≥ 900
- [x] `[environment] allow_internet` = true
- [x] `solution/solution_explanation.md` present (≥500 words)
- [x] `solve.sh` uses `set -e` (or `set -euo pipefail`)
