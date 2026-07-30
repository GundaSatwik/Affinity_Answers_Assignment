# Question 2

## Overview

The SQL solutions are written to prioritize correctness, readability, and maintainability. Each query uses standard SQL constructs and is optimized for clarity while solving the required problem.

---

# Question 2(a)

## Problem

Find the number of Acacia plant species.

## Approach

The `taxonomy` table contains species names. A prefix match using `LIKE 'Acacia%'` is used to count all species belonging to the Acacia genus.

## SQL

See `queries.sql`.

## Complexity

**Time Complexity:** O(n)

where **n** is the number of rows in the `taxonomy` table.

---

# Question 2(b)

## Problem

Find the wheat species having the longest DNA sequence.

## Approach

Join the `taxonomy` and `rfamseq` tables to associate species names with their DNA sequence lengths. Aggregate the sequence lengths using `MAX()` and return the wheat species with the greatest sequence length.

## Why JOIN?

The required information is distributed across two tables:

- `taxonomy` contains species names.
- `rfamseq` contains DNA sequence information.

Joining them allows retrieval of both the species name and its corresponding sequence length.

## Complexity

The query performs a join followed by aggregation.

**Approximate Time Complexity:** O(n log n)

---

# Question 2(c)

## Problem

Return the ninth page (15 rows per page) of RNA families having the longest DNA sequence lengths greater than 1,000,000.

## Approach

Join the `family` and `full_region` tables using the common `rfam_acc` key. Calculate the maximum sequence length for each RNA family using the genomic coordinates (`seq_start` and `seq_end`). Filter families whose maximum sequence length exceeds 1,000,000, sort the results in descending order, and return the ninth page using pagination.

## Pagination

Rows per page = **15**

Page number = **9**

Offset =

```
(9 − 1) × 15 = 120
```

## Result

The query executed successfully against the RFAM public database.

At the time of execution, it returned:

```
Empty set
```

This indicates that no RNA families satisfied the filtering criteria on page 9. This is a valid SQL result rather than an execution error.

## Complexity

The query is dominated by grouping and sorting operations.

**Approximate Time Complexity:** O(n log n)