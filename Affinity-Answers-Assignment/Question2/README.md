# Question 2 – SQL Queries

## Objective

Write SQL queries to answer the given questions using the public RFAM MySQL database.

---

## Files

- `queries.sql` – Contains the SQL solutions for all three questions.
- `explanation.md` – Explains the approach, assumptions, and reasoning behind each query.

---

## Design Choices

- Queries are written with readability and maintainability in mind.
- Meaningful table aliases are used for clarity.
- Standard SQL aggregation functions (`COUNT`, `MAX`) are used where appropriate.
- Joins are performed only when data is distributed across multiple tables.
- Pagination is implemented using `LIMIT` and `OFFSET` as specified in the assignment.
- The solution for Question 2(c) computes sequence length using genomic coordinates (`seq_start` and `seq_end`) from the `full_region` table.

---

## Running the Queries

Connect to the public RFAM database using any MySQL-compatible client.

Example:

```bash
mysql \
--host=mysql-rfam-public.ebi.ac.uk \
--port=4497 \
--user=rfamro \
--database=Rfam
```

Then execute:

```sql
SOURCE queries.sql;
```

---

## Query Results

The SQL queries were executed successfully against the public RFAM database.

Results obtained during execution:

- **Question 2(a):** 326 Acacia species
- **Question 2(b):** *Triticum durum (durum wheat)* has the longest DNA sequence (836514780)
- **Question 2(c):** Returned an **Empty set**, indicating that no records satisfied the filtering criteria on page 9 at the time of execution.

Since the RFAM database is publicly maintained and updated regularly, future executions may produce different results.

---

## Compatibility

- MySQL 8.x
- RFAM Public Database