WITH m AS (
  SELECT o.store_id,
         DATE_FORMAT(o.order_date_time, '%Y-%m') AS ym,
         SUM(o.total_amount) AS sales
  FROM orders o
  GROUP BY o.store_id, ym
)
SELECT s.store_id, s.city, m.ym, m.sales,
       AVG(m.sales) OVER (
         PARTITION BY s.store_id
         ORDER BY m.ym
         ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
       ) AS ma_3,
       RANK() OVER (PARTITION BY s.store_id ORDER BY m.sales DESC) AS rnk
FROM m JOIN store s ON s.store_id = m.store_id
ORDER BY s.store_id, m.ym;