-- 05_ORDER_BY.sql

USE JALA_SQL;

-- Query 29
-- Display the totals of orders for each day and place the results in descending order.
SELECT odate, SUM(amt) AS daily_total
FROM orders
GROUP BY odate
ORDER BY daily_total DESC;
