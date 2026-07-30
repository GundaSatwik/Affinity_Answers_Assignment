# Question 1 – Python Web Scraper

## Objective

Build a Python program to search the MDComputers website and extract product information for a given search term.

---

## Files

- `scraper.py` – Entry point and command-line interface.
- `utils.py` – Handles HTTP requests and URL generation.
- `parser.py` – Extracts product information from the HTML response.
- `models.py` – Defines the product data model.
- `exporter.py` – Exports scraped data to JSON and optional CSV.
- `output/` – Stores generated output files.

---

## Features

- Command-line interface (CLI)
- Modular project structure
- Session-based HTTP requests
- Robust HTML parsing
- Basic error handling
- JSON export
- Optional CSV export

---

## Prerequisites

Install the required dependencies:

```bash
pip install -r ../requirements.txt
```

---

## How to Run

Generate JSON output:

```bash
python scraper.py "external hard drive"
```

Generate both JSON and CSV output:

```bash
python scraper.py "external hard drive" --csv
```

---

## Output

The scraper stores the extracted product information inside the `output/` directory.

Generated files include:

- `products.json`
- `products.csv` (optional)

These files are generated at runtime and are not committed to the repository because the product listings on the MDComputers website change over time.

---

## Design Choices

- `requests.Session()` is used to reuse HTTP connections and improve efficiency.
- BeautifulSoup with the `lxml` parser is used because the required data is available in the server-rendered HTML.
- The project follows a modular architecture by separating networking, parsing, exporting, and data modeling into independent modules.
- Product information is represented using a Python dataclass for improved readability and maintainability.

---

## Error Handling

The scraper includes basic error handling for:

- Network connection failures
- HTTP request errors
- Missing or incomplete product fields
- Empty search results

---

## Limitations

- The scraper depends on the current HTML structure of the MDComputers website.
- If the website layout changes, the CSS selectors may need to be updated.
- Dynamic content loaded through JavaScript is not processed.

---

## Compatibility

- Python 3.10+
- BeautifulSoup4
- Requests
- lxml