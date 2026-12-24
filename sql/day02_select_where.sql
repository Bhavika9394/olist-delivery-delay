SELECT 'customers' AS table_name, COUNT(*) AS total_rows FROM customers
UNION ALL
SELECT 'orders', COUNT(*) FROM orders
UNION ALL
SELECT 'geolocation', COUNT(*) FROM geolocation;
SELECT order_id, order_status, order_purchase_timestamp
FROM orders
WHERE order_status = 'delivered'
LIMIT 10;
SELECT customer_id, customer_city, customer_state
FROM customers
WHERE customer_state = 'RJ'
LIMIT 10;
SELECT order_id, price
FROM order_items
WHERE price < 20
LIMIT 10;