-- 15_DATE_FUNCTIONS.sql

USE JALA_SQL;

-- Query 26
-- Get the output like " For dd/mm/yy there are ___ orders.
-- Note: Converted Oracle's to_char() to MySQL's DATE_FORMAT() function.
SELECT CONCAT('For ', DATE_FORMAT(odate, '%d/%m/%y'), ' there are ', COUNT(*), ' orders.') AS output
FROM orders
GROUP BY odate;

-- Query 81
-- For every salesperson, dates on which highest and lowest orders were brought.
SELECT s.snum, s.sname,
       (SELECT o2.odate FROM orders o2 WHERE o2.snum = s.snum ORDER BY o2.amt DESC LIMIT 1) AS highest_order_date,
       (SELECT o3.odate FROM orders o3 WHERE o3.snum = s.snum ORDER BY o3.amt ASC LIMIT 1) AS lowest_order_date
FROM salespeople s;
