/* Project 2 query skeleton. Save and run this file in DataGrip. */
WITH daily AS (
    SELECT
        event_date,
        channel,
        COUNT(DISTINCT user_id) AS active_users,
        SUM(revenue) AS revenue
    FROM your_schema.events
    WHERE event_date >= CURRENT_DATE - INTERVAL '30 day'
    GROUP BY event_date, channel
)
SELECT
    event_date,
    channel,
    active_users,
    revenue,
    RANK() OVER (PARTITION BY event_date ORDER BY revenue DESC) AS revenue_rank
FROM daily;
