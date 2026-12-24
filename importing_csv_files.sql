CREATE DATABASE text_to_sql;

USE text_to_sql;

USE text_to_sql;

-- 1. Customers table
CREATE TABLE customers (
    id VARCHAR(20) PRIMARY KEY,
    customer_name VARCHAR(100),
    segment VARCHAR(50),
    country VARCHAR(100),
    city VARCHAR(100),
    state VARCHAR(100),
    postal_code VARCHAR(15),
    region VARCHAR(50)
);

-- 2. Orders table
CREATE TABLE orders (
    id VARCHAR(25) PRIMARY KEY,
    order_date DATE,
    ship_date DATE,
    ship_mode VARCHAR(50),
    customer_id VARCHAR(20)
);

-- 3. Products table
CREATE TABLE products (
    id VARCHAR(30) PRIMARY KEY,
    category VARCHAR(100),
    sub_category VARCHAR(100),
    product_name VARCHAR(255)
);

-- 4. Sales table
CREATE TABLE sales (
    sales DECIMAL(12,2),
    quantity INT,
    discount DECIMAL(5,2),
    profit DECIMAL(12,2),
    product_id VARCHAR(30),
    order_id VARCHAR(25)
);

SELECT 'customers' AS table_name, COUNT(*) AS total_rows FROM customers
UNION ALL
SELECT 'orders', COUNT(*) FROM orders
UNION ALL
SELECT 'products', COUNT(*) FROM products
UNION ALL
SELECT 'sales', COUNT(*) FROM sales;

/*check customer relationships*/
SELECT COUNT(*) AS unmatched_customers
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.id
WHERE c.id IS NULL;

/*check product realtionship*/
SELECT COUNT(*) AS unmatched_products
FROM sales s
LEFT JOIN products p ON s.product_id = p.id
WHERE p.id IS NULL;

/*check orders relationship*/
SELECT COUNT(*) AS unmatched_orders
FROM sales s
LEFT JOIN orders o ON s.order_id = o.id
WHERE o.id IS NULL;

