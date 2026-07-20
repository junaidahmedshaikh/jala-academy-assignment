-- 11_SELF_JOINS.sql

USE JALA_SQL;

-- Query 36
-- Find all pairs of customers having the same rating.
SELECT c1.cname AS customer1, c2.cname AS customer2, c1.rating
FROM cust c1
INNER JOIN cust c2 ON c1.rating = c2.rating
WHERE c1.cnum != c2.cnum;

-- Query 37
-- Find all pairs of customers having the same rating, each pair coming once only.
SELECT c1.cname AS customer1, c2.cname AS customer2, c1.rating
FROM cust c1
INNER JOIN cust c2 ON c1.rating = c2.rating
WHERE c1.cnum < c2.cnum;

-- Query 40
-- Find all pairs of customers served by single salesperson.
SELECT c1.cname AS customer1, c2.cname AS customer2, s.sname
FROM cust c1
INNER JOIN cust c2 ON c1.snum = c2.snum
INNER JOIN salespeople s ON c1.snum = s.snum
WHERE c1.cnum < c2.cnum;

-- Query 41
-- Produce all pairs of salespeople which are living in the same city. Exclude combinations of salespeople with themselves as well as duplicates with the order reversed.
SELECT s1.sname AS salesperson1, s2.sname AS salesperson2, s1.city
FROM salespeople s1
INNER JOIN salespeople s2 ON s1.city = s2.city
WHERE s1.snum < s2.snum;

-- Query 42
-- Produce all pairs of orders by given customer, names that customers and eliminates duplicates.
SELECT c.cname, o1.onum AS order1, o2.onum AS order2
FROM orders o1
INNER JOIN orders o2 ON o1.cnum = o2.cnum
INNER JOIN cust c ON o1.cnum = c.cnum
WHERE o1.onum < o2.onum;
