-- 07_GROUP_BY.sql

USE JALA_SQL;

-- Query 19
-- Largest order taken by each salesperson, datewise.
SELECT odate, snum, MAX(amt) AS max_amt
FROM orders
GROUP BY odate, snum
ORDER BY odate, snum;

-- Query 20
-- Largest order taken by each salesperson with order value more than $3000.
SELECT odate, snum, MAX(amt) AS max_amt
FROM orders
WHERE amt > 3000
GROUP BY odate, snum
ORDER BY odate, snum;

-- Query 24
-- Select each customer's smallest order.
SELECT cnum, MIN(amt) AS min_amt
FROM orders
GROUP BY cnum;
