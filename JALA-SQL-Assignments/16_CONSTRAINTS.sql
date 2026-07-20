-- 16_CONSTRAINTS.sql

USE JALA_SQL;

-- Query 60
-- Find names and numbers of all customers with ratings equal to the maximum for their city.
SELECT cnum, cname, city, rating
FROM cust c1
WHERE rating = (
    SELECT MAX(rating)
    FROM cust c2
    WHERE c2.city = c1.city
);

-- Query 82
-- List all of the salespeople and indicate those who don't have customers in their cities as well as those who do have.
SELECT s.sname, s.city,
       CASE WHEN EXISTS (
           SELECT 1 
           FROM cust c 
           WHERE c.city = s.city AND c.snum = s.snum
       ) THEN 'Has customers in city'
       ELSE 'Does not have customers in city'
       END AS customer_status
FROM salespeople s;
