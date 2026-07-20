-- 03_Basic_SELECT.sql

USE JALA_SQL;

-- Query 1
-- Display snum, sname, city and comm of all salespeople.
SELECT snum, sname, city, comm
FROM salespeople;

-- Query 5
-- Produce orderno, amount and date from all rows in the order table.
SELECT onum, amt, odate
FROM orders;

-- Query 27
-- Assume that each salesperson has a 12% commission. Produce order no., salesperson no., and amount of salesperson's commission for that order.
SELECT onum, snum, amt, amt * 0.12 AS commission_amount
FROM orders
ORDER BY snum;
