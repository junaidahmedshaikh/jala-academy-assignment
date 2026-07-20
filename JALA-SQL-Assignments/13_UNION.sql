-- 13_UNION.sql

USE JALA_SQL;

-- Query 84
-- Create a union of two queries that shows the names, cities and ratings of all customers. Those with a rating of 200 or greater will also have the words 'High Rating', while the others will have the words 'Low Rating'.
SELECT cname, city, rating, 'High Rating' AS rating_label
FROM cust
WHERE rating >= 200
UNION ALL
SELECT cname, city, rating, 'Low Rating' AS rating_label
FROM cust
WHERE rating < 200 OR rating IS NULL;

-- Query 86
-- Form a union of three queries. Have the first select the snums of all salespeople in San Jose, then second the cnums of all customers in San Jose and the third the onums of all orders on Oct. 3. Retain duplicates between the last two queries, but eliminates and redundancies between either of them and the first.
SELECT snum AS id_code, 'Salesperson' AS source_type FROM salespeople WHERE city = 'San Jose'
UNION
(
    SELECT cnum AS id_code, 'Customer' AS source_type FROM cust WHERE city = 'San Jose'
    UNION ALL
    SELECT onum AS id_code, 'Order' AS source_type FROM orders WHERE odate = '1994-10-03'
);
