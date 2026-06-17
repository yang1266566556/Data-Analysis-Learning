-- SQL interview drills: consecutive login, cumulative sum, median, YoY/MoM, retention.

-- Cumulative revenue by date.
SELECT
    order_date,
    revenue,
    SUM(revenue) OVER (ORDER BY order_date) AS cumulative_revenue
FROM daily_revenue;
