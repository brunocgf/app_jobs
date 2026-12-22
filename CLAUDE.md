# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project status

Very early stage. `main.py` is still the PyCharm sample stub, there are no dependencies, no tests, and no lint config yet. Update this file when real structure, tooling, or commands are added.

## Goal

An AI multi-agent job search tool (see `README.md`). Planned agent responsibilities:
- Find jobs matching predefined descriptions
- Tailor an existing CV/resume to a specific job description
- Generate a cover letter from the current CV and a job description

## Agent prompts

Prompts live in `prompts/`: `shared.md` (common instructions, loaded by `main.py`), `cv_tailor.md` and `cover_letter.md` (one per subagent). The job-finder agent is on hold for now. Agent inputs go in `data/input/` (`cv/`, `job_descriptions/`) and results in `data/output/` (`tailored_cvs/`, `cover_letters/`). Their contents are git-ignored (personal data).

The prompts' constraints are product requirements, not style suggestions. Any code that generates CVs or cover letters must keep them:
- Use only facts already in the candidate's CV. Never invent experience, skills, or credentials.
- Mirror job-description terminology only where it's truthful.
- Output clean Markdown (headings and bullets, **no tables**).

## Environment and commands

- Python >= 3.13, managed with **uv** (the `.venv` was created by uv).
- Run: `uv run python main.py`
- Add a dependency: `uv add <package>` (this updates `pyproject.toml`)
