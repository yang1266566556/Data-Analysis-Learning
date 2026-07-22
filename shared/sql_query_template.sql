/*
Purpose: 这条查询要回答什么业务问题？
Tables: 使用的表和关键字段
Grain: 输出粒度，例如 one row per user per day
Assumptions: 时间范围、去重规则、指标口径
Expected output: 预期列和检查点
Run date: YYYY-MM-DD
*/

WITH base AS (
    SELECT
        -- select the minimum columns needed for the analysis
        *
    FROM your_schema.your_table
    WHERE 1 = 1
      -- AND event_date >= DATE 'YYYY-MM-DD'
)
SELECT *
FROM base;
