-- 18_DML.sql


USE JALA_SQL;

-- 1. Demonstration of UPDATE (Increasing commission for London salespeople)
UPDATE SALESPEOPLE
SET COMM = COMM + 0.02
WHERE CITY = 'London';

-- Roll back the update to preserve core assignment data
UPDATE SALESPEOPLE
SET COMM = COMM - 0.02
WHERE CITY = 'London';

-- 2. Demonstration of UPDATE (Upgrading customer ratings)
UPDATE CUST
SET RATING = RATING + 100
WHERE CITY = 'Rome';

-- Roll back the update
UPDATE CUST
SET RATING = RATING - 100
WHERE CITY = 'Rome';
