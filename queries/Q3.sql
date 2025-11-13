SELECT DISTINCT p.product_id, p.name
FROM inventory i
JOIN product p ON i.product_id = p.product_id
WHERE NOT EXISTS (
  SELECT 1 FROM order_item oi WHERE oi.product_id = i.product_id
)
ORDER BY p.product_id;
