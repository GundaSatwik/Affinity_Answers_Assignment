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



SELECT
    f.rfam_acc,
    f.rfam_id,
    MAX(
        ABS(
            CAST(fr.seq_end AS SIGNED) -
            CAST(fr.seq_start AS SIGNED)
        ) + 1
    ) AS max_sequence_length
FROM family f
JOIN full_region fr
    ON f.rfam_acc = fr.rfam_acc
GROUP BY
    f.rfam_acc,
    f.rfam_id
HAVING
    MAX(
        ABS(
            CAST(fr.seq_end AS SIGNED) -
            CAST(fr.seq_start AS SIGNED)
        ) + 1
    ) > 1000000
ORDER BY
    max_sequence_length DESC
LIMIT 15 OFFSET 120;