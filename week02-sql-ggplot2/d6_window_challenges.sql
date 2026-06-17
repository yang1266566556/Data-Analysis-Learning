-- D6 challenge 1: consecutive login days.

WITH login_ranked AS (
    SELECT
        user_id,
        login_date,
        DATE(login_date) - ROW_NUMBER() OVER (
            PARTITION BY user_id
            ORDER BY login_date
        ) AS group_key
    FROM logins
)
SELECT
    user_id,
    MIN(login_date) AS start_date,
    MAX(login_date) AS end_date,
    COUNT(*) AS consecutive_days
FROM login_ranked
GROUP BY user_id, group_key
HAVING COUNT(*) >= 3;
