# Obsidian 库约定

> 何时加载本文件：首次向 vault 写入任何文件之前；之后每次写入前如不确定约定可重查对应小节。
> 本文件是 vault 侧所有命名、字段、链接、排版约定的唯一标准，与 SKILL.md 第 2 节一致；
> 如有冲突，以本文件为准。

## 1. 目录结构

```
Automatic Reading/
├── Method Notes/                # 方法论阅读笔记 MD(工作流 A 输出,本 skill 专属)
├── Method Replication Report/   # 方法复现报告 MD(工作流 B 输出,本 skill 专属)
├── Attachments/<citekey>/       # 图表截取 PNG,按 citekey 分目录
└── Data/                        # 结构化中间产物(JSON/JSONL)
```

`Data/` 内的文件：

| 文件 | 内容 |
|---|---|
| `<citekey>_note.json` | 方法论阅读笔记结构化事实源（受 reading-note.schema.json 约束） |
| `<citekey>_replication.json` | 方法复现报告结构化事实源（受 replication-report.schema.json 约束） |
| `<citekey>_scan.json` | 复现包扫描与可复现性评估输出（scan_replication.py） |
| `<citekey>_figures.jsonl` | 图表清单：label、type、page、bbox、caption、file |

**与 qual/quant 不共享目录**（决策 U1）：本 skill 写入 `Method Notes/` 与
`Method Replication Report/`，不与 quant 的 `Reading Notes/` / `Replication Report/`
或 qual 的 `Reading Notes/` / `Argument Evaluation/` 混排。citekey 规则全库一致，
跨技能互链仍通过 wikilink 实现（如方法笔记的"文献网络"可链向定量经验笔记）。

### 写入位置强制

上述目录位于 **vault 根目录**。只要本机探测到 Obsidian vault，笔记、报告、
附件与 JSON 一律写入 vault 的 `Automatic Reading/` 对应子目录（缺失时自动创建），
**不得只留在工作目录或技能目录内**。vault 定位方法见 SKILL.md 第 8 节：
读取 Obsidian 配置文件，当前打开的 vault 优先；探测到多个 vault 无法确定时
列出选项询问用户，不得自行猜测。仅当用户**明确表示**“不要动 Obsidian”时，
才降级写入当前工作目录下的同名结构。

## 2. 命名规则

- **citekey**：authoryear 小写（APSR 风格，兼容 Zotero Better BibTeX），如 `fu2026`；
  同作者同年加字母后缀 `fu2026a`；有 .bib/Zotero 时以其 citekey 为准，不另造。
- **笔记 MD**：`第一作者姓氏_年份_标题_方法论阅读笔记.md`
- **报告 MD**：`第一作者姓氏_年份_标题_方法复现报告.md`
- 标题部分：英文取前 10 个字符（含空格），中文用全题；去除 `/`、`:` 等文件系统非法字符。
- **附件 PNG**：`fig1.png`、`table2.png`、`sim1.png` 等，由 extract_figures.py
  按 label 自动生成；存放在 `Attachments/<citekey>/` 下。

## 3. frontmatter 字段

笔记（渲染脚本自动生成，人工不要手改 MD 的 frontmatter，改 JSON 后重新渲染）：

| 字段 | 类型 | 说明 |
|---|---|---|
| citekey | string | 见命名规则 |
| title | string | 论文原标题 |
| authors | list | `姓, 名` 格式 |
| year | int | |
| venue | string | 期刊或工作论文系列 |
| doi | string | |
| methods | list | 方法标签，见第 6 节 |
| contribution_focus | list | 贡献类型：`new_method` / `new_evaluation` / `new_process` / `new_estimate` |
| tags | list | 主题标签 |
| status | enum | `未读` / `在读` / `已读` / `已复现` |
| rating | int/null | 1–5 |
| related | list | wikilink 列表，与 related_works 对应 |
| replication_link | wikilink/null | 对应方法复现报告的链接 |
| created / updated | date | YYYY-MM-DD |

报告额外字段：`mode`（full / partial / docs-only / skip）、`package_size_mb`、
`note_link`、`proof_link`；报告头部以块引 `> 对应阅读笔记：[[笔记名]]` 回链。

**status 生命周期**：`未读 → 在读 → 已读 → 已复现`；完成复现报告后按模式回写笔记
status：full mode → `已复现`，partial / docs-only → `已读`。这是跨 Agent 接续工作
的状态依据。

## 4. 双链与文献网络

- 笔记 ↔ 报告：互链。笔记 frontmatter `replication_link: [[报告名]]`，正文末渲染
  “方法复现报告”一节；报告头部用 `> 对应阅读笔记：[[笔记名]]`，并以
  `> 数理证明讲解：[[笔记名#证明附录]]` 链回证明附录；
- 文献网络：笔记“文献网络”一节逐条写 `[[citekey]] — 关系：说明`，
  关系枚举：`本文引用` / `引用本文` / `同议题` / `方法相同` / `其他`；
- 链接目标一律使用文件名（不带 .md），不写相对路径，依赖 Obsidian 全库解析；
- 新建笔记时，应搜索 vault 已有笔记，把真实存在的相关笔记链入；不要虚构链接目标。

## 5. 图表嵌入与排版

- 图表嵌入：`![[Attachments/citekey/fig1.png]]`——Obsidian 的 wikilink 路径
  一律相对 **vault 根目录**，笔记在 `Method Notes/` 下也必须写全
  `Attachments/` 前缀，否则链接解析失败（JSON 中 figures 的 `file` 字段与
  results 块内的 `figure_file` 字段同样遵守此规则）；同一张图在 JSON 的
  `figures[]` 与 `results.blocks[].figure_file` 中重复登记时，渲染器自动去重，
  保留首次出现；
- 原文引文用 `>` 块引呈现，引文后紧跟页码标注（p. 187）；
- 方法机制、数据流与论点示意图：Mermaid，写在 ` ```mermaid ` 围栏内；
- 笔记正文不使用任何提示性 Callout，例外有三：标题下方的「我的阅读感受」
  占位区（`> [!note]`，由模板自动渲染，供用户手写个人感受，**Agent 不得代写**、
  不计入正文字数；重新渲染时 render_note.py 自动保留其中已填写的用户内容），
  证明附录顶部的 `> [!warning]`（标注讲解由 LLM 生成、需回原文核对），
  以及新方法说明内的实际运用指南要点（`> [!tip]`，practical_guidelines 由模板渲染入框）；
  摘要只保留中文版（英文摘要仅存 JSON 不渲染）；
- 图表按内容归入对应章节（方法框架图放新方法说明、仿真结果图放结果），
  不集中单列；
- 复现报告的图表必须逐张登记并标图源（结果条目 `figures[]` 的 `source`）：
  `本次复现产出` / `作者原版输出` / `原文截图` / `补充材料截图` 四选一，
  `caption` 给一句话说明（含与原文的关键数字对照）；不只报成败；
- 陈列型内容（假设、范围条件）用无序列表；**步骤类内容（实施流程、方法逻辑）
  优先 mermaid 流程图**（JSON 的 `mechanism_mermaid` / `procedure_mermaid` 字段，
  模板渲染为 ` ```mermaid ` 围栏），文字步骤并存；叙述型内容一律连续段落
  并分自然段，关键概念与核心论断 **加粗**；术语首现"中文译名（英文原文）"，
  确无通行译名才用 *斜体* 原文（见 reading-guide §0 规则 2/8）；
- 全角标点（，。；：、“”——）；`「」` 必须成对使用（前引 `「`、后引 `」`，
  不得两律用同一符号）；半角标点只允许出现在英文引用、页码、文件路径与公式中。

## 6. 标签规范

- `methods`：方法标签，尽量从方法库条目名选取——
  `references/methods-methodology.md`（4 类贡献类型学）、
  `references/methods-econometrics.md`（DID / IV / RDD / 面板 / 匹配等）、
  `references/methods-bigdata.md`（文本分析 / 机器学习 / 网络数据）、
  `references/methods-simulation.md`（结构估计 / 校准 / ABM / 反事实模拟）；
  一文多方法全部列出，主方法在前；**贡献类型只写在 `contribution_focus`，
  不得混入 `methods`（不加 `contribution_focus:` 前缀）**；
- `tags`：研究主题标签，中文，2–5 个，如 `异质性处理效应`、`因果推断`、`后处理变量`；
- 标签不复数化、不中英重复，保证全库一致，便于 Dataview/图谱聚合。

## 7. JSON 与 MD 的同步纪律

- MD 由 JSON 渲染而来，**再渲染会覆盖人工对 MD 的修改**；要改内容，改 JSON 后重新渲染；
- JSON 是唯一事实源：任何 Agent 接续工作时，先读 `Data/` 下的 JSON 恢复上下文，
  而不是重读 PDF；
- figures.jsonl 中的 bbox 等坐标信息保留在 JSONL，汇总后才进入 MD；
- 渲染前 render_note.py 会执行 schema 校验与 lint（证明目录 TOC 与 blocks 锚点
  一致性、关键词结构、`「」` 配对等）；校验或 lint 报错时先修 JSON 再渲染，
  不得绕过。
