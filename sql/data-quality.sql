/*this is a sql file for data quality checks. 
It contains queries to identify potential issues in the database, 
such as orphaned records, duplicate entries, and stock discrepancies.*/
/*no orders without customers*/
SELECT o.* FROM orders o LEFT JOIN customers c  ON o.customer_id = c.id
WHERE c.id IS NULL;
/*duplicate emails in customers table*/
SELECT email, COUNT(*) as duplicate FROM customers GROUP BY email
HAVING COUNT(*) > 1;
/*  stock values in products table should be atleast 1 */
SELECT * FROM products p WHERE p.stock < 1;
/* 
SELECT * FROM products p WHERE p.stock < 0;

