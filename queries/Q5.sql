WITH m AS (
  SELECT s.franchisee_id,
         DATE_FORMAT(o.order_date_time, '%Y-%m') AS ym,
         SUM(o.total_amount) AS sales
  FROM orders o
  JOIN store s ON s.store_id = o.store_id
  GROUP BY s.franchisee_id, ym
)
SELECT f.franchisee_id, f.name, m.ym,
       m.sales * a.royalty_rate / 100.0 AS royalty_due
FROM m
JOIN franchisee f ON f.franchisee_id = m.franchisee_id
JOIN franchise_agreement a ON a.franchisee_id = m.franchisee_id
WHERE STR_TO_DATE(CONCAT(m.ym, '-01'), '%Y-%m-%d')
      BETWEEN a.start_date AND COALESCE(a.end_date, '9999-12-31')
ORDER BY f.franchisee_id, m.ym;