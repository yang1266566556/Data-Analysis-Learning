# Data Analysis Learning

![Data Analysis Learning：分析练习册，从查询到可复核的结论。](docs/media/workbook-cover.svg)

拿到一张表，先问什么？这是一套按九周组织的分析练习：前几周用小样例把分组、连接、指标和检验做对，随后用 SQL、图表和报告模板回答业务问题。适合会一点 Python、想练习**从取数到解释结果**的读者。

[从一次连接开始](#先做一次连接实验) · [按周找练习](#九周工作台) · [项目交付](#把练习变成报告) · [完整学习计划](LEARNING_PLAN.md)

## 先做一次连接实验

三笔订单涉及用户 101、102、103；用户资料表只有 101、102、104。要保留没有资料的那笔订单，应该选哪一种连接？

在已安装 Python 的环境中，从仓库根目录运行。这个练习只用内置样例和 pandas，不需要数据库或下载数据集。

```bash
python -m pip install pandas
python week01-pandas/d4_joins.py
```

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/media/join-worksheet.svg">
  <img src="docs/media/join-comparison.gif" alt="三步连接对比：内连接保留两行，左连接保留三行，全外连接保留四行。" width="720">
</picture>

[查看静态对照表](docs/media/join-worksheet.svg) · [动图生成脚本](docs/visual-sources/build_join_replay.py)

**答案是左连接。** `inner` 的 2 行只保留两表都有的用户；`left` 有 3 行，103 的城市为空；`outer` 有 4 行，104 没有对应订单。这里两个表的用户键各自唯一，所以一行可以对应一个用户；实际项目还要先查重复键。对照[原练习](week01-pandas/d4_joins.py)和[此图的生成脚本](docs/visual-sources/build_join_example.py)可以复核每个格子。

## 九周工作台

![九周路线分三段：第 1–3 周学习数据基础；第 4–7 周完成统计判断与项目练习；第 8–9 周练习讲解与复盘。](docs/media/learning-roadmap.svg)

- **01–03｜取数与解释。** [01 分组与连接](week01-pandas/README.md) → [02 SQL 窗口与 DataGrip](week02-sql-datagrip/README.md) → [03 可视化与指标](week03-python-visualization-metrics/README.md)。用[漏斗与分群留存函数](week03-python-visualization-metrics/d5_funnel_retention.py)区分“相邻环节转化率”和“相对起点转化率”。
- **04–07｜把分析交给读者。** [04 A/B 检验](week04-ab-testing/README.md) → [05 统计分析](week05-project1-statistics/README.md) → [06 撰写报告](week06-project1-report/README.md) → [07 指标归因](week07-project2-business-analysis/README.md)。先说清要检验的问题，再决定哪些表和图有用。
- **08–09｜讲清与复盘。** [08 简历与面试](week08-resume-interview/README.md) → [09 投递复盘](week09-application-review/README.md)。把一项分析写成能复述的问题、证据及局限，按[学习日志](shared/learning_log.md)记录自己的进度。

## 把练习变成报告

**电商用户行为分析：** 从[研究计划](week04-ab-testing/d5_project1_plan.md)进入，用[报告提纲](week06-project1-report/d3_project1_full_report.md)组织问题、质量检查、发现和建议，最后按[复现清单](week06-project1-report/d4_reproducibility_checklist.md)检查别人能否重做。

**业务指标归因：** 从[项目问题](week07-project2-business-analysis/d1_project2_plan.md)进入，[分渠道取数模板](week07-project2-business-analysis/d2_project2_queries.sql)按日汇总活跃用户和收入、按收入排名；[报告模板](week07-project2-business-analysis/d5_project2_report.md)把 SQL 证据与归因限制分开。查询中的 `your_schema.events` 是占位符；先映射自己的数据表，并根据数据库方言调整日期区间。

周目录保存练习与模板；[项目索引](projects/README.md)预留作品入口，并非两份已交付的真实业务报告。[共享目录](shared/)集中保存数据字典、数据来源记录和查询日志；按[DataGrip 工作流](docs/DATAGRIP_WORKFLOW.md)配置自己的连接，不提交数据库密码或私有数据。当前仓库没有独立的许可证文件。
