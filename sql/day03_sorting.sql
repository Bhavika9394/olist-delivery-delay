-- SELECT 'customers' AS table_name, COUNT(*) AS total_rows FROM customers
-- UNION ALL
-- SELECT 'orders', COUNT(*) FROM orders
-- UNION ALL
-- SELECT 'geolocation', COUNT(*) FROM geolocation;
-- SELECT order_id, order_status, order_purchase_timestamp
-- FROM orders
-- WHERE order_status = 'delivered'
-- LIMIT 10;
-- SELECT customer_id, customer_city, customer_state
-- FROM customers
-- WHERE customer_state = 'RJ'
-- LIMIT 10;
-- SELECT order_id, price
-- FROM order_items
-- WHERE price < 20
-- LIMIT 10;
SELECT order_id, price 
FROM order_items
ORDER BY price DESC
LIMIT 10;
SELECT DISTINCT order_status
FROM orders;
SELECT order_id, price, freight_value
FROM order_items
WHERE price > 500 AND freight_value > 50
LIMIT 10;
SELECT order_id, price
FROM order_items
ORDER BY price ASC
LIMIT 10;
SELECT customer_id, customer_city, customer_state
FROM customers
WHERE customer_state = 'SP' OR customer_state = 'RJ'
LIMIT 10;
SELECT order_id, order_status, order_purchase_timestamp
FROM orders
WHERE order_status = 'delivered'
ORDER BY order_purchase_timestamp DESC
