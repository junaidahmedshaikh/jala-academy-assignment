-- 08_AGGREGATE_FUNCTIONS.sql

USE JALA_SQL;

-- Query 18
-- Count the number of salespeople currently listing orders in the order table.
SELECT COUNT(DISTINCT snum) AS salespeople_count
FROM orders;

-- Query 22
-- Count all orders for Oct 3rd.
SELECT COUNT(*) AS order_count
FROM orders
WHERE odate = '1994-10-03';

-- Query 23
-- Count the number of different non NULL city values in customers table.
SELECT COUNT(DISTINCT city) AS city_count
FROM cust
WHERE city IS NOT NULL;

-- Query 25
-- First customer in alphabetical order whose name begins with G.
SELECT MIN(cname) AS first_g_customer
FROM cust
WHERE cname LIKE 'G%';

-- Query 47
-- Find average commission of salespeople in London.
SELECT AVG(comm) AS avg_commission
FROM salespeople
WHERE city = 'London';

-- Query 51
-- Count the customers with rating above San Jose's average.
SELECT COUNT(*) AS customer_count
FROM cust
WHERE rating > (
    SELECT AVG(rating)
    FROM cust
    WHERE city = 'San Jose'
);
