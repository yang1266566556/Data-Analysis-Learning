-- D2: LAG, LEAD, SUM OVER, and moving average.

SELECT
    user_id,
    event_date,
    active_minutes,
    LAG(active_minutes) OVER (PARTITION BY user_id ORDER BY event_date) AS previous_active_minutes,
    LEAD(active_minutes) OVER (PARTITION BY user_id ORDER BY event_date) AS next_active_minutes,
    SUM(active_minutes) OVER (
        PARTITION BY user_id
        ORDER BY event_date
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS cumulative_active_minutes,
    AVG(active_minutes) OVER (
        PARTITION BY user_id
        ORDER BY event_date
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
    ) AS moving_7d_active_minutes
FROM user_activity;
