# Data Analysis Learning

**一条以交付为目标的九周数据分析学习路线。** 从 Python 清洗与 SQL 取数出发，衔接业务指标、A/B 测试和报告写作。每周目录分解到天，把查询、图表和判断依据留下来，而不是只保存在临时标签页里。

[九周计划](LEARNING_PLAN.md) · [DataGrip 工作流](docs/DATAGRIP_WORKFLOW.md) · [项目索引](projects/README.md) · [学习日志](shared/learning_log.md)

![九周路线：01–03 数据基础，04–07 分析与项目交付，08–09 面试准备与复盘。](docs/media/learning-roadmap.svg)

## 九周路线

| 周次 | 内容 | 主要练习 |
| :--- | :--- | :--- |
| 01 | [pandas 与数据质量](week01-pandas/README.md) | 聚合、连接、重塑、清洗 |
| 02 | [SQL 与 DataGrip](week02-sql-datagrip/README.md) | 窗口函数、时间序列与结果核对 |
| 03 | [可视化与指标](week03-python-visualization-metrics/README.md) | 图表选型、漏斗、留存、DAU 拆解 |
| 04 | [A/B 测试](week04-ab-testing/README.md) | 样本量、检验选择、结论撰写 |
| 05 | [项目 1：统计分析](week05-project1-statistics/README.md) | 特征工程、回归、模型评估 |
| 06 | [项目 1：报告交付](week06-project1-report/README.md) | 关键图表、报告结构、复现检查 |
| 07 | [项目 2：业务归因](week07-project2-business-analysis/README.md) | SQL 取数、指标异常归因、业务建议 |
| 08 | [简历与面试](week08-resume-interview/README.md) | SQL、统计、A/B 和业务面试 |
| 09 | [投递与复盘](week09-application-review/README.md) | 投递记录、面试复盘、后续计划 |

## 项目练习

| 项目 | 要回答的问题 | 文档入口 |
| :--- | :--- | :--- |
| **电商用户行为分析** | 如何从用户行为数据出发定义指标、检验假设并形成报告？ | [项目计划](week04-ab-testing/d5_project1_plan.md) · [报告练习](week06-project1-report/d3_project1_full_report.md) |
| **业务指标归因分析** | 当指标下降时，如何用 SQL 和 Python 找到主要贡献因素？ | [项目计划](week07-project2-business-analysis/d1_project2_plan.md) · [分析查询](week07-project2-business-analysis/d2_project2_queries.sql) · [报告练习](week07-project2-business-analysis/d5_project2_report.md) |

这是学习仓库。表中的项目练习与报告入口不代表已有可对外发布的独立项目成品，完工材料统一从[项目索引](projects/README.md)查找。

## 开始一周练习

1. 打开对应周的 README，先看本周验收要求，再选择当天的练习。
2. Python 文件在本地环境运行；SQL 在 DataGrip 配置好对应数据库后执行。各练习依赖和输入可能不同，先检查脚本的导入项与数据路径。
3. 按 [SQL 记录模板](shared/sql_query_template.sql) 保留查询目的、表和字段、执行日期、结果与下一步。每周末在[学习日志](shared/learning_log.md)记录实际产出。
4. 提交可复现的代码、SQL、说明和关键结果。个人数据、数据库凭据和临时导出不提交。

已有 pandas 基础？可以直接进入 [第 02 周 SQL](week02-sql-datagrip/README.md)；想把练习整理成可交付成果，可从[复现检查清单](week06-project1-report/d4_reproducibility_checklist.md)切入。
