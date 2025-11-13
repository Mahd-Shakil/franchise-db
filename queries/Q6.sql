WITH s30 AS (
  SELECT o.store_id, oi.product_id, SUM(oi.quantity) AS units_30
  FROM orders o
  JOIN order_item oi ON oi.order_id = o.order_id
  WHERE o.order_date_time >= NOW() - INTERVAL 30 DAY
  GROUP BY o.store_id, oi.product_id
)
SELECT i.store_id, i.product_id, i.quantity,
       CASE WHEN s30.units_30 IS NULL OR s30.units_30 = 0
            THEN NULL
            ELSE i.quantity / (s30.units_30 / 30.0)
       END AS days_of_cover
FROM inventory i
LEFT JOIN s30 ON s30.store_id = i.store_id AND s30.product_id = i.product_id
ORDER BY COALESCE(days_of_cover, 1e9);