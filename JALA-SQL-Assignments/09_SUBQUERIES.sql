-- 09_SUBQUERIES.sql

USE JALA_SQL;

-- Query 15
-- All customers serviced by Peel or Motika.
SELECT cname
FROM cust
WHERE snum IN (
    SELECT snum
    FROM salespeople
    WHERE sname IN ('Peel', 'Motika')
);

-- Query 21
-- Which day had the highest total amount ordered.
-- Note: Oracle ROWNUM/subquery converted to MySQL LIMIT 1.
SELECT odate, SUM(amt) AS total_amount
FROM orders
GROUP BY odate
ORDER BY total_amount DESC
LIMIT 1;

-- Query 39
-- Display all customers located in cities where salesman Serres has customers.
SELECT cname
FROM cust
WHERE city IN (
    SELECT DISTINCT c.city
    FROM cust c
    INNER JOIN salespeople s ON c.snum = s.snum
    WHERE s.sname = 'Serres'
);

-- Query 43
-- Produce names and cities of all customers with the same rating as Hoffman.
SELECT cname, city
FROM cust
WHERE rating = (
    SELECT rating
    FROM cust
    WHERE cname = 'Hoffman'
) AND cname != 'Hoffman';

-- Query 44
-- Extract all the orders of Motika.
SELECT onum, amt, odate
FROM orders
WHERE snum = (
    SELECT snum
    FROM salespeople
    WHERE sname = 'Motika'
);

-- Query 45
-- All orders credited to the same salesperson who services Hoffman.
SELECT o.onum, o.amt, o.odate
FROM orders o
WHERE o.snum = (
    SELECT snum
    FROM cust
    WHERE cname = 'Hoffman'
);

-- Query 46
-- All orders that are greater than the average for Oct 4.
SELECT *
FROM orders
WHERE amt > (
    SELECT AVG(amt)
    FROM orders
    WHERE odate = '1994-10-04'
);

-- Query 48
-- Find all orders attributed to salespeople servicing customers in London.
SELECT onum, amt, odate
FROM orders
WHERE snum IN (
    SELECT DISTINCT snum
    FROM cust
    WHERE city = 'London'
);

-- Query 49
-- Extract commissions of all salespeople servicing customers in London.
SELECT comm
FROM salespeople
WHERE snum IN (
    SELECT DISTINCT snum
    FROM cust
    WHERE city = 'London';
);

-- Query 50
-- Find all customers whose cnum is 1000 above the snum of Serres.
SELECT cnum, cname
FROM cust
WHERE cnum > (
    SELECT snum + 1000
    FROM salespeople
    WHERE sname = 'Serres'
);

-- Query 52
-- Obtain all orders for the customer named Cisnerous. (Assume you don't know his customer no. (cnum)).
SELECT *
FROM orders
WHERE cnum = (
    SELECT cnum
    FROM cust
    WHERE cname = 'Cisnerous'
);

-- Query 53
-- Produce the names and rating of all customers who have above average orders.
SELECT cname, rating
FROM cust
WHERE cnum IN (
    SELECT cnum
    FROM orders
    WHERE amt > (
        SELECT AVG(amt)
        FROM orders
    )
);

-- Query 54
-- Find total amount in orders for each salesperson for whom this total is greater than the amount of the largest order in the table.
SELECT snum, SUM(amt) AS total_amount
FROM orders
GROUP BY snum
HAVING total_amount > (
    SELECT MAX(amt)
    FROM orders
);

-- Query 55
-- Find all customers with order on 3rd Oct.
SELECT cname
FROM cust
WHERE cnum IN (
    SELECT DISTINCT cnum
    FROM orders
    WHERE odate = '1994-10-03'
);

-- Query 56
-- Find names and numbers of all salespeople who have more than one customer.
SELECT sname, snum
FROM salespeople
WHERE snum IN (
    SELECT snum
    FROM cust
    GROUP BY snum
    HAVING COUNT(cnum) > 1
);

-- Query 58
-- Find all orders with above average amounts for their customers.
SELECT o1.*
FROM orders o1
WHERE o1.amt > (
    SELECT AVG(o2.amt)
    FROM orders o2
    WHERE o2.cnum = o1.cnum
);

-- Query 59
-- Find the sums of the amounts from order table grouped by date, eliminating all those dates where the sum was not at least 2000 above the maximum amount.
SELECT odate, SUM(amt) AS date_sum
FROM orders
GROUP BY odate
HAVING date_sum >= (
    SELECT MAX(amt) + 2000
    FROM orders
);

-- Query 62
-- Extract cnum, cname and city from customer table if and only if one or more of the customers in the table are located in San Jose.
SELECT cnum, cname, city
FROM cust
WHERE EXISTS (
    SELECT 1
    FROM cust
    WHERE city = 'San Jose'
);

-- Query 67
-- Find all salespeople who have customers with a rating of 300. (use EXISTS)
SELECT snum, sname, city, comm
FROM salespeople s
WHERE EXISTS (
    SELECT 1
    FROM cust c
    WHERE c.snum = s.snum AND c.rating = 300
);

-- Query 69
-- Select all salespeople with customers located in their cities who are not assigned to them. (use EXISTS).
SELECT snum, sname, city
FROM salespeople s
WHERE EXISTS (
    SELECT 1
    FROM cust c
    WHERE c.city = s.city AND c.snum != s.snum
);

-- Query 70
-- Extract from customers table every customer assigned to a salesperson who currently has at least one other customer (besides the customer being selected) with orders in order table.
SELECT cname, cnum, snum
FROM cust c1
WHERE EXISTS (
    SELECT 1
    FROM orders o
    WHERE o.snum = c1.snum AND o.cnum != c1.cnum
);

-- Query 72
-- Find all salespeople for whom there are customers that follow them in alphabetical order. (Using ANY and EXISTS)
-- Method 1: Using ANY
SELECT sname
FROM salespeople s
WHERE s.sname < ANY (
    SELECT cname
    FROM cust
);

-- Method 2: Using EXISTS
SELECT s.sname
FROM salespeople s
WHERE EXISTS (
    SELECT 1
    FROM cust c
    WHERE c.cname > s.sname
);

-- Query 73
-- Select customers who have a greater rating than any customer in Rome.
SELECT cname, rating
FROM cust
WHERE rating > ANY (
    SELECT rating
    FROM cust
    WHERE city = 'Rome'
);

-- Query 74
-- Select all orders that had amounts that were greater than at least one of the orders from Oct 6th.
SELECT *
FROM orders
WHERE amt > ANY (
    SELECT amt
    FROM orders
    WHERE odate = '1994-10-06'
);

-- Query 75
-- Find all orders with amounts smaller than any amount for a customer in San Jose. (Both using ANY and without ANY)
-- Method 1: Using ANY
SELECT *
FROM orders
WHERE amt < ANY (
    SELECT amt
    FROM orders o
    INNER JOIN cust c ON o.cnum = c.cnum
    WHERE c.city = 'San Jose'
);

-- Method 2: Without ANY (Equivalent max/subquery)
SELECT *
FROM orders
WHERE amt < (
    SELECT MAX(amt)
    FROM orders o
    INNER JOIN cust c ON o.cnum = c.cnum
    WHERE c.city = 'San Jose'
);

-- Query 76
-- Select those customers whose ratings are higher than every customer in Paris. (Using both ALL and NOT EXISTS).
-- Method 1: Using ALL
SELECT cname, rating
FROM cust
WHERE rating > ALL (
    SELECT rating
    FROM cust
    WHERE city = 'Paris'
);

-- Method 2: Using NOT EXISTS
SELECT cname, rating
FROM cust c1
WHERE NOT EXISTS (
    SELECT 1
    FROM cust c2
    WHERE c2.city = 'Paris' AND c1.rating <= c2.rating
);

-- Query 77
-- Select all customers whose ratings are equal to or greater than ANY of the Serres.
SELECT cname, rating
FROM cust
WHERE rating >= ANY (
    SELECT rating
    FROM cust
    WHERE snum = (
        SELECT snum
        FROM salespeople
        WHERE sname = 'Serres'
    )
);

-- Query 78
-- Find all salespeople who have no customers located in their city. (Both using ANY and ALL)
-- Method 1: Using ALL
SELECT snum, sname, city
FROM salespeople s
WHERE s.city <> ALL (
    SELECT city
    FROM cust c
    WHERE c.snum = s.snum
);

-- Method 2: Using NOT EXISTS (Equivalent ANY/ALL alternate)
SELECT snum, sname, city
FROM salespeople s
WHERE NOT EXISTS (
    SELECT 1
    FROM cust c
    WHERE c.snum = s.snum AND c.city = s.city
);

-- Query 79
-- Find all orders for amounts greater than any for the customers in London.
SELECT *
FROM orders
WHERE amt > ALL (
    SELECT amt
    FROM orders o
    INNER JOIN cust c ON o.cnum = c.cnum
    WHERE c.city = 'London'
);
