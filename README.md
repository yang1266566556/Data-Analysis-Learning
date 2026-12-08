<picture>
  <source media="(max-width: 600px)" srcset="docs/media/workbook-native-mobile.svg">
  <img src="docs/media/workbook-native.svg" alt="数据分析练习册。两张卡片来自练习的订单和用户资料：前者有用户 101、102、103，后者有 101、102、104。" width="100%">
</picture>

# 数据分析练习册

从一个小问题开始：**三笔订单，为什么合表之后只剩两行？** 这份九周工作手册从可亲手验证的样例出发，逐步练到 SQL 取数、指标解释、统计判断和写报告。每一站都有仓库内的练习或模板，不用先注册课程。

[做第一道题](#让订单一行不丢) · [找本周入口](#九周学习地图) · [挑一个交付练习](#最后交出什么)

## 让订单一行不丢

订单表有用户 **101、102、103**，用户表有 **101、102、104**。如果你要保留所有订单，又不想凭空生成一笔 104 的订单，应选 `inner`、`left` 还是 `outer`？

```bash
python -m pip install pandas
python week01-pandas/d4_joins.py
```

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/media/join-worksheet.svg">
  <img src="docs/media/join-comparison.gif" alt="真实教学样例的三种合表结果：内连接两行、左连接三行、全外连接四行。" width="720">
</picture>

[静态对照图](docs/media/join-worksheet.svg) · [原练习脚本](week01-pandas/d4_joins.py) · [动画生成源](docs/visual-sources/build_join_replay.py)

<details>
<summary>展开答案：三行分别去了哪里？</summary>

选择 **左连接**，并以订单表为左表。101 和 102 匹配到资料；103 保留，城市为空。内连接丢掉了 103，而全外连接还把 104 的资料加进结果。

| 连接 | 输出行数 | 保留了谁 |
| --- | ---: | --- |
| inner | 2 | 两边都有的 101、102 |
| left | 3 | 全部订单；103 的城市缺失 |
| outer | 4 | 两表的键；104 没有订单 |

这个教学样例中双方键均唯一。实际数据如有重复键，合表后可能出现一对多或多对多扩展；先检查键，不要把“左连接后三行”当通则。

</details>

## 九周学习地图

![九站路线：Pandas、SQL、指标、A/B、统计、报告、归因、讲解、复盘。数字表示推荐学习顺序，不代表进度。](docs/media/nine-stop-route.svg)

**起步站 · 让数据说得清。** 从 [W01 分组与连接](week01-pandas/README.md) 出发，转入 [W02 SQL 与 DataGrip](week02-sql-datagrip/README.md)，再到 [W03 可视化与指标](week03-python-visualization-metrics/README.md)。通关自测：能不能解释[漏斗与留存练习](week03-python-visualization-metrics/d5_funnel_retention.py)中分母是上一步还是起点？

**项目站 · 把判断留给证据。** [W04 A/B 检验](week04-ab-testing/README.md) → [W05 统计分析](week05-project1-statistics/README.md) → [W06 报告](week06-project1-report/README.md) → [W07 指标归因](week07-project2-business-analysis/README.md)。先说清问题，再决定如何取数、比较和解释。

**表达站 · 让别人复做一次。** 用 [W08 讲解与面试练习](week08-resume-interview/README.md) 组织方法和局限，在 [W09 复盘](week09-application-review/README.md) 记录该怎样调整。[完整计划](LEARNING_PLAN.md) · [学习日志](shared/learning_log.md)

## 最后交出什么

| 挑战 | 练习入口 | 验收动作 |
| --- | --- | --- |
| 电商行为分析 | [研究计划](week04-ab-testing/d5_project1_plan.md) → [报告提纲](week06-project1-report/d3_project1_full_report.md) | 用[复现清单](week06-project1-report/d4_reproducibility_checklist.md)检查别人能否重做 |
| 渠道指标归因 | [分析问题](week07-project2-business-analysis/d1_project2_plan.md) → [取数 SQL](week07-project2-business-analysis/d2_project2_queries.sql) | 在[报告模板](week07-project2-business-analysis/d5_project2_report.md)中区分事实、假设与限制 |

这些是学习路径和项目模板，不是已经完成的真实业务业绩。`your_schema.events` 是数据库占位符；换成自己的表，并按方言核对日期条件。数据字典、来源记录和查询日志在[共享目录](shared/)；[连接说明](docs/DATAGRIP_WORKFLOW.md)不需要你提交数据库密码。当前仓库没有独立许可证文件。
