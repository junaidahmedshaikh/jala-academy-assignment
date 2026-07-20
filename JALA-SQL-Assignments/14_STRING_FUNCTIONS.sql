-- 14_STRING_FUNCTIONS.sql

USE JALA_SQL;

-- Query 28
-- Find highest rating in each city. Put the output in this form. For the city (city), the highest rating is : (rating).
-- Note: Converted from Oracle's '||' operator to MySQL's CONCAT() function.
SELECT CONCAT('For the city (', city, '), the highest rating is : (', MAX(rating), ')') AS output
FROM cust
GROUP BY city;

-- Query 83
-- Append strings to the selected fields, indicating weather or not a given salesperson was matched to a customer in his city.
SELECT s.sname, s.city,
       CASE WHEN EXISTS (
           SELECT 1 
           FROM cust c 
           WHERE c.city = s.city
       ) THEN 'Matched to customer in city'
       ELSE 'Not matched'
       END AS match_status
FROM salespeople s;
