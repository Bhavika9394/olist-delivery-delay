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
-- SELECT order_id, price 
-- FROM order_items
-- ORDER BY price DESC
-- LIMIT 10;
-- SELECT DISTINCT order_status
-- FROM orders;
-- SELECT order_id, price, freight_value
-- FROM order_items
-- WHERE price > 500 AND freight_value > 50
-- LIMIT 10;
-- SELECT order_id, price
-- FROM order_items
-- ORDER BY price ASC
-- LIMIT 10;
-- SELECT customer_id, customer_city, customer_state
-- FROM customers
-- WHERE customer_state = 'SP' OR customer_state = 'RJ'
-- LIMIT 10;
-- SELECT order_id, order_status, order_purchase_timestamp
-- FROM orders
-- WHERE order_status = 'delivered'
-- ORDER BY order_purchase_timestamp DESC
-- SELECT order_status, COUNT(*) AS total_orders
-- FROM orders
-- GROUP BY order_status
-- ORDER BY total_orders DESC;
-- SELECT o.order_id, o.order_status, c.customer_state
-- FROM orders o
-- JOIN customers c ON o.customer_id = c.customer_id
-- LIMIT 10;
-- SELECT c.customer_state,
--        COUNT(*) AS delivered_orders,
--        ROUND(100.0 * AVG(CASE WHEN o.order_delivered_customer_date::date
--              > o.order_estimated_delivery_date::date
--              THEN 1 ELSE 0 END), 2) AS late_pct
-- FROM orders o
-- JOIN customers c ON o.customer_id = c.customer_id
-- WHERE o.order_status = 'delivered'
--   AND o.order_delivered_customer_date IS NOT NULL
-- GROUP BY c.customer_state
-- ORDER BY late_pct DESC;
-- SELECT o.order_id, r.review_score
-- FROM orders o
-- JOIN order_reviews r ON o.order_id = r.order_id
-- LIMIT 10;
-- SELECT o.order_status, AVG(r.review_score) AS average_score
-- FROM orders o
-- JOIN order_reviews r ON o.order_id = r.order_id
-- GROUP BY o.order_status;
-- -- "Late deliveries were about 6.7% of reviewed, delivered orders, and their average review score was 2.27 against 4.29 for on-time orders."
-- SELECT CASE WHEN o.order_delivered_customer_date::date>o.order_estimated_delivery_date::date THEN 'Late' ELSE 'On Time' END AS delivery,
-- Count(*) AS reviews,
-- ROUND(AVG(r.review_score),2) AS average_score
-- FROM orders o
-- JOIN order_reviews r ON o.order_id = r.order_id
-- WHERE o.order_status = 'delivered'
-- 	AND o.order_delivered_customer_date IS NOT NULL
-- GROUP BY delivery;
SELECT TO_CHAR(order_purchase_timestamp, 'YYYY-MM') AS month,
		COUNT(*) AS orders
FROM orders
GROUP BY month
ORDER BY month;
WITH delivered AS (
    SELECT TO_CHAR(order_purchase_timestamp, 'YYYY-MM') AS month,
           CASE WHEN order_delivered_customer_date::date
                     > order_estimated_delivery_date::date
                THEN 1 ELSE 0 END AS is_late
    FROM orders
    WHERE order_status = 'delivered'
      AND order_delivered_customer_date IS NOT NULL
)
SELECT month,
       COUNT(*) AS delivered_orders,
       ROUND(100.0 * AVG(is_late), 2) AS late_pct
FROM delivered
GROUP BY month
ORDER BY month;