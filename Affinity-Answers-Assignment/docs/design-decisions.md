
---

## Engineering Decisions

### Modular Architecture

Each component has a single responsibility:

- `utils.py` handles HTTP communication.
- `parser.py` extracts structured product data.
- `exporter.py` manages output generation.
- `models.py` defines the data model.
- `scraper.py` acts as the application's entry point.

This separation makes the code easier to test, debug, and maintain.

---

### Error Handling

The application validates user input before making network requests and handles common runtime failures such as:

- Empty search terms
- Network connectivity issues
- HTTP errors
- Unexpected HTML structure
- Missing product fields

Handling these cases gracefully improves reliability and provides meaningful feedback to the user.

---

### Performance Considerations

- `requests.Session()` is used to reuse HTTP connections, reducing connection overhead.
- BeautifulSoup with the `lxml` parser provides efficient HTML parsing.
- Data is parsed in a single pass through the product list.
- Exporting is performed only after all products have been collected, minimizing file I/O operations.

---

### Maintainability

The project is designed to be easily extensible. For example:

- Adding XML or Excel export would only require changes to `exporter.py`.
- Supporting another e-commerce website would primarily involve implementing a new parser while keeping the rest of the architecture unchanged.
- The `Product` data model provides a consistent interface across all modules.

---

### Assumptions

The implementation makes the following assumptions:

- The MDComputers website allows public access to search result pages.
- Product information is available in the server-rendered HTML.
- The RFAM database schema matches the official documentation.
- The CSV provided in Question 3 follows the expected column structure.

---

### Trade-offs

Some design decisions intentionally favor simplicity over additional complexity:

- BeautifulSoup is used instead of Selenium because JavaScript rendering is not required.
- JSON is selected as the primary output format due to its readability and interoperability.
- A simple command-line interface is preferred over a graphical interface to keep the solution focused on the assignment requirements.

---

### Future Improvements

Given more time, the following enhancements could be considered:

- Unit tests using `pytest`
- Retry mechanism with exponential backoff for transient network failures
- Configurable logging levels
- Asynchronous scraping for improved performance
- Docker support for reproducible execution
- GitHub Actions for automated testing and linting
- Support for additional output formats such as Excel or XML