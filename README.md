# Data Analysis Learning

这是一个面向数据分析岗位的 9 周学习仓库，主线只有 **Python + SQL + 业务分析**。SQL 统一在 DataGrip 中执行，但查询、运行记录和结论都保存到仓库，避免只留在 DataGrip 的临时标签页里。

## 学习主线

- Python：pandas 清洗、特征工程、可视化、统计检验和基础建模。
- SQL：取数、窗口函数、漏斗、留存、指标拆解和业务分析查询。
- 交付：两个可展示项目、一份可复现报告、面试题库和投递复盘。

## 目录结构

- `week01-pandas/`: pandas 核心操作和数据质量。
- `week02-sql-datagrip/`: SQL 窗口函数，配合 DataGrip 保存和复盘。
- `week03-python-visualization-metrics/`: matplotlib/seaborn 可视化和指标体系。
- `week04-ab-testing/`: Python A/B 测试全流程。
- `week05-project1-statistics/`: 项目 1 的统计分析、特征工程和模型评估。
- `week06-project1-report/`: 项目 1 报告、图表导出和作品集整理。
- `week07-project2-business-analysis/`: 项目 2 的 SQL + Python 业务归因分析。
- `week08-resume-interview/`: 简历、SQL/统计/业务面试和模拟面试。
- `week09-application-review/`: 投递、面试复盘和下一轮计划。
- `projects/`: 最终项目交付物；`shared/`: 模板、数据说明和学习日志。
- `docs/DATAGRIP_WORKFLOW.md`: DataGrip 查询保存、结果导出和 Git 协作规范。
- `LEARNING_PLAN.md`: 重排后的 9 周目标、每日产出和验收标准。

## 每日工作流

1. 先读对应周的 `README.md`，明确当天的输入、任务和产出。
2. Python 练习保存为 `.py`；SQL 在 DataGrip 中执行后，立即保存为对应的 `.sql` 文件。
3. 每条 SQL 都补充查询目的、表/字段、运行日期、结果摘要和下一步，模板见 `shared/sql_query_template.sql`。
4. 每周末更新 `shared/learning_log.md` 和该周的 `weekly_review.md`（若该周有）。
5. 项目只提交可复现的代码、SQL、说明和关键结果；原始数据和临时导出放在被忽略的目录中。

## 开始学习

从 [LEARNING_PLAN.md](LEARNING_PLAN.md) 的第 1 周开始；如果已经掌握 pandas，可直接从第 2 周 SQL/DataGrip 模块开始。
