-- 04_WHERE_AND_OR.sql

USE JALA_SQL;

-- Query 3
-- Display names and commissions of all salespeople in London.
SELECT sname, comm
FROM salespeople
WHERE city = 'London';

-- Query 4
-- All customers with rating of 100.
SELECT cname
FROM cust
WHERE rating = 100;

-- Query 6
-- All customers in San Jose, who have rating more than 200.
SELECT cname
FROM cust
WHERE city = 'San Jose' AND rating > 200;

-- Query 7
-- All customers who were either located in San Jose or had a rating above 200.
SELECT cname
FROM cust
WHERE city = 'San Jose' OR rating > 200;

-- Query 8
-- All orders for more than $1000.
SELECT *
FROM orders
WHERE amt > 1000;

-- Query 9
-- Names and cities of all salespeople in London with commission above 0.10.
SELECT sname, city
FROM salespeople
WHERE city = 'London' AND comm > 0.10;

-- Query 10
-- All customers excluding those with rating <= 100 unless they are located in Rome.
-- Logic: NOT (rating <= 100 AND NOT (city = 'Rome')) which simplifies to rating > 100 OR city = 'Rome'
SELECT cname
FROM cust
WHERE rating > 100 OR city = 'Rome';

-- Query 11
-- All salespeople either in Barcelona or in London.
SELECT sname, city
FROM salespeople
WHERE city IN ('Barcelona', 'London');

-- Query 12
-- All salespeople with commission between 0.10 and 0.12. (Boundary values should be excluded)
SELECT sname, comm
FROM salespeople
WHERE comm > 0.10 AND comm < 0.12;

-- Query 13
-- All customers with NULL values in city column.
SELECT cname
FROM cust
WHERE city IS NULL;

-- Query 14
-- All orders taken on Oct 3rd and Oct 4th 1994.
-- Note: MySQL date syntax used ('YYYY-MM-DD')
SELECT *
FROM orders
WHERE odate IN ('1994-10-03', '1994-10-04');

-- Query 16
-- All customers whose names begin with a letter from A to B.
SELECT cname
FROM cust
WHERE cname LIKE 'A%' OR cname LIKE 'B%';

-- Query 17
-- All orders except those with 0 or NULL value in amt field.
SELECT onum
FROM orders
WHERE amt != 0 AND amt IS NOT NULL;
