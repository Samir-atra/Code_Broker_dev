# Copilot instructions for this repository

## Project context

This repository is the Code Broker capstone project: a notebook-first Python project for analyzing source code, generating assessment reports, and scoring the quality of those reports. The runtime code is mostly in `src/` and the primary interactive entry point is the notebook under `notebooks/`. The `research/` and `Docs/` trees contain paper/competition materials and documentation, not the core runtime.

Use the repo-specific environment before running commands:

```bash
conda activate agents
```

This is required by `.agent/rules/use-agents-env.md`. For ADK/agent-related questions, also check the Google ADK docs: https://google.github.io/adk-docs/

## Setup and environment

- Python dependency pin: `requirements.txt` includes `python==3.14.0`, `pylint`, `google-adk`, `google-genai`, and `litellm`.
- Configure local secrets in a `.env` file before using the ADK flow: `GOOGLE_API_KEY` and `GITHUB_TOKEN`.
- The README describes the repo as a multi-agent system for code analysis and report generation; the actual runtime depends on API keys and GitHub access.

## Build, test, and lint commands

There is no repo-level `Makefile`, `pyproject.toml`, or `tox.ini`; this project uses standard Python commands.

Install dependencies:

```bash
conda activate agents
pip install -r requirements.txt
```

Run the full test suite:

```bash
python -m pytest
```

Run a single test file:

```bash
python -m pytest tests/test_evaluator_core.py -q
```

Run one specific test case:

```bash
python -m pytest tests/test_evaluator_core.py -k load_source_code_single_file -q
```

Lint Python sources:

```bash
pylint src
```

For a single file:

```bash
pylint src/tools/read_files.py
```

Interactive notebook entry point:

```bash
jupyter notebook notebooks/code_broker.ipynb
```

## High-level architecture

The codebase is a small research/agent system rather than a traditional web app or library. The key flow is:

- `src/llm_adk_agent_module.py` creates the Google ADK `LlmAgent` and wires in tool functions for file reading, repository cloning, and linting.
- `src/tools/` contains the agent-facing tools:
  - `read_files.py`: read a file or directory tree and return content keyed by path.
  - `read_github_repository.py`: clone a public GitHub repo into a temp dir and return file contents.
  - `lint_code.py`: run `pylint` and convert the score to a percentage.
- `notebooks/code_broker.ipynb` is the main workflow for running code analysis and generating reports.
- `tests/test_evaluator_core.py` validates the evaluation pipeline: source loading, HTML markdown extraction, JAX-based metric calculation, and Polars summary generation.
- `analytics_data/` and `notebooks/reports/` contain generated evaluation artifacts; they are outputs, not the primary source of logic.
- `Docs/`, `research/`, and the paper assets are supporting documentation and competition material rather than the active application code.

## Key repository conventions

- Tool functions are async-capable and return dictionaries, not custom objects; the agent code expects lightweight dict payloads.
- Source reading intentionally skips noisy/generated directories such as `.git`, `__pycache__`, `.venv`, `.pytest_cache`, and binary assets.
- Code evaluation models in tests use `pydantic.BaseModel` with explicit `Field(...)` constraints and score ranges; follow that pattern when adding evaluation metadata or scoring structures.
- Secrets are environment-based (`GOOGLE_API_KEY`, `GITHUB_TOKEN`), loaded with `python-dotenv` at runtime.
- This repo mixes research artifacts and code; when changing behavior, prefer the actual runtime under `src/` and the notebook flow over the paper/research files.
- Generated report output is markdown/HTML-heavy; keep file paths and report structure stable when editing the assessment pipeline.

## When working in this repo

- Treat `src/` as the implementation surface and `tests/` as the validation surface.
- If you add agent behavior or tool integrations, keep them aligned with the ADK `FunctionTool` pattern already used in `llm_adk_agent_module.py`.
- Prefer small, repo-relevant edits: this project is not organized around a large framework or monorepo structure.
