SELECT o.order_id, o.total_amount, COALESCE(SUM(p.amount), 0) AS paid
FROM orders o
LEFT JOIN payment p ON p.order_id = o.order_id
GROUP BY o.order_id, o.total_amount
HAVING paid <> o.total_amount
ORDER BY o.order_id;