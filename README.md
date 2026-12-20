# Code Broker: AI-Powered Code Assessment

[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)
[![Python 3.14](https://img.shields.io/badge/python-3.14-blue.svg)](https://www.python.org/downloads/)
[![Google ADK](https://img.shields.io/badge/Google-ADK-4285F4?logo=google)](https://google.github.io/adk-docs/)

Code Broker is a notebook-first, multi-agent code assessment system built with Google's Agent Development Kit (ADK). It analyzes a local file, directory, or public GitHub repository, generates a code description, assesses correctness and style, and produces actionable improvement recommendations in a Markdown or HTML report.

This repository was developed for the **Agents Intensive Capstone Project**.

## What Code Broker Produces

- A code description covering purpose, architecture, components, and functionality
- A correctness assessment grounded in static-analysis and test tools
- A style and maintainability assessment
- A separate list of actionable improvements
- A percentage score for each applicable assessment dimension
- Markdown reports and browser-renderable HTML reports

## Analysis Inputs

Code Broker can accept:

- A single source file
- A local directory or project tree
- A GitHub repository URL

Repository input is cloned temporarily, analyzed, and cleaned up after the assessment.

## Multi-Agent Architecture

The primary workflow in `notebooks/code_broker_documented.ipynb` uses five specialized Gemini agents:

| Agent | Responsibility |
| --- | --- |
| Description Generator | Summarizes the target's purpose, architecture, components, and dependencies |
| Correctness Assessor | Evaluates functionality, type safety, security, Ruff findings, resource use, and tests |
| Style Assessor | Evaluates readability, maintainability, linting, unused code, documentation, and repository practices |
| Improvement Recommender | Converts the specialist findings into concrete recommendations |
| Report Generator | Synthesizes all results into a complete assessment report |

The correctness, style, and description assessments use deterministic generation settings (`temperature=0.0`, `seed=42`) and their findings are reported with evidence from the available tools.

## Deterministic Analysis Tools

The notebook workflow integrates:

- **Pylint** - Python linting and code-quality findings
- **Ruff** - Correctness and documentation-style rules
- **Bandit** - Python security findings
- **Mypy** - Static type-checking findings
- **Radon** - Cyclomatic complexity and maintainability metrics
- **Vulture** - Potentially unused code
- **Griffe** - Public API documentation coverage
- **BugsInPy** - Test execution and test-result reporting
- **Git** - Temporary repository cloning

Tool availability and applicability vary by target. When a tool is unavailable or cannot be applied, the assessment reports that condition rather than inventing a result.

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/Samir-atra/Code_Broker_dev.git
cd Code_Broker_dev
```

### 2. Create the environment

The repository requires the `agents` Conda environment:

```bash
conda activate agents
pip install -r requirements.txt
```

The pinned runtime dependencies include Google ADK, Gemini, Pylint, Bandit, Radon, Mypy, Ruff, Vulture, Griffe, and LiteLLM.

### 3. Configure API access

Copy the example environment file:

```bash
cp .env.example .env
```

Set the variables in `.env`:

```dotenv
GOOGLE_API_KEY=your_gemini_api_key_here
GITHUB_TOKEN=your_github_token_here
```

`GOOGLE_API_KEY` is required for Gemini/ADK access. `GITHUB_TOKEN` enables GitHub repository access and is required by the standalone ADK module even though it is optional in the example file's description.

### 4. Run the notebook

Start Jupyter and open the documented primary workflow:

```bash
jupyter notebook notebooks/code_broker_documented.ipynb
```

Run the notebook cells to:

1. Configure an input file, directory, or repository URL.
2. Invoke the specialist agents.
3. Generate and display the assessment report.
4. Export the report to HTML when that export step is enabled.

The repository also contains:

- `notebooks/code_broker.ipynb` - Original executable workflow
- `notebooks/code_broker_report_evaluator.ipynb` - LLM-as-a-judge report evaluation
- `notebooks/code_broker_experiments.ipynb` - Comparative model experiments

## Run the Standalone Module

The basic ADK entrypoint is `src/llm_adk_agent_module.py`:

```bash
conda activate agents
python src/llm_adk_agent_module.py
```

Update the example repository URL or call `generate_adk_response(...)` in Python to provide a different assessment prompt.

## Tests

Run the full test suite from the repository root:

```bash
conda activate agents
python -m pytest
```

Run a focused test file:

```bash
python -m pytest tests/test_evaluator_core.py -q
```

The suite contains 51 collected tests covering source loading, static-analysis tools, GitHub repository handling, agent initialization, evaluator prompts, and report metrics.

## Project Structure

```text
Code_Broker_dev/
├── src/
│   ├── llm_adk_agent_module.py
│   ├── issues_example.py
│   └── tools/
│       ├── read_files.py
│       ├── read_github_repository.py
│       ├── lint_code.py
│       ├── ruff_scan.py
│       ├── security_scan.py
│       ├── type_check.py
│       ├── complexity_metrics.py
│       └── bugsinpy_tool.py
├── notebooks/
│   ├── code_broker_documented.ipynb
│   ├── code_broker.ipynb
│   ├── code_broker_report_evaluator.ipynb
│   ├── code_broker_experiments.ipynb
│   └── reports/
├── tests/
├── Docs/
│   ├── KAGGLE_WRITEUP.md
│   ├── SUBMISSION_GUIDE.md
│   └── SUBMISSION_SUMMARY.md
├── .env.example
├── requirements.txt
├── LICENSE
└── README.md
```

## Documentation

- [Competition write-up](Docs/KAGGLE_WRITEUP.md)
- [Submission guide](Docs/SUBMISSION_GUIDE.md)
- [Submission summary](Docs/SUBMISSION_SUMMARY.md)
- [Google ADK documentation](https://google.github.io/adk-docs/)

## Demo

An overview video is available here:

- [Code Broker demo](https://youtu.be/AzqChmFs0oM)

## Author

**Samer Attrah**

- [GitHub](https://github.com/Samir-atra)
- [Kaggle](https://www.kaggle.com/samerattrah)
- [ORCID](https://orcid.org/0009-0006-8090-1256)
- [AgentBeats](https://agentbeats.dev/Samir-atra)

## License

Code Broker is licensed under the Apache License 2.0. See [LICENSE](LICENSE).

## Citation

```bibtex
@misc{attrah2026codebrokermultiagentautomated,
  title={Code Broker: A Multi-Agent System for Automated Code Quality Assessment},
  author={Samer Attrah},
  year={2026},
  eprint={2604.23088},
  archivePrefix={arXiv},
  primaryClass={cs.SE},
  url={https://arxiv.org/abs/2604.23088}
}
```
