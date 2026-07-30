# Question 1

## Objective

Extract product information from MDComputers for a given search term.

## Features

- CLI interface
- Modular architecture
- Session-based HTTP requests
- Error handling
- JSON export
- Optional CSV export

## How to Run

```bash
pip install -r requirements.txt

python scraper.py "external hard drive"

python scraper.py "external hard drive" --csv
```

## Output

The scraper exports results to the `output/` directory as JSON and, optionally, CSV.

## Design Choices

- `requests.Session` is used to reuse TCP connections.
- BeautifulSoup with the `lxml` parser is chosen because the task only requires parsing server-rendered HTML.
- Parsing, networking, and exporting are separated into dedicated modules to improve maintainability and testability.

## Limitations

- The scraper depends on the current HTML structure of the website.
- If the site's markup changes, CSS selectors may need to be updated.
