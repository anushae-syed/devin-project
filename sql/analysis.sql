-- Starter query: completed monthly revenue
SELECT substr(o.order_date,1,7) AS month, ROUND(SUM(oi.quantity * oi.unit_price),2) AS revenue
FROM orders o JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.status = 'completed'
GROUP BY 1 ORDER BY 1;
