---
name: method-paper-reader
description: 面向社会科学方法论论文（特别是政治学中的方法论贡献论文）的精读与复现助手。当用户提供论文 PDF/epub/链接要求"读这篇方法论文""精读""整理方法论文献""做方法论文阅读笔记"（method reading note），或要求"复现方法""评估方法可复现性"（method replication）时使用。产出结构化 JSON（受 Schema 约束）并渲染为 Obsidian 笔记：方法论阅读笔记写入 Method Notes，方法复现报告写入 Method Replication Report，自动截取文中图表，笔记间建立双向链接。
---

# method-paper-reader

将方法论论文转化为 **结构化 JSON（唯一事实源）+ Obsidian Markdown（阅读呈现）**：
方法论阅读笔记（Method Reading Note）与方法复现报告（Method Replication Report）。

## 0. 第一步：路由判断

根据用户输入判断启用哪条工作流，**先判断、后动手**：

| 用户输入 | 路由 |
|----|----|
| 仅论文（PDF/epub/链接），要求阅读/精读/整理 | 工作流 A；完成后**询问**是否需要复现报告 |
| 论文 + 复现材料（代码/数据/replication package） | 工作流 A + B 都执行 |
| 论文，要求复现，但未附复现材料 | 检索该文公开复现材料（APSR/AJPS/JoP/PA 期刊、openICPSR、Harvard Dataverse、OSF、GitHub）；找到则 A + B，找不到则仅 A，并在笔记中注明"无可用复现材料" |
| 仅复现材料 | 工作流 B；**询问**是否补做精读笔记 |
| 用户要求写入 Obsidian 库 | 套用第 2 节目录与命名约定 |

**方法论论文判定**（决策 9 — `assets/prompts/contribution_focus_router.md`）：

- **方法论文**（适用本 skill）：以"新方法 / 新评估 / 新流程 / 新估计"为**首要贡献**的论文
  - `contribution_focus: ["new_method", "new_evaluation", "new_process", "new_estimate"]` 中任一
  - 通常含 Theorem / Proposition / Lemma + Simulation + 1-N 个 Empirical Illustration
- **非方法论文**（fallback）：
  - 经验论文（仅应用既有方法做实证发现）→ `quant-paper-reader` 或 `qual-paper-reader`
  - 纯综述 / 教科书章节 / 评论文 → 通用文献笔记
  - 纯软件工具论文（仅开发 R/Python 包，无方法论创新）→ 通用工具笔记
  - 纯理论建模（无新方法）→ 提示用户

**判定方法**：用 `assets/prompts/contribution_focus_router.md` 的 LLM prompt，让模型读 PDF 首页 + 摘要 + 章节标题后给 `contribution_focus: [...]` + `one_sentence_evidence` + `confidence`。结果展示给用户，**用户回车确认**（决策 9 方案 C）：

- 用户回车 → 进入工作流 A
- 用户修改 → 改 focus 后进入工作流 A
- 用户按其他键 → 触发 fallback

**提前终止条件**（决策 9 + 用户明示）：

- `contribution_focus = other` 且 `confidence = high` → **提示改用 qual/quant**，提前终止
- `confidence = low` → 再读一节重判；仍 low → 提示用户手动选 skill
- 用户坚持 method → 警告一次后强制进入工作流 A

## 1. 产出总原则：JSON 优先，渲染为 MD

**任何笔记/报告都不得直接手写 MD 定稿**，必须走以下管线：

```
阅读/分析论文 + (复现材料)
  → 1. 将结论写入结构化 JSON(必须符合 schemas/ 中对应 JSON Schema)
  → 2. 校验 JSON:render_note.py 内置迷你校验器
  → 3. 运行 render_note.py + 对应模板,渲染为 MD
  → 4. JSON 与 MD 一并写入 vault;JSON 供复查/再渲染/跨 Agent 接续,MD 供阅读
```

- 一篇笔记 = 一个 JSON 文件（存 `Data/`）+ 一个 MD 文件
- 列表型中间产物用 **JSONL**（每行一条 JSON 记录）
- 写作自由度分级：文件命名、frontmatter、目录结构、JSON 字段 = **严格遵守**（脚本强制）
- 各章节正文写作 = 模板引导下的自由写作；新方法说明的字段选择（长篇 5+1 vs 短篇 3+1）= 长度阈值自动切换

## 2. Vault 目录与命名约定

```
Automatic Reading/
├── Method Notes/                  # 工作流 A 输出(MD + JSON,本 skill 专属)
├── Method Replication Report/     # 工作流 B 输出(MD + JSON,本 skill 专属)
├── Attachments/<citekey>/         # 图表截取 PNG
└── Data/                          # JSON/JSONL 中间产物
```

- **与 qual/quant 不共享目录**：本 skill 写入 `Method Notes/` 与 `Method Replication Report/`，不与 `Reading Notes/` / `Replication Report/` 混用（决策 U1）
- 写入位置强制：只要本机探测到 Obsidian vault，笔记、报告、附件与 JSON **必须写入 vault 的上述目录**（缺失的子目录自动创建）
- 仅当用户**明确表示**"不要动 Obsidian"时，才降级到当前工作目录的同名结构
- **citekey**：authoryear 小写（APSR 风格，兼容 Zotero Better BibTeX），如 `fu2026`
- **MD 文件名**：`第一作者姓氏_年份_标题_方法论阅读笔记.md` / `..._方法复现报告.md`；标题取前 10 字符
- **frontmatter 字段**（render_note.py 自动生成）：
  ```
  citekey / title / authors / year / venue / doi / methods / contribution_focus /
  tags / status / rating / related / replication_link / created / updated
  ```
- **status 生命周期**：`未读 → 在读 → 已读 → 已复现`（decision 11 + U13：full mode → "已复现"；partial / docs-only → "已读"）
- **语言（中英混杂治理）**：中文笔记。关键/难译术语**首次出现**写"中文译名（英文原文）"（全角括号），后文用中文译名或已引入的通行缩写（如 HTE、CATE、TRACE）；**禁止裸英文充当句子成分**。译名以 `references/terminology-glossary.md` 为准；代码/包/产品名（pwtest、GPT-4o、Langchain、R、CHES 等）与作者自创估计量专名保留原文不译
- **公式与变量**：正文中的公式、变量、带下标符号一律 LaTeX 化——行内 `$…$`、独立公式 `$$…$$`（如 `$X_k$`、`$R^2$`、`$M_{11}$`；估计量带参形式如 `$\mathrm{TRACE}(0)$`、`$\mathrm{CATE}_Y(X_k = x)$` 入数学模式）；**例外**：货币金额（如 $200/月）保持纯文本，不进数学模式
- **图表化**：`mechanism_logical` / `procedure` 含步骤或分支结构时，分别配可选字段 `mechanism_mermaid` / `procedure_mermaid`（mermaid 源码、不含 ``` 围栏，模板外包）；`practical_guidelines` 渲染为 `> [!tip]` callout，3–8 条、总 300–900 字
- **标点**：全角标点（，。；：、""()——?!）；半角标点只允许在英文引用、页码、文件路径
- **篇幅**：
  - 阅读笔记正文 1500–7000 字（用户指定，默认 6000），按 7 段篇幅分配（方案 C：方法-设计双峰）
  - 证明附录 300–1500 字（用户指定，默认 800），**单条证明硬上限 2000 字**（决策 12）
  - 复现报告不设字数上限，以覆盖完整程度为验收标准
- **「我的阅读感受」占位区**（qual/quant 同款）：Agent 不代写，render_note.py 自动保留用户手写内容

## 3. 工作流 A：方法论阅读笔记

```
0.  前置检查:按第 8 节确认 PyMuPDF + Obsidian vault + Zotero/.bib
0.5 询问正文长度(1500–7000,默认 6000)、附录长度(300–1500,默认 800)、
    practical_guidelines 规格(3–8 条、总 300–900 字,[!tip] callout 渲染)
1.  全文抽取:extract_paper.py → <stem>_paper.md(每页页码标记)+ <stem>_paper_meta.json(建议存 Data/;扫描件走 OCR 回退,页码偏移用 --offset)
2.  路由 + contribution_focus 确认(见第 0 节)
3.  结构化精读:按 reading-guide.md 三遍阅读法
    第一遍:速读 → 填 motivation / research_question / contribution_focus
    第二遍:精读 → 填 literature_review / method_explanation / research_design / results / conclusion
            method_explanation 按决策 5:
              - 字数 > 3000 → 五字段 + practical_guidelines
              - 字数 ≤ 3000 → 三字段 + practical_guidelines
            research_design 按决策 3:
              - 字数 > 3000 → interface + procedure + design_rationale
              - 字数 ≤ 3000 → interface + procedure
            results 按决策 1+7:篇幅轻(10%)、以图为主
    第三遍:核对页码、图号、citation
4.  图表截取:extract_figures.py 两轮法 → Data/<citekey>_figures.jsonl + Attachments/<citekey>/*.png
5.  证明附录生成(决策 6/12/13):
    主调用:assets/prompts/proof_explainer.md
    - 检测作者 Theorem/Proposition/Lemma/Remark 数量
    - 顶层生成 TOC 索引({label, type, anchor, page} 列表)
    - 每条 block:decision 13 的 B 结构化对象
    - 单条 explanation 硬上限 2000 字
    - 附录总长不强制 1500 封顶(按内容自适应,可达 3000-5000 字)
    - 全部写入 JSON 的 proof_appendix.{toc, blocks} 字段
    降级调用(决策 4 C 方案):
    - 当 LLM 自评 confidence < 0.6 或 prompt 内置"复杂证明"关键词 ≥ 3 次
    - 调用 fetch_proof_subskill.py → 外部 proof skill
    - 外部 skill 当前为 stub,实现阶段需 clone GitHub 借鉴资源
6.  填写 JSON:对照 schemas/reading-note.schema.json
7.  渲染:render_note.py + assets/templates/reading-note.md
8.  写入 vault:Automatic Reading/Method Notes/<citekey>_方法论阅读笔记.md
9.  自动生成「我的阅读感受」占位
10. 询问:是否生成复现报告(默认 yes) → 进入工作流 B
```

## 4. 工作流 B：方法复现报告

```
0.  前置:必须已生成对应阅读笔记(保证 citekey 一致)
1.  复现材料获取(决策 2 + 11):
    a. 用户已附材料 → 直接进入 2
    b. 用户未附材料 → 主动检索:APSR/AJPS/JoP/PA 期刊 replication archive、
       openICPSR、Harvard Dataverse、OSF、GitHub
    c. 找到 → **第 1c 步先展示包大小**(如 Bicalho 893MB),警告用户后下载
       找不到 → mode = "docs-only"
2.  复现包可复现性评估(决策 11):
    [脚本] python3 scripts/scan_replication.py both <package_root> --out <scan.json>
    - 硬规则:包大小 / 代码完整性 / LLM API 关键词扫描 / 商业软件依赖
    - 输出:{mode, missing, blockers, suggest_actions}
    [LLM] assets/prompts/assess_replicability.md
    - 软判断:README 质量 / 代码可读性 / warning_flags
    ↓
    [展示给用户,等待确认]
    - 用户回车 → 用建议 mode
    - 用户修改 → 手动改 mode
3.  按 mode 执行(决策 10 + 11):
    3a. Full:跑所有 simulation + illustration
    3b. Partial:跑"能跑的部分"(如 Benoit 只跑 .rds 对照,跳过 LLM API)
    3c. Docs-only:跳过 simulation/illustration,只生成"复现包概览 + 环境 + 链接"
    3d. Skip:用户主动跳过
4.  仿真复现:
    [脚本] python3 scripts/run_replication.py plan <package_root> --scan Data/<citekey>_scan.json --mode <mode> → 运行清单
    - 准备隔离环境(venv / conda)
    - Agent 按清单逐脚本执行作者每个 simulation 脚本,并记录结果
    - 记录:环境(语言 + 包版本 + 随机种子 + 运行时长)、输出
    - 对照:作者论文/附录里 simulation 表/图
5.  经验例证复现:同 4 的 plan 命令(一次生成含 simulation + illustration 的清单)
    - 同 4 结构,目标是跑 author 提供的 illustration code
    - 多个 illustration 时按"primary > secondary > skipped"优先级
6.  写 JSON:对照 schemas/replication-report.schema.json
    顶层字段:mode + 四个块(overview / environment /
    simulation_results / illustration_results)
    + proof_link(指向阅读笔记附录)
    - 每条结果登记 figures[]({file, caption, source}),不只报成败;
      图源四选一:本次复现产出 / 作者原版输出 / 原文截图 / 补充材料截图
    - 诚实性铁律:executed/output/environment/comparison 必须与磁盘证据一致;
      未实际执行一律如实标 skipped 或 docs-only,禁止虚构输出路径与环境
7.  渲染:render_note.py + assets/templates/replication-report.md
8.  写入 vault:Automatic Reading/Method Replication Report/<citekey>_方法复现报告.md
9.  互链:
    - 阅读笔记 frontmatter 加 `replication_link: [[<citekey>_方法复现报告]]`
    - 复现报告头部加 `> 对应阅读笔记:[[<citekey>_方法论阅读笔记]]`
    - 复现报告加 `> 数理证明讲解:[[<citekey>_方法论阅读笔记#证明附录]]`
10. 更新 status:full → "已复现";partial / docs-only → "已读"
```

**证明讲解不在复现报告里重写**（决策 10 块 5）——证明讲解在阅读笔记附录；复现报告只链回。

## 5. 与 qual/quant 技能的关键差异

| 维度 | method-paper-reader | qual / quant |
|---|---|---|
| 适用论文 | 方法论贡献为主 | 经验研究 |
| 阅读笔记目录 | `Method Notes/` | `Reading Notes/` |
| 复现/评估报告目录 | `Method Replication Report/` | `Replication Report/` / `Argument Evaluation/` |
| 证明附录 | ✓（TOC + blocks，决策 12-13） | n/a |
| 复现模式 | Full / Partial / Docs-only 三模式 | Full only |
| `research_design` 内容 | 输入/输出 + 步骤 + 设计意图对比 | 数据 + 识别策略 + 估计 |
| 篇幅分配 | 方法-设计双峰（32% + 20%） | 案例分析（32%）或识别策略（~15%） |
| 贡献类型 schema | `new_method / new_evaluation / new_process / new_estimate` | n/a |

## 6. references 加载时机

| 文件 | 何时读 |
|---|---|
| `references/obsidian-conventions.md` | 首次写 vault 前（与 qual/quant 共享） |
| `references/terminology-glossary.md` | 写中文正文前（术语首现"中文（英文）"的译名规范表） |
| `references/reading-guide.md` | 工作流 A 精读前 |
| `references/replication-guide.md` | 工作流 B 复现前 |
| `references/methods-econometrics.md` | 涉及计量方法时（DID / IV / RDD / 面板 / 匹配 / 合成控制 / 事件研究） |
| `references/methods-bigdata.md` | 涉及文本分析 / 机器学习 / 网络数据时 |
| `references/methods-simulation.md` | 涉及结构估计 / 校准 / ABM / 反事实模拟时 |
| `references/methods-methodology.md` | 路由判断 + 字段填写时参考（4 类贡献类型学） |

方法库按需加载，只读与本文相关的方法条目，不要一次全部读入。

## 7. 多 Agent 兼容性

- 本 skill 只用通用动作描述（读文件、运行脚本、搜索），不依赖任何 Agent 私有工具
- 脚本仅用 Python 3 标准库；例外：`extract_paper.py` 与 `extract_figures.py` 依赖 PyMuPDF（可选）
- 无状态：进度落在 JSON 与 MD 的 frontmatter（status 字段），任何 Agent 可从文件接续
- 渲染脚本支持幂等：同一 JSON 重复渲染覆盖同一 MD，人工对 MD 的改动会在再渲染时丢失——要改内容就改 JSON，再重新渲染

## 8. 环境与依赖前置检查（任务开始时逐项确认）

进入工作流 A/B 之前，先检查以下依赖是否就绪；**任何安装动作都必须先经用户批准**。

1. **PDF 解析依赖**：图表截取与全文抽取依赖 PyMuPDF；扫描版论文的 OCR 回退依赖系统 tesseract 与 Python 包 pytesseract。缺失时脚本给出安装提示。

2. **Zotero 与 Obsidian 的准备**：
   - **Zotero**：citekey 以 Zotero Better BibTeX 为准。若用户可提供 .bib 或条目信息，优先据以确定 citekey 与元数据。
   - **Obsidian vault 定位**（按优先级依次尝试）：
     - a) 自动探测：macOS `~/Library/Application Support/obsidian/obsidian.json`
     - b) 探测失败时向用户确认 vault 根目录
     - c) 仅当用户**明确表示**"不要动 Obsidian"时，才写入当前工作目录的 `Automatic Reading/` 同名结构
     - d) 确认后检查 vault 内是否存在 `Method Notes/`、`Method Replication Report/`、`Attachments/`、`Data/` 四个子目录，缺失则自动创建

3. **代码语言与运行工具**：扫描复现包后确认主语言栈（R / Python / Stata / Julia / MATLAB / 混合）。本机没有对应工具时，**询问用户三选一**：用户自行安装 / 由 Agent 代为安装（需批准）/ 改用等效替代语言重写复现管线；不擅自决定。

4. **依赖包的安装**：运行所需的各种 package 缺失时，先告知用户要装什么、装在哪，取得批准后再装；并询问用户偏好**隔离环境**（推荐，venv/conda/renv）还是**全局安装**。

5. **巨型包警告**（决策 11）：复现包 > 100 MB 时主动警告用户；> 500 MB 时强烈建议只下载核心部分。
