# Platform submission form — dQ/dV SOH estimation

> **Task Types depend on Workflow.** On the platform, select **Workflow** first — the Task Types checklist updates. For this task use the values below.

---

## Difficulty Explanation

This task chains several electrochemical analysis steps where an early mistake corrupts every downstream result. Agents and human analysts must first recognize and reject corrupted charge half-cycles from a shared cycler channel before smoothing noisy Q–V data and differentiating to dQ/dV. Peak assignment depends on aligning detected features to a chemistry-specific reference library within voltage tolerance, then separating loss-of-lithium-inventory from active-material loss using coupled metrics that only make sense after QC and peak tracking succeed. Holdout cells require extrapolating end-of-test state-of-health from early-life training data only, which adds prognostic judgment on top of feature engineering. Each stage uses domain knowledge about battery fade physics, not a single formula or script.

---

## Solution Explanation

The solution treats incremental capacity curves as the primary diagnostic signal. Corrupted cycles are filtered using physical voltage bounds, capacity-reset signatures, monotonicity checks, and minimum point counts. Accepted charge segments are smoothed with Savitzky–Golay filtering, differentiated to dQ/dV, and peaks are matched to reference labels G1–G3 and N1 within a fixed tolerance. Peak areas and heights support loss-of-active-material estimates by comparing early versus late cycles, while capacity fade across accepted cycles supports loss-of-lithium-inventory. Mean state-of-health is derived from final accepted capacity relative to rated capacity. For holdout cells, a simple linear fade model is fit from training cells using cycles 1–15 and evaluated at cycle 25. The key insight is that scientifically meaningful SOH metrics require consistent peak alignment and strict QC before any differentiation or extrapolation.

---

## Verification Explanation

Tests independently recompute the full analysis pipeline from the raw data using a reference implementation separate from the agent solution. Pytest checks that all required CSV and report files exist with the correct schemas, that QC rejects the expected corrupted cycles, and that SOH metrics, peak voltages, peak areas, and holdout predictions match the reference within numerical tolerances (typically ±0.5% on SOH-related fields and ±0.02 V on peak voltages). The report is checked only for presence of degradation-related content, not exact wording. This verifies scientific correctness and reproducibility without requiring a single implementation path.

---

## Workflow

**Select:** Computational modeling

---

## Task Types

**Select after choosing Workflow above.** For **Engineering + Computational modeling**, pick:

**Failure mode and tolerance analysis**

_(Other options you may see for Engineering workflows — only select what fits your task: Route optimization; Circuit design; Process parameter optimization; Distributed system architecture design; System design; Control loop tuning and validation experiments.)_

---

## Domain

**Select:** Engineering

---

## Subdomains

**Select:** Materials Engineering

---

## Skills

**Select all:**
- Reasoning
- Processing Time-series Data
- File Interaction
- Tool-use
- Long-horizon

---

## Tool Types

**Select:** Scientific Computing Tools

---

## Number of Steps

**28**

---

## Additional Tags

```
battery; dqdv; incremental-capacity; state-of-health; lithium-ion; degradation-diagnostics; peak-alignment; quality-control
```

---

## References (optional)

Dubarry, M., Truchot, C., & Liaw, B. Y. (2009). Synthesize battery degradation modes via a diagnostic and prognostic model. *Journal of Power Sources*, *194*(1), 541–549. — Frames incremental capacity / dQ/dV interpretation and LLI versus LAM degradation modes used in the task.

Anseán, D., González, M., Viera, J. C., Álvarez Antón, J. C., & Díaz García, B. (2016). Online state-of-health estimation on a lithium iron phosphate battery pack based on a sliding-window approach. *IEEE Transactions on Vehicular Technology*, *65*(6), 4130–4138. — Informs SOH feature extraction from staging peaks in incremental capacity analysis.

Birkl, C. R., Roberts, M. R., McTurk, E., Bruce, P. G., & Howey, D. A. (2017). Degradation diagnostics for lithium ion cells. *Journal of Power Sources*, *341*, 373–386. — Supports QC rules and peak-tracking methodology reflected in the verifier design.

---

## Expert time (minutes)

**60**

---

## Your submission time (minutes)

**360** _(adjust to your actual total)_
