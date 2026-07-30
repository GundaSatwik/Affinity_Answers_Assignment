
# Assumptions

This document lists the assumptions made while implementing the assignment.

## Question 1 – Python Web Scraper

- The MDComputers website allows public access to its search pages.
- Product information is available in the HTML response.
- Product images are intentionally ignored as specified in the assignment.
- Some products may not have all fields (such as brand or availability), and such cases are handled gracefully.
- The website structure remains consistent during execution.

---

## Question 2 – SQL

- The RFAM database schema matches the official documentation.
- The required tables and data are available in the public database.
- The queries are executed against the latest available version of the RFAM database.

---

## Question 3 – Shell Script

- The input URL points to a valid CSV file.
- The CSV contains the required columns for processing.
- Standard POSIX utilities (`curl`, `awk`, and `sort`) are available on the system.

---

## General

- Python 3 and the required dependencies are installed before running the solutions.
- An internet connection is available for tasks that require access to external resources.

