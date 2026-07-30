
---

# Design Decisions

This document explains the main design choices made while implementing the assignment.

---

## Modular Design

For Question 1, the code is divided into separate modules, each with a specific responsibility:

- `scraper.py` – Main program and entry point.
- `utils.py` – Handles HTTP requests.
- `parser.py` – Extracts product information from HTML.
- `models.py` – Defines the product data model.
- `exporter.py` – Saves the extracted data as JSON or CSV.

This structure keeps the code organized and makes it easier to understand, maintain, and extend.

---

## Error Handling

The solutions handle common errors to improve reliability, such as:

- Invalid or empty user input
- Network connection failures
- HTTP request errors
- Missing product information
- Unexpected input formats

Meaningful error messages are provided whenever possible.

---

## Output Format

JSON is used as the default output format because it is easy to read and widely supported.

CSV export is also available as an optional output for users who want to view the data in spreadsheet applications.

---

## SQL Design

The SQL queries are written with readability in mind by using proper formatting and meaningful aliases.

Each query is kept simple and focuses on solving the required problem clearly.

---

## Shell Script Design

The shell script uses only standard POSIX utilities such as `curl`, `awk`, and `sort` to ensure it can run on most Unix-like systems without additional dependencies.

Temporary files are cleaned up automatically after execution.

---

## Performance

Some simple optimizations are included:

- `requests.Session()` is used to reuse HTTP connections.
- BeautifulSoup with the `lxml` parser is used for faster HTML parsing.
- Data is processed before being written to output files to reduce unnecessary file operations.

---

## Maintainability

The project is designed so that new features can be added easily.

For example:

- New output formats can be added by updating `exporter.py`.
- Support for another website can be added by creating a new parser while reusing the existing project structure.

---

## Trade-offs

Some implementation choices were made to keep the solution simple:

- BeautifulSoup was chosen instead of Selenium because the required data is available in the HTML and JavaScript rendering is not needed.
- A command-line interface is used instead of a graphical interface since it is sufficient for the assignment.
- External dependencies are kept to a minimum.

---

## Future Improvements

With more time, the project could be improved by adding:

- Unit tests using `pytest`
- Retry logic for temporary network failures
- Logging support
- Docker support
- GitHub Actions for automated testing
- Additional export formats such as Excel or XML