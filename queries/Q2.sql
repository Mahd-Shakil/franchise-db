WITH rev AS (
  SELECT o.store_id, oi.product_id, SUM(oi.quantity * oi.unit_price) AS revenue
  FROM orders o
  JOIN order_item oi ON oi.order_id = o.order_id
  GROUP BY o.store_id, oi.product_id
)

SELECT r.store_id, p.product_id, p.name, r.revenue
FROM (
  SELECT rev.*,
    ROW_NUMBER() OVER (PARTITION BY store_id ORDER BY revenue DESC) AS rn
  FROM rev
) AS r

JOIN product p ON p.product_id = r.product_id
WHERE r.rn <= 3
ORDER BY r.store_id, r.revenue DESC
