SELECT * FROM products;

SELECT * FROM categories;

SELECT * FROM sales LIMIT 10;

SELECT COUNT(*) FROM sales;

SELECT AVG(price) FROM products;

SELECT SUM(total_amount) FROM sales;

SELECT product_id, SUM(quantity)
FROM sales
GROUP BY product_id;

SELECT p.name, c.name
FROM products p
JOIN categories c ON p.category_id = c.category_id;