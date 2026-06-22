# **Project Starfish \- Guidelines** 

## *Expert Contributor Guidelines*

Version 1.0 (Last updated: Jun 11, 2026\)

**Platform Access** (All work will be done here)

**Visit:** [https://experts.snorkel-ai.com/home](https://experts.snorkel-ai.com/home)

**Project Name:** **CDG\_Starfish\_Pilot\_uTYAV\_Coding**

| Jump To: | [Submission Checklist](?tab=t.dou1t0g9o0ny#heading=h.knjmmfkyl6m) | [Example Submission](?tab=t.g5qcea8bdun9#heading=h.5vsnwmma7nk0) |
| :---: | :---: | :---: |
| **[FAQ](?tab=t.g39jwx8s8pc)** | **[Common Failure Modes](?tab=t.dou1t0g9o0ny#heading=h.bswu95wwnqsa)** | **[Important Reminder](#final-reminder)** |

---

# **Before Writing Your Task**

Before writing your task, read these guidelines carefully. Starfish tasks are designed to evaluate whether frontier AI agents can complete realistic, expert-level STEM research workflows in a terminal-based environment. Your task proposal and final task will be reviewed for scientific authenticity, difficulty, clarity, and objective verifiability.

The goal is not to write an exam question. The goal is to design a task that resembles meaningful work a scientist, engineer, or quantitative researcher might actually perform using data, tools, code, files, and reasoning.   
**New to Starfish? Start here \- 5 things to know before you write anything:**

1. Your task should look like **real research work**, not a homework problem or exam question  
2. It must require **multiple steps** \- where early mistakes can affect later results  
3. It must have a **clear, checkable correct answer** \- not a vague open essay  
4. It must be **genuinely hard for AI** \- not just confusing or poorly worded  
5. **Everything the agent needs** to solve it must be provided inside the task itself

*If your task passes all five, you're on the right track. Keep reading for how to build it properly.*

**All contributors on Starfish are expected to create complete task packages that include:**

* a realistic research workflow  
* deterministic verification (unless not objectively verifiable)  
* a Dockerized execution environment  
* an oracle/reference solution  
* structured outputs and validation

**You should be able to explain:**

* What real research workflow your task represents  
* What domain expertise is required  
* Why the task is difficult for frontier AI agents  
* What files, tools, or data are needed  
* What a correct final answer or output looks like  
* How correctness can be verified through deterministic tests

Defining a hard enough task is difficult. Many tasks that feel challenging to humans are still too easy for current AI agents. A good Starfish task should require a meaningful sequence of research steps, not just recall, lookup, or a single calculation.

---

## **Task Difficulty**

Starfish tasks should be difficult for current frontier agents. Tasks should target the following difficulty bands:

* **Frontier:** Current strong agents solve the task no more than 20% of the time on average across evaluated attempts.  
* **Advanced Plus:** Current strong agents solve the task more than 20% but no more than 40% of the time on average across evaluated attempts.  
* **Advanced:** Current strong agents solve the task more than 40% but no more than 60% of the time on average across evaluated attempts.  
* **Core:** Current strong agents solve the task more than 60% but no more than 80% of the time on average across evaluated attempts.

Tasks should be difficult because they require real expertise and multi-step execution, not because they are confusing, underspecified, or arbitrarily complex.

**Avoid difficulty created by:**

* Ambiguous instructions  
* Missing necessary data  
* Hidden assumptions  
* Excessive boilerplate  
* Trick wording  
* Artificially obscure constraints  
* Overly brittle formatting requirements  
* Tests that expect exact phrasing instead of correct scientific results

**Good sources of difficulty include:**

* Long-horizon workflows with many dependent steps  
* Cascading errors where early mistakes corrupt later conclusions  
* Realistic scientific datasets or artifacts  
* Specialized domain knowledge  
* Scientific tool use  
* Complex data cleaning, analysis, modeling, or interpretation

Need to choose among plausible methods

Need to validate results against objective expectations

A strong task usually requires at least 25 logical agent steps, with some later tasks expected to incorporate even longer horizons.

**WHAT COUNTS AS A LOGICAL STEP?**

Each meaningful action the agent must take counts as roughly one step. Here is how steps accumulate in a realistic task:

\- Load and inspect a file → 1-2 steps 

\- Identify and handle data quality issues → 3-5 steps 

\- Choose an appropriate method and justify it → 2-3 steps 

\- Run an analysis or computation → 3-5 steps 

\- Validate intermediate outputs → 2-4 steps 

\- Interpret results against domain expectations → 2-3 steps 

\- Produce structured output files → 2-3 steps 

\- Write a summary with supporting evidence → 2-4 steps

A task with one clean dataset, one obvious method, and one output file will rarely exceed 10-12 steps. To reach 25+, your task needs multiple files, non-obvious decisions, validation stages, and dependent reasoning chains.

---

## **Task Diversity**

Starfish covers a broad set of STEM domains and research workflows. Each task must be classified by domain, subdomain, workflow type, task type, skills, tool types, number of steps, outcome type, and difficulty.

**Supported domains include:**

* **Mathematics**  
* **Physics**  
* **Chemistry**  
* **Biology**  
* **Engineering**

Computer science is not a standalone domain for this project. Data science tasks should be framed within the relevant STEM domain, such as data science related to biology, chemistry, physics, or engineering.

Each task should belong to one primary domain and one or more subdomains. The overall project will maintain broad domain diversity, so no single domain should dominate the dataset.

**Tasks may represent workflows such as:**

* Hypothesis-driven experimental workflows  
* Observational or field-study workflows  
* Computational modeling workflows  
* Data science / machine learning workflows  
* Engineering design-and-test workflows  
* Theoretical research workflows  
* Systematic review / meta-analysis workflows  
* Comparative workflows

Lean into your strongest area of expertise. A small number of excellent, authentic, hard tasks from a domain is more valuable than many shallow or generic tasks.

---

## **Research Workflow Expectations**

Tasks should resemble realistic research workflows that would take a **domain expert several hours** to complete.

Strong tasks require:

* scientific judgment  
* interpretation of evidence  
* approach selection  
* tradeoff analysis  
* reasoning under uncertainty

Weak tasks:

* simple file transformations  
* pure data cleaning  
* converting instructions into code  
* straightforward execution of predefined calculations

---

## **Task Quality**

**A high-quality Starfish task is:**

* Drawn from a real scientific research workflow, not a toy problem or textbook exercise  
* Something a domain expert might realistically be paid to complete using a computer  
* Solvable with the provided data, environment, tools, and instructions  
* Difficult for frontier agents for meaningful reasons  
* Clear enough that a qualified expert understands what is being asked  
* Not over-prescribed such that a non-expert can follow rote steps  
* Objectively verifiable through deterministic tests  
* Reproducible in a Dockerized environment  
* Robust to alternative correct solution paths  
* Supported by references where appropriate

Tasks should ultimately produce deterministic outputs that can be validated programmatically.

---

## **Experimenting with Task Requirements**

Starfish supports two broad task styles:

### **1\. Deterministic Tasks**

* Use this when the expected final output can be checked programmatically.  
  * Examples:  
    * Compute parameter estimates from a dataset  
    * Reconstruct a signal and compare error bounds  
    * Generate a file with exact or tolerance-based numerical outputs  
    * Run an analysis pipeline and produce structured results  
    * Fit a model and verify performance metrics  
    * These tasks require deterministic tests.

### **2\. Open-Ended but Objectively Verifiable Tasks**

Use this when the task involves scientific reasoning, literature analysis, hypothesis evaluation, design tradeoffs, or expert interpretation, and the final answer cannot be fully reduced to a single numeric output.

Examples:

* Design a biomarker validation study  
* Compare protocols against objective constraints  
* Synthesize evidence from provided literature snapshots  
* Identify plausible mechanisms and rule out invalid alternatives  
* Rank candidate interventions using predefined criteria

These tasks require an objective rubric evaluated by an LLM-as-judge verifier. Rubric criteria must be atomic, grounded, non-overlapping, and pass/fail wherever possible.

---

# **What Makes a Strong Starfish Task**

Strong Starfish tasks feel like authentic research work rather than textbook exercises or exam questions. A good task should require an agent to reason through multiple stages of analysis, make methodological decisions, use tools appropriately, validate outputs, and produce objectively verifiable results.

**Strong tasks generally follow one or more of these patterns:**

| Real Data → Analysis → Validated Output |
| :---: |

The agent receives realistic inputs, performs analysis, validates intermediate results, and produces structured outputs.

Strong versions of this pattern involve:

* noisy or incomplete inputs  
* multiple reasoning stages  
* scientific or technical tool use  
* objective outputs  
* opportunities for cascading failures if early reasoning is incorrect

| Evidence → Synthesis → Decision |
| :---: |

The agent must reconcile multiple sources of information and arrive at a justified conclusion under objective constraints.

## **Strong vs Weak Starfish Tasks**

| Area | Weak Version | Strong Version |
| :---: | :---: | :---: |
| **Overall Task Style** | Feels like a textbook problem, exam question, or coding exercise | Feels like authentic research or technical work |
| **Reasoning Complexity** | Single-step or straightforward | Multi-stage reasoning with validation and interpretation |
| **Workflow Depth** | One isolated action | Realistic workflow with dependent stages |
| **Tool Use** | Minimal or unnecessary | Meaningful scientific or technical tool use |
| **Data Complexity** | Toy or perfectly clean inputs | Realistic, noisy, incomplete, or multi-source inputs |
| **Decision Making** | Obvious solution path | Requires selecting among plausible approaches |
| **Validation** | No validation required | Requires checking outputs, assumptions, or intermediate results |
| **Difficulty Source** | Ambiguity, trick wording, or obscurity | Realistic workflow complexity and scientific reasoning |
| **Verification Style** | Subjective or brittle | Objective, reproducible, and tolerant of valid alternatives |
| **Agent Freedom** | Over-prescribed instructions | Clear goals with room for methodological decisions |
| **Output Expectations** | Vague deliverables | Explicit outputs, formats |
| **Scientific Authenticity** | Generic explanation or recall | Reflects real workflows researchers or engineers perform |

---

## **Example Comparisons**

| Weak Version | Strong Version |
| ----- | ----- |
| “What is the correct formula for this problem?” | “Given the provided data, determine the appropriate analytical approach, validate the results, and produce a structured output supporting the final conclusion.” |
| “Analyze the data and report your findings.” | “Process the provided dataset, identify relevant patterns, validate the results against the stated constraints, and generate the required output files.” |
| “Write a good literature review.” | “Using the provided materials, identify the best-supported conclusion, justify it with evidence, and rule out inconsistent alternatives.” |
| “Run this script and output the answer.” | “Use the provided inputs and tools to complete the full workflow, validate intermediate outputs, and produce the final structured results.” |
| “Generate a plot from this file.” | “Analyze the provided data, determine the appropriate preprocessing and modeling approach, generate outputs, and validate whether the resulting trends satisfy the stated criteria.” |

---

**Strong Tasks Typically Include**

* multiple reasoning stages  
* realistic constraints  
* intermediate validation  
* meaningful tool use  
* objective outputs  
* opportunities for cascading failures  
* interpretation grounded in evidence  
* realistic workflows rather than isolated actions  
  ---

  **Weak Tasks Typically Include**  
* direct lookup  
* one formula  
* one short script  
* generic summarization  
* straightforward plotting only  
* little interpretation or validation  
* overly narrow workflows

| 💡For more information on testing task difficulty, please visit our [Testing](?tab=t.f0d9funcf4xi) instructions. These instructions give a comprehensive guide on how to test your solution locally and run it with the frontier models. |
| :---- |

---

# **Final Reminder** {#final-reminder}

A strong Starfish task should feel like something a researcher, engineer, scientist, or quantitative analyst might realistically be asked to complete in a real working environment.

**The best tasks are difficult because they require:**

* expertise  
* reasoning  
* tool use  
* interpretation  
* validation  
* realistic workflows

Not because they are confusing, artificially obscure, or adversarial.

| ⚠️NOTE: Using LLMs for your submission is strictly prohibited  Your submissions must be your own ideas and expertise. LLM-generated or plagiarized submissions will be Rejected with no payment and Expert will be dismissed from the project and/or Snorkel AI collaboration. |
| :---- |

