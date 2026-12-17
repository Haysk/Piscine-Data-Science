CREATE TABLE customer_tmp AS
WITH items_tmp AS ( SELECT product_id,
  MAX(category_id) AS category_id,
  MAX(category_code) AS category_code,
  MAX(brand) AS brand
FROM items
GROUP BY product_id)
SELECT c.*, i.category_id, i.category_code, i.brand FROM customers c
LEFT JOIN items_tmp i ON c.product_id = i.product_id;
DROP TABLE customers;
ALTER TABLE customer_tmp RENAME TO customers
