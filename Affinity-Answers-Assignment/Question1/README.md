# Question 1 – Python Web Scraper

## Objective

Build a Python program to search the MDComputers website and extract product information for a given search term.

---

## Features

- Command-line interface (CLI)
- Modular project structure
- Session-based HTTP requests
- Basic error handling
- JSON export
- Optional CSV export

---

## How to Run

Install the required dependencies:

```bash
pip install -r ../requirements.txt
```

Run the scraper:

```bash
python scraper.py "external hard drive"
```

Generate both JSON and CSV output:

```bash
python scraper.py "external hard drive" --csv
```

---

## Output

The scraper saves the extracted product information in the `output/` directory.

Output files are not included in this repository because the product listings on the website may change over time. They can be generated again by running the scraper.

---

## Design Choices

- `requests.Session()` is used to reuse HTTP connections and improve efficiency.
- BeautifulSoup with the `lxml` parser is used because the required data is available in the server-rendered HTML.
- The code is divided into separate modules for networking, parsing, exporting, and data modeling to improve readability and maintainability.

---

## Limitations

- The scraper depends on the current HTML structure of the MDComputers website.
- If the website structure changes, the parsing logic may need to be updated.