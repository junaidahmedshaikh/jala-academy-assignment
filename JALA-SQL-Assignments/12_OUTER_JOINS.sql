-- 12_OUTER_JOINS.sql

USE JALA_SQL;

-- Query 89
-- We want to see salespeople matched to their customers without excluding those salesperson who were not currently assigned to any customers. (User OUTER join and UNION)
-- Explanation: MySQL does not support FULL OUTER JOIN directly, so we simulate it by combining LEFT OUTER JOIN and RIGHT OUTER JOIN with UNION.
SELECT s.snum, s.sname, c.cnum, c.cname
FROM salespeople s
LEFT OUTER JOIN cust c ON s.snum = c.snum
UNION
SELECT s.snum, s.sname, c.cnum, c.cname
FROM salespeople s
RIGHT OUTER JOIN cust c ON s.snum = c.snum;
