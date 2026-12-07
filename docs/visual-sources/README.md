# 首页图件与核验

- `docs/media/workbook-cover.svg` 是可直接编辑的封面源；`docs/media/learning-roadmap.svg` 将[九周学习计划](../../LEARNING_PLAN.md)合并为三个阅读阶段，不表示任务完成率。
- `docs/media/join-worksheet.svg` 从[连接练习](../../week01-pandas/d4_joins.py)的两个 DataFrame 生成。仓库根目录运行 `python docs/visual-sources/build_join_example.py`，需要 pandas。生成器检查两表键都唯一，否则停止，避免把“用户数”和“行数”混为一谈。
- 实跑输出为 inner 2 行、left 3 行、outer 4 行。生成器再次运行得到相同 SVG 字节。未配置外部数据库，未声称运行 SQL 模板、执行九周全部练习或完成两个业务项目。

**渲染检查。** 用 Pandoc 的 GitHub-Flavored Markdown 读取器及本机 Edge 在 1040 和 375 CSS 像素下分别渲染浅色与深色版本。四张页面均无横向页面溢出，三幅图片均加载；按实际边界框和字体回退检查三份 SVG 的文字后复看截图。首页 31 个链接/图片引用（含 5 个页内跳转）按大小写核对。新版本未发布到 GitHub，属于本地等效预览，不是线上页面验收。

[查看四种模式的真实截图摘录](render-proof.webp) · [返回首页](../../README.md)
