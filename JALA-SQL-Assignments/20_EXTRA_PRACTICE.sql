-- 20_EXTRA_PRACTICE.sql


USE JALA_SQL;

-- Query 38
-- Policy is to assign three salespeople to each customer. Display all such combinations.
-- Note: MySQL conversion of Oracle's ROWNUM <= 3 limit using subquery LIMIT.
SELECT c.cname, s.sname
FROM cust c
CROSS JOIN (
    SELECT sname 
    FROM salespeople 
    LIMIT 3
) s
ORDER BY c.cname;

-- Query 63
-- Find salespeople no. who have multiple customers.
SELECT snum
FROM cust
GROUP BY snum
HAVING COUNT(cnum) > 1;

-- Query 64
-- Find salespeople number, name and city who have multiple customers.
SELECT s.snum, s.sname, s.city
FROM salespeople s
INNER JOIN (
    SELECT snum
    FROM cust
    GROUP BY snum
    HAVING COUNT(cnum) > 1
) c ON s.snum = c.snum;

-- Query 65
-- Find salespeople who serve only one customer.
SELECT s.snum, s.sname, s.city
FROM salespeople s
INNER JOIN (
    SELECT snum
    FROM cust
    GROUP BY snum
    HAVING COUNT(cnum) = 1
) c ON s.snum = c.snum;

-- Query 66
-- Extract rows of all salespeople with more than one current order.
SELECT snum, sname, city, comm
FROM salespeople
WHERE snum IN (
    SELECT snum
    FROM orders
    GROUP BY snum
    HAVING COUNT(onum) > 1
);

-- Query 80
-- Find all salespeople and customers located in London.
SELECT sname AS name, city, 'Salesperson' AS role FROM salespeople WHERE city = 'London'
UNION ALL
SELECT cname AS name, city, 'Customer' AS role FROM cust WHERE city = 'London';

-- Query 85
-- Write command that produces the name and number of each salesperson and each customer with more than one current order. Put the result in alphabetical order.
SELECT sname AS name, snum AS number, 'Salesperson' AS role
FROM salespeople
WHERE snum IN (
    SELECT snum 
    FROM orders 
    GROUP BY snum 
    HAVING COUNT(onum) > 1
)
UNION ALL
SELECT cname AS name, cnum AS number, 'Customer' AS role
FROM cust
WHERE cnum IN (
    SELECT cnum 
    FROM orders 
    GROUP BY cnum 
    HAVING COUNT(onum) > 1
)
ORDER BY name;

-- Query 87
-- Produce all the salespeople in London who had at least one customer there.
SELECT DISTINCT s.snum, s.sname, s.city
FROM salespeople s
INNER JOIN cust c ON s.snum = c.snum
WHERE s.city = 'London' AND c.city = 'London';

-- Query 88
-- Produce all the salespeople in London who did not have customers there.
SELECT s.snum, s.sname, s.city
FROM salespeople s
WHERE s.city = 'London'
AND s.snum NOT IN (
    SELECT DISTINCT snum
    FROM cust
    WHERE city = 'London'
);
