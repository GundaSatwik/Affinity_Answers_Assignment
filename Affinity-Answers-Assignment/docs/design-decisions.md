
# Design Decisions

## Overall

The repository is organized by question to keep solutions independent and easy to navigate.

---

## Python

The scraper is split into multiple modules rather than a single script. This improves readability, testing, and maintainability.

---

## Output Format

JSON is chosen as the primary output because it is structured and machine-readable. CSV export is included as an additional convenience.

---

## SQL

Queries are written to prioritize clarity and correctness. Each query is accompanied by an explanation describing the reasoning behind the approach.

---

## Shell Script

The script relies only on standard POSIX tools to maximize portability across Unix-like systems.

