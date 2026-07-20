-- 10_JOINS.sql

USE JALA_SQL;

-- Query 30
-- All combinations of salespeople and customers who shared a city. (ie same city).
SELECT s.sname AS salesperson, c.cname AS customer, s.city
FROM salespeople s
INNER JOIN cust c ON s.city = c.city;

-- Query 31
-- Name of all customers matched with the salespeople serving them.
SELECT c.cname, s.sname
FROM cust c
INNER JOIN salespeople s ON c.snum = s.snum;

-- Query 32
-- List each order number followed by the name of the customer who made the order.
SELECT o.onum, c.cname
FROM orders o
INNER JOIN cust c ON o.cnum = c.cnum;

-- Query 33
-- Names of salesperson and customer for each order after the order number.
SELECT o.onum, s.sname, c.cname
FROM orders o
INNER JOIN salespeople s ON o.snum = s.snum
INNER JOIN cust c ON o.cnum = c.cnum;

-- Query 34
-- Produce all customer serviced by salespeople with a commission above 12%.
SELECT c.cname, s.sname, s.comm
FROM cust c
INNER JOIN salespeople s ON c.snum = s.snum
WHERE s.comm > 0.12;

-- Query 35
-- Calculate the amount of the salesperson's commission on each order with a rating above 100.
SELECT s.sname, o.onum, o.amt * s.comm AS commission_amount
FROM orders o
INNER JOIN salespeople s ON o.snum = s.snum
INNER JOIN cust c ON o.cnum = c.cnum
WHERE c.rating > 100;

-- Query 57
-- Check if the correct salesperson was credited with each sale.
SELECT o.onum, o.snum AS order_snum, c.cnum, c.snum AS customer_snum,
       CASE WHEN o.snum = c.snum THEN 'Correct' ELSE 'Incorrect' END AS status
FROM orders o
INNER JOIN cust c ON o.cnum = c.cnum;

-- Query 61
-- Find all salespeople who have customers in their cities who they don't service. (Method 1: JOIN)
-- Note: Method 2 is in 09_SUBQUERIES.sql (EXISTS way).
SELECT DISTINCT s.snum, s.sname, s.city
FROM salespeople s
INNER JOIN cust c ON s.city = c.city
WHERE s.snum != c.snum;

-- Query 68
-- Find all salespeople who have customers with a rating of 300. (use Join).
-- Note: EXISTS version is in 09_SUBQUERIES.sql.
SELECT DISTINCT s.snum, s.sname, s.city, s.comm
FROM salespeople s
INNER JOIN cust c ON s.snum = c.snum
WHERE c.rating = 300;

-- Query 71
-- Find salespeople with customers located in their cities (using IN).
-- Note: ANY version is in 09_SUBQUERIES.sql.
SELECT DISTINCT s.snum, s.sname, s.city
FROM salespeople s
INNER JOIN cust c ON s.city = c.city AND s.snum = c.snum;
