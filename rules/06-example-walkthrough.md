# 06 — Example Walkthrough (EIS)

**Scope:** Reference implementation for a strong deterministic submission.  
**Source:** Example Submission Walkthrough — electrochemical impedance spectroscopy (EIS) task.

---

## Why this example is strong

- mirrors authentic scientific workflows
- meaningful multi-step reasoning
- noisy and corrupted data
- scientific computation and optimization
- validation and interpretation
- objectively verifiable structured outputs
- deterministic evaluation

**Workflow stages:** instrument calibration → equivalent-circuit fitting → outlier rejection → holdout prediction → deterministic validation.

---

## File structure

```
tasks/<task-domain>/<task-subdomain>/<task-name>/
├── instruction.md
├── task.toml
├── solution_explanation.md
├── environment/
│   ├── Dockerfile
│   └── data/
│       ├── calibration_spectra.csv
│       ├── cell_spectra.csv
│       ├── holdout_requests.csv
│       └── circuit_model.json
├── solution/
│   ├── solve.sh
│   └── solve.py
└── tests/
    ├── test.sh
    ├── test_outputs.py
    └── expected_truth.json    # verifier-only; never in environment/
```

---

## 1. `instruction.md`

Tells agent: problem, available files, required outputs, constraints.

### Example core text

> A battery test stand collected electrochemical impedance spectra from calibration standards and five unknown aged cells.
>
> Using the data in `/app/data`, jointly calibrate the channels, correct the cell spectra, fit the equivalent-circuit parameters, reject corrupted impedance points, and predict requested holdout impedances.
>
> Write:
> - `/app/output/channel_calibration.csv`
> - `/app/output/cell_parameters.csv`
> - `/app/output/impedance_residuals.csv`
> - `/app/output/holdout_predictions.csv`
> - `/app/output/report.md`

Full instruction also specifies: required columns, calibration requirements, outlier handling, holdout prediction rules, consistency constraints, modeling assumptions.

**Strong because:** exact output paths, realistic workflow, multiple reasoning stages, methodological freedom, not "run this script."

---

## 2. Input data

| File | Purpose |
|------|---------|
| `calibration_spectra.csv` | Instrument calibration standards |
| `cell_spectra.csv` | Unknown cell measurements |
| `holdout_requests.csv` | Frequencies for prediction |
| `circuit_model.json` | Instrument and circuit definitions |

**Intentional realism:** noisy measurements, corrupted points, frequency distortions, low-quality spectra, outlier behavior.

**Stated constraints:**

- holdout predictions must come from calibrated model
- corrupted points rejected appropriately
- circuit topology cannot be modified

---

## 3. `environment/Dockerfile`

```dockerfile
FROM python:3.13-slim
RUN pip install numpy scipy
WORKDIR /app
```

Production tasks should **pin versions** (see [02-step-by-step-guide.md](02-step-by-step-guide.md)).

Must support: agent workflow, oracle, deterministic verification. Reproducible, no unstable external APIs.

---

## 4. Oracle solution

`solve.sh`:

```bash
#!/bin/bash
exec "${PYTHON:-python3}" "$(dirname "$0")/solve.py"
```

`solve.py` workflow: calibrate channels → correct spectra → fit circuit → reject corrupted points → holdout predictions → write all outputs.

**Strong oracle:** passes verification fully, realistic expert approach, not hardcoded to verifier, not the only valid approach.

---

## 5. `solution_explanation.md`

≥500 words. Covers: channel calibration, circuit inversion, robust fitting, residual screening, outlier rejection, holdout logic, nonlinear optimization — **why** multiple starting points, robust losses, calibrated frequencies for holdout, corrupted points in diagnostics but excluded from fitting.

Not a command transcript.

---

## 6. Deterministic verification

Files: `test.sh`, `test_outputs.py`, `expected_truth.json`.

`test.sh` runs: `pytest /tests/test_outputs.py`

Checks: schema, existence, numerical tolerances, holdout validation, residuals, consistency, report.

Example:

```python
assert abs(rs - expected["rs_ohm"]) <= 0.015
```

**Strong:** scientific correctness, alternative implementations OK, no brittle formatting, prevents hardcoding.

---

## 7. Structured outputs

| Output | Purpose |
|--------|---------|
| `channel_calibration.csv` | Calibration parameters |
| `cell_parameters.csv` | Fitted cell model parameters |
| `impedance_residuals.csv` | Residual diagnostics, outlier tracking |
| `holdout_predictions.csv` | Model-based predictions |
| `report.md` | Workflow summary and diagnostics |

Instruction defines: file names, columns, consistency relationships, output behavior.

---

## 8. Why this task is difficult (good difficulty)

- noisy/corrupted measurements
- nonlinear optimization
- interacting calibration parameters
- robust outlier rejection
- equivalent-circuit inversion
- workflow consistency constraints
- holdout prediction requirements
- multiple dependent stages

**NOT difficult because:** ambiguity, hidden info, unclear requirements, brittle formatting, artificial confusion.

---

## 9. Quality bar summary

Fundamentally different from: textbook exercises, toy coding, one-step calculations, generic analysis prompts, trivial outputs.

**Key takeaway:** Starfish is not about difficult questions — it is about **realistic, expert-authored scientific workflows** that test whether frontier AI can be effective scientific collaborators.

Use this example as the template when building your own task.
