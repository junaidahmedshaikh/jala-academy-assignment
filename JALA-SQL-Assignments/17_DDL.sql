-- 17_DDL.sql


USE JALA_SQL;

-- 1. Create indices for performance optimization
CREATE INDEX idx_salespeople_city ON SALESPEOPLE(CITY);
CREATE INDEX idx_cust_city_rating ON CUST(CITY, RATING);
CREATE INDEX idx_orders_date ON ORDERS(ODATE);

-- 2. Demonstrate ALTER TABLE (Adding a temporary metadata column)
ALTER TABLE SALESPEOPLE ADD COLUMN LAST_UPDATED TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP;

-- 3. Demonstrate ALTER TABLE (Dropping the added column)
ALTER TABLE SALESPEOPLE DROP COLUMN LAST_UPDATED;
