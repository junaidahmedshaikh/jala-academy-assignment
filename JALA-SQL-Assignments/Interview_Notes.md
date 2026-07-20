# SQL Architecture & Interview Master Notes

This document contains core technical concept breakdowns, comparative logic explanations, and common interview questions to help prepare for junior, mid, and senior SQL Developer roles.

---

## 1. Key Concepts

### Primary Key (PK)
A column (or combination of columns) that uniquely identifies each row in a table.
* **Rules:** Cannot contain `NULL` values. Must be unique. Only one Primary Key is allowed per table.

### Foreign Key (FK)
A column (or combination of columns) that establishes a link between data in two tables. It enforces **referential integrity**.
* **Rules:** The FK in the child table references the PK in the parent table. FK values can be `NULL` (unless marked `NOT NULL`). Multiple FKs are allowed in a single table.

### Indexes
A data structure (commonly B-Tree or Hash) used to speed up the retrieval of rows from a table.
* **Trade-off:** Speeds up `SELECT` queries but slows down write operations (`INSERT`, `UPDATE`, `DELETE`) due to index maintenance.

### Normalization
The process of organizing data in a database to reduce redundancy and improve data integrity.
* **1NF:** Atomic values, unique column names, no repeating groups.
* **2NF:** Meets 1NF, and all non-key attributes are fully functionally dependent on the primary key (eliminates partial dependencies).
* **3NF:** Meets 2NF, and there are no transitive dependencies (non-key columns do not depend on other non-key columns).

---

## 2. SQL Feature Comparisons

### JOIN vs UNION
* **JOIN:** Combines columns from two or more tables based on a related column between them (extends the dataset horizontally).
* **UNION:** Combines the result-set of two or more `SELECT` statements (extends the dataset vertically). Result columns must have the same data types and order.

### INNER vs LEFT vs RIGHT JOIN
* **INNER JOIN:** Returns records that have matching values in both tables.
* **LEFT JOIN:** Returns all records from the left table, and matching records from the right table. Fill with `NULL` if no match exists.
* **RIGHT JOIN:** Returns all records from the right table, and matching records from the left table. Fill with `NULL` if no match exists.

### GROUP BY vs HAVING
* **GROUP BY:** Groups rows that have the same values into summary rows (e.g., finding the average rating in each city).
* **HAVING:** Filters groups based on a specified aggregate condition. It is used instead of `WHERE` because `WHERE` cannot filter on aggregated results (e.g., `HAVING SUM(amt) > 5000`).

---

## 3. Subqueries vs Correlated Subqueries
* **Subquery:** An independent query nested inside another query. It executes once, and the outer query uses its result.
* **Correlated Subquery:** A nested query that references columns from the outer query. It is evaluated once for each row processed by the outer query (slower execution but highly expressive).

---

## 4. Common Interview Questions & Mock Answers

### Q1: What is the difference between TRUNCATE and DELETE?
* **Answer:** 
  - `DELETE` is a DML command. It deletes rows one by one and logs each deletion, allowing rollback. You can use a `WHERE` clause with `DELETE`.
  - `TRUNCATE` is a DDL command. It removes all rows by deallocating the data pages, logging only page deallocation. It is much faster, cannot be filtered with `WHERE`, and reset auto-increment counters.

### Q2: How do you find the Nth highest salary in an Employee table?
* **Answer:**
  Using `LIMIT` and `OFFSET` in MySQL:
  ```sql
  SELECT salary 
  FROM employee 
  ORDER BY salary DESC 
  LIMIT 1 OFFSET N-1;
  ```
  Or using correlated subquery:
  ```sql
  SELECT E1.salary
  FROM employee E1
  WHERE N-1 = (
      SELECT COUNT(DISTINCT E2.salary)
      FROM employee E2
      WHERE E2.salary > E1.salary
  );
  ```
