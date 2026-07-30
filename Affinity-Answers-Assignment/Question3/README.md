# Question 3 – Shell Script

## Objective

Write a POSIX-compliant shell script that downloads a CSV file and displays the following information:

- Company Name
- Location
- Founded Year

The output is sorted by the founded year.

---

## Requirements

- POSIX Shell
- `curl`
- `awk`
- `sort`

---

## How to Run

Make the script executable:

```bash
chmod +x solution.sh
```

Run the script by providing the CSV URL:

```bash
./solution.sh https://raw.githubusercontent.com/datasets/s-and-p-500-companies/refs/heads/main/data/constituents.csv
```

---

## Output

The script prints the extracted company information to the terminal.

The output depends on the contents of the CSV file provided at runtime.

---

## Design Choices

- Uses only standard POSIX shell features for portability.
- Downloads the CSV file to a temporary location before processing.
- Automatically removes temporary files after execution.
- Uses `awk` to extract the required fields.
- Uses `sort` to order the results by founded year.

---

## Error Handling

The script handles common errors such as:

- Missing input URL
- Invalid URL
- Download failure
- Invalid or empty CSV file