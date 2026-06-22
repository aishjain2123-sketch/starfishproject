# 02 — Step-by-Step Guide

**Scope:** End-to-end task build and submission workflow.  
**Source:** Step-by-Step Guide for Coding Contributors v1.0 (Jun 11, 2026).

---

## Submission types

Contributors may submit either:

1. **Deterministic coding-style** scientific tasks, or
2. **Rubric-based** scientific reasoning tasks

All move into **Harbor task format** and are evaluated for: scientific authenticity, task difficulty, workflow realism, objective verifiability.

---

## Step 1 — Start with a research workflow

Review all project guidelines and example tasks first.

**Good task ideas:** analyzing realistic datasets, validating hypotheses, running simulations, comparing methods, interpreting experimental outputs, selecting between plausible approaches, debugging workflows, validating model assumptions, integrating multiple tools/files, generating reproducible outputs.

**Ask:** Could someone do this in a research lab, engineering org, or quant environment? If no → reframe.

### Not acceptable

- simple calculations
- exam questions
- textbook exercises
- coding challenges disguised as science
- data transformation without scientific interpretation
- software-engineering tasks without scientific reasoning
- difficulty from implementation rather than research judgment

### Acceptable work resembles

Researchers, scientists, engineers, quantitative analysts, domain experts — requiring interpretation, scientific judgment, method selection, validation, evidence synthesis, hypothesis evaluation, experimental reasoning.

---

## Step 2 — Write `instruction.md`

**Most important component.**

### Must do

- state scientific objective clearly
- define all required inputs
- specify expected outputs and file paths
- require multiple reasoning stages
- leave room for methodological decisions
- avoid ambiguity
- use **absolute paths** (e.g. `/app/data/`, `/app/output/results.csv`)
- **do not** include task name in `instruction.md`
- **do not** include canary strings, placeholder text, hidden template artifacts

### Must avoid

- vague prompts
- hidden requirements
- over-prescribed workflows
- single-step tasks
- purely recall-based questions
- **verifier logic, grading criteria, acceptance thresholds, expected test conditions, or success criteria** — those belong in verifier, rubric, or tests

### Instruction style

| Avoid | Prefer |
|-------|--------|
| Step-by-step instructions | Goal-oriented instructions |
| "Step 1, Step 2, Step 3" | Realistic research framing |
| Success criteria revealing how to solve | Desired outcome, not exact process |
| Explicit implementation guidance | Open-ended problem solving |
| "upload CSV → run Python → output CSV" | Scientific objective + deliverables |

**Weak:** "Run STAR with these exact flags, then featureCounts, then these exact DESeq2 commands."  
**Strong:** "Using the provided sequencing data, perform an end-to-end differential expression workflow and generate validated analysis outputs."

See [03-instruction-prompt-styling.md](03-instruction-prompt-styling.md) for full styling rules.

---

## Step 3 — Prepare data and supporting files

**Include:** CSVs, PDFs, images, FASTA/FITS, experimental outputs, simulation files, database snapshots, structured metadata, multimodal inputs.

**All required data must:** be in the environment, be referenced clearly in instruction, support reproducible execution.

**Do NOT include:** answer keys, verifier logic, hidden solution files.

External data → approved license + references.

### Workflow diversity

Avoid repeating the same workflow pattern. Vary across: literature review, evidence gathering, experimental design, hypothesis validation, comparative analysis, research communication, data analysis, tool-assisted investigation, model selection/evaluation.

Difficulty from **reasoning and decisions**, not repetitive data processing.

### Tool types to tag

| Category | Examples |
|----------|----------|
| Scientific Computing | NumPy, SciPy, pandas, Astropy, ASE, pymatgen, RDKit, OpenMM, Cantera, Biopython, Scanpy, MDAnalysis; R tidyverse, DESeq2, Seurat, etc.; Julia LinearAlgebra, DFTK.jl, COBREXA.jl, etc. |
| Literature Survey | arXiv, PubMed, OpenAlex |
| Image Tools | scikit-image, OpenCV, SimpleITK, EBImage, JuliaImages |
| Databases | MySQL, PostgreSQL, UniProt, RCSB PDB, ChEMBL, NCBI Gene, Ensembl, ClinVar, gnomAD, GWAS Catalog, PubChem, NIST, Materials Project |
| Research Communication | Jupyter, docx, pdf, ppt, spreadsheets |

---

## Step 4 — Define execution environment

Usually **Docker**. You are responsible for:

- installing packages and dependencies
- configuring scientific tooling
- ensuring reproducibility
- ensuring oracle runs successfully
- ensuring all required files are accessible

May include: Python/R/Julia packages, CLI tools, databases, local snapshots, multimodal tooling, system dependencies.

**Avoid:** unstable external APIs, changing web resources, inaccessible dependencies.

**Pin versions:**

```dockerfile
# Bad:  pip install numpy scipy
# Good: pip install numpy==2.2.5 scipy==1.15.3
```

Oracle and verifier results must be reproducible across rebuilds.

---

## Step 5 — Write oracle solution

Must: complete workflow, produce required outputs, pass verification fully, reflect realistic expert approach.

Usually: `solve.sh` + supporting scripts / workflow automation / analysis code.

**Oracle does NOT need to be the only valid approach.**

---

## Step 6 — Write solution explanation

**Minimum: 500 words.**

Explain: data interpretation, why methodology is appropriate, preprocessing/validation, how outputs are computed, how correctness is verified, assumptions/constraints.

Focus on **reasoning and workflow logic** — not command-by-command listing.

**Avoid:** short notes, bullet-only summaries, one-paragraph explanations.

---

## Step 7 — Implement deterministic verification

Verifier checks: output files exist, well-formed outputs, schemas/columns, numerical tolerances, statistical metrics, code execution, reproducibility.

### Strong tests

- validate scientific correctness
- allow alternative valid implementations
- avoid brittle formatting
- focus on workflow success
- cannot be passed by hardcoding

### Weak tests

- file existence only
- schema/format only
- verify oracle output without independent recomputation
- passable via hardcoding

### Strong tests should

- independently recompute from raw inputs
- validate intermediate reasoning artifacts
- cross-check multiple independent signals
- detect hardcoded answers

---

## Step 8 — Complete metadata and references

Every task needs **two metadata artifacts**:

1. **`task.toml`** — Harbor / static-check fields (`[task] name`, `metadata.*`, timeouts, `allow_internet`)
2. **`output.md`** (repo root) or per-task **`submission-metadata.md`** — copy from [`templates/submission-metadata-template.md`](../templates/submission-metadata-template.md) and fill **every** platform upload field. **Not included in the ZIP.**

When you finish a task, provide all platform form fields — not only `task.toml`.

### Platform upload fields (required in `submission-metadata.md`)

| Field | Notes |
|-------|--------|
| **Difficulty Explanation** | 2–4 sentences: why hard for agents **and** humans (cascading errors, domain judgment — not trick wording) |
| **Solution Explanation** | Short summary of `solution/solution_explanation.md` (approach + key insights) |
| **Verification Explanation** | Holistic overview of how tests verify correctness (not a per-test list) |
| **Workflow** | One of: Hypothesis-driven experimental; Observational / field-study; Theoretical research; Systematic review / meta-analysis; **Computational modeling**; Data science / ML; Engineering design-and-test; Comparative — **select before Task Types** |
| **Task Types** | **Workflow-dependent** — see [`output.md`](../output.md) and [platform-form-fields.md](platform-form-fields.md). Copy exact labels after selecting workflow |
| **Domain** | Mathematics, Physics, Chemistry, Biology, or Engineering |
| **Subdomains** | All that apply from Engineering list (Mechanical, Electrical, Computer, Civil, Chemical, Materials, Biomedical, Industrial, Aerospace, Environmental) |
| **Skills** | All that apply: Reasoning; Processing Multi-modal Data; Processing Time-series Data; File Interaction; Tool-use; Long-horizon; DB Interaction |
| **Tool Types** | All that apply: Scientific Computing Tools; Literature Survey Tools; Scientific APIs; Databases; Research Communication Tools |
| **Number of Steps** | `num_of_steps` — meaningful agent actions, usually ≥25 |
| **Additional Tags** | Semicolon-separated short phrases |
| **References** | Optional — APA format + one sentence on relevance per source |
| **Expert time (minutes)** | Independent domain expert completion estimate |
| **Your submission time (minutes)** | Total build time including revisions |

Keep `task.toml` values aligned with `submission-metadata.md` (workflow, task types, skills, tool types, tags, step count, time estimates).

### `task.toml` enum values (Sequoia static checks)

| Field | Valid values |
|-------|----------------|
| `metadata.subdomain` (Engineering) | Mechanical Engineering, Electrical Engineering, Computer Engineering, Civil Engineering, Chemical Engineering, Materials Engineering, Materials Science, Biomedical Engineering, Industrial Engineering, Aerospace Engineering, Environmental Engineering |
| `metadata.workflow` | Comparative, Computational modeling, Data science / machine learning, Engineering design-and-test, Hypothesis-driven experimental, Observational or field-study, Systematic review / meta-analysis, Theoretical research |
| `metadata.outcome_type` | `deterministic` or `open-ended` |
| `metadata.difficulty` | `frontier`, `advancedplus`, or `advanced` |
| `metadata.skills` | Reasoning, Processing Multi-modal Data, Processing Time-series Data, File Interaction, Tool-use, Long-horizon, DB Interaction |
| `metadata.tool_types` | Scientific Computing Tools, Literature Survey Tools, Scientific APIs, Databases, Research Communication Tools |

`solution/solution_explanation.md` must include a **Canonical final response** section with concrete numerical oracle results (not just methodology).

References in `solution/solution_explanation.md`: **APA format**, supporting context, how each source informs task or solution.

### Sample metadata block

```
Domain: Biology
Subdomain(s): Biomedical Engineering
Workflow: Computational modeling
Task Type(s): Failure mode and tolerance analysis
Skills: Reasoning, Processing Time-series Data, File Interaction, Tool-use, Long-horizon
Tool Types: Scientific Computing Tools
Estimated Step Count: 28
Expected Expert Time: 45-75 minutes
Difficulty Explanation: Agent must reconcile discrepancies between two analysis
modalities, identify cell populations driving mismatch, validate against noisy
reference, rule out technical artifacts before concluding biological differences.
References: [APA citations with notes on what each informs]
```

---

## Step 9 — Check difficulty before submission

Evaluated using frontier AI agents locally.

**Too easy if solvable via:** direct lookup, one formula, one short script, straightforward plotting, generic summarization, undergraduate knowledge alone.

**Strong difficulty from:** multiple reasoning stages, realistic workflow, validation/interpretation, integration across files/tools, meaningful scientific decisions, noisy data, multiple stages, realistic constraints, uncertainty estimation, tool orchestration, debugging.

**Do NOT increase difficulty via:** ambiguity, missing information, hidden requirements, trick wording, artificial complexity.

> Do not make the task harder by making it confusing or underspecified.

---

## Step 10 — Submit full task package

```
tasks/<task-domain>/<task-subdomain>/<task-name>/
├── instruction.md
├── task.toml
├── environment/
│   ├── Dockerfile
│   └── data/
├── solution/
│   ├── solve.sh
│   ├── solution_explanation.md
│   └── supporting scripts
└── tests/
    ├── test.sh
    └── deterministic test files
```

**ZIP contents:** include **only** this structure:

```
instruction.md
task.toml
environment/
solution/
tests/
```

Do **not** zip `submission-metadata.md`, `output.md`, root-level `solution_explanation.md`, or any other local helper files.

Also include **`solution/solution_explanation.md`** (≥500 words, canonical final response with numeric oracle results, Step 6).

**Do NOT include:** unrelated helpers, temp notebooks, scratch scripts, `claude.md`, `generate_dataset.py`, or other generation artifacts not required for execution or evaluation.

**Folder names:** letters, numbers, dashes only — **no spaces**.

After submission: formatting checks → metadata validation → verification checks → difficulty evaluation against frontier models.

May require revision if: too easy, underspecified, ambiguous, weakly verified, unrealistic, overly brittle.

---

## Common failure modes

| Failure | Fix |
|---------|-----|
| Exam-style questions | Reframe as research workflow with data + validation |
| Too easy | Add stages, tool use, interpretation, integration |
| Brittle verification | Test science, not exact phrasing |
| Hidden requirements | Put all requirements in `instruction.md` |
| Unrealistic workflows | Mirror real lab/engineering work |

---

## Submission checklist

Before submitting, confirm:

- [ ] real research or technical workflow
- [ ] not exam-style or toy-oriented
- [ ] meaningful multi-step reasoning
- [ ] tool use or workflow execution required
- [ ] all required data and files included
- [ ] outputs objectively verifiable
- [ ] verification not overly brittle
- [ ] `submission-metadata.md` complete (all platform upload fields)
- [ ] `task.toml` metadata aligned with `submission-metadata.md`
- [ ] references included where needed
- [ ] difficulty explanation explains why agents struggle
- [ ] oracle passes verification
- [ ] execution environment reproducible

### ⚠️ Prohibited

Using LLMs for submission content — expert-authored original work only.
