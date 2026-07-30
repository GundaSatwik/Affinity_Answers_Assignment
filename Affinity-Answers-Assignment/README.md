# Affinity Answers Full Stack Engineer Assignment

## Overview

This repository contains my solutions for the Affinity Answers Full Stack Engineer assignment. The submission focuses on correctness, code quality, maintainability, and clear documentation.

## Repository Structure

```
Question1/
Question2/
Question3/
docs/
```

Each question folder contains code, a short `README.md` describing how to run the solution, and any outputs or supporting files.

## Technologies Used

- Python 3
- Requests (HTTP client)
- BeautifulSoup4 (HTML parsing)
- lxml (parser backend)
- SQL
- POSIX shell (for scripting)

## Running the Project

Install dependencies (recommended inside a virtual environment):

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Each question contains its own `README.md` with execution steps. For `Question1`, run the scraper/parser/exporter as described in `Question1/README.md`.

## Design Philosophy

- Modular code with clear separation of responsibilities
- Emphasis on maintainability and readability
- Defensive error handling where appropriate
- Keep dependencies minimal

## Assumptions & Design Decisions

See `docs/assumptions.md` and `docs/design-decisions.md` for details on assumptions made and rationale behind key choices.

