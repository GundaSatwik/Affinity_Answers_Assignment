/*
======================================================
Question 2(a)

How many types of Acacia plants can be found in the
taxonomy table?
======================================================
*/

SELECT COUNT(*) AS acacia_count
FROM taxonomy
WHERE species LIKE 'Acacia%';



/*
======================================================
Question 2(b)

Which type of wheat has the longest DNA sequence?
======================================================
*/

SELECT
    t.species,
    MAX(r.length) AS longest_sequence
FROM taxonomy t
JOIN rfamseq r
    ON t.ncbi_id = r.ncbi_id
WHERE t.species LIKE '%wheat%'
GROUP BY t.species
ORDER BY longest_sequence DESC
LIMIT 1;



/*
======================================================
Question 2(c)

Return page 9 (15 rows/page)

Only include families with DNA sequence length
greater than 1,000,000
======================================================
*/

SELECT
    f.rfam_acc,
    f.rfam_id,
    MAX(r.length) AS max_sequence_length
FROM family f
JOIN rfamseq r
    ON f.rfam_acc = r.rfam_acc
GROUP BY
    f.rfam_acc,
    f.rfam_id
HAVING MAX(r.length) > 1000000
ORDER BY max_sequence_length DESC
LIMIT 15 OFFSET 120;
