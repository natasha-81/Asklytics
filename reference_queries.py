
reference_queries = {

    # BASIC QUESTIONS

    1: """
        SELECT SUM(sales) AS total_sales
        FROM sales
    """,

    2: """
        SELECT AVG(profit) AS average_profit
        FROM sales
    """,

    3: """
        SELECT COUNT(*) AS total_orders
        FROM orders
    """,

    4: """
        SELECT SUM(quantity) AS total_quantity
        FROM sales
    """,

    5: """
        SELECT MAX(discount) AS maximum_discount
        FROM sales
    """,

    # INTERMEDIATE QUESTIONS

    6: """
        SELECT p.category, SUM(s.sales) AS total_sales
        FROM sales s
        JOIN products p ON s.product_id = p.id
        GROUP BY p.category
    """,

    7: """
    SELECT c.region
    FROM sales s
    JOIN orders o ON s.order_id = o.id
    JOIN customers c ON o.customer_id = c.id
    GROUP BY c.region
    ORDER BY SUM(s.sales) DESC
    LIMIT 1
""",

    8: """
        SELECT c.customer_name, SUM(s.sales) AS total_sales
        FROM sales s
        JOIN orders o ON s.order_id = o.id
        JOIN customers c ON o.customer_id = c.id
        GROUP BY c.id, c.customer_name
        ORDER BY total_sales DESC
        LIMIT 5
    """,

    9: """
    SELECT
        DATE_FORMAT(o.order_date, '%Y-%m') AS month,
        SUM(s.sales) AS total_sales
    FROM sales s
    JOIN orders o ON s.order_id = o.id
    WHERE YEAR(o.order_date) = 2017
    GROUP BY DATE_FORMAT(o.order_date, '%Y-%m')
    ORDER BY month
""",

    10: """
    SELECT ship_mode
    FROM orders
    GROUP BY ship_mode
    ORDER BY COUNT(*) DESC
    LIMIT 1
""",

    11: """
        SELECT c.country, SUM(s.profit) AS total_profit
        FROM sales s
        JOIN orders o ON s.order_id = o.id
        JOIN customers c ON o.customer_id = c.id
        GROUP BY c.country
    """,

    12: """
        SELECT p.product_name, SUM(s.quantity) AS total_quantity
        FROM sales s
        JOIN products p ON s.product_id = p.id
        GROUP BY p.id, p.product_name
        ORDER BY total_quantity DESC
        LIMIT 10
    """,

    13: """
        SELECT YEAR(o.order_date) AS year,
               SUM(s.sales) AS total_sales
        FROM sales s
        JOIN orders o ON s.order_id = o.id
        GROUP BY YEAR(o.order_date)
        ORDER BY year
    """,

    14: """
    SELECT c.segment
    FROM sales s
    JOIN orders o ON s.order_id = o.id
    JOIN customers c ON o.customer_id = c.id
    GROUP BY c.segment
    ORDER BY SUM(s.sales) DESC
    LIMIT 1
    """,

    15: """
    SELECT
        c.id,
        c.customer_name
    FROM customers c
    JOIN orders o ON c.id = o.customer_id
    JOIN sales s ON o.id = s.order_id
    GROUP BY c.id, c.customer_name
    HAVING SUM(s.sales) > 5000
""",

    # ADVANCED QUESTIONS

    16: """
        SELECT c.city, SUM(s.profit) AS total_profit
        FROM sales s
        JOIN orders o ON s.order_id = o.id
        JOIN customers c ON o.customer_id = c.id
        GROUP BY c.city
        ORDER BY total_profit DESC
        LIMIT 5
    """,

    17: """
        SELECT p.category,
               SUM(s.sales) AS category_sales,
               (SUM(s.sales) * 100.0 /
                (SELECT SUM(sales) FROM sales)) AS percentage_contribution
        FROM sales s
        JOIN products p ON s.product_id = p.id
        GROUP BY p.category
    """,

    18: """
    SELECT
        p.id,
        p.product_name
    FROM products p
    JOIN sales s ON p.id = s.product_id
    GROUP BY p.id, p.product_name
    HAVING SUM(s.profit) < 0
""",

    19: """
        SELECT c.region,
               SUM(s.sales) AS total_sales,
               SUM(s.profit) AS total_profit
        FROM sales s
        JOIN orders o ON s.order_id = o.id
        JOIN customers c ON o.customer_id = c.id
        GROUP BY c.region
    """,

    20: """
        SELECT c.customer_name, SUM(s.sales) AS total_sales
        FROM sales s
        JOIN orders o ON s.order_id = o.id
        JOIN customers c ON o.customer_id = c.id
        WHERE YEAR(o.order_date) = 2017
        GROUP BY c.id, c.customer_name
        ORDER BY total_sales DESC
        LIMIT 5
    """
}
