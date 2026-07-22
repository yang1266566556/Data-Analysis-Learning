-- Purpose: rank orders per customer and rank revenue across all orders.
-- Grain: one row per order.
-- Run in DataGrip and record row count/result notes in shared/sql_run_log.md.

SELECT
    customer_id,
    order_id,
    order_date,
    revenue,
    ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date) AS order_number,
    RANK() OVER (ORDER BY revenue DESC) AS revenue_rank,
    DENSE_RANK() OVER (ORDER BY revenue DESC) AS dense_revenue_rank
FROM orders;
