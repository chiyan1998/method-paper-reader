# method-paper-reader

面向社会科学方法论论文（特别是政治学中的方法论贡献论文）的 **精读与复现助手**。

**本技能不能替代真实的阅读**——它产出的是结构化笔记与复现报告，不是论文本身的理解。所有产出都以用户亲自阅读原文为前提，引用与页码必须回到原文核对。

---

## 元信息

| 项目 | 内容 |
|------|------|
| **开发者** | Justin Lin |
| **版本** | v1.1 |
| **上次更新** | 2026-08-28 |
| **联系方式** | lyz4ayu@stu.pku.edu.cn |
| **适用学科** | 政治学（首选）、经济学（计量/经验）、社会学（量化方法论）、传播学（量化方法论）的方法论贡献论文 |
| **许可证** | MIT |

---

## 用途与适用场景

本 skill 将一篇方法论论文转化为一一对应的 **结构化 JSON（唯一事实源）+ Obsidian Markdown（阅读呈现）**，产出两类笔记：

| 产出 | 内容 | 触发条件 |
|------|------|---------|
| **方法论阅读笔记** | 研究动机、文献综述、新方法说明（32%）、研究设计（20%）、结果（10%）、结论、证明附录（TOC + blocks）—— 重点"新方法说明 + 研究设计"双峰 | 用户提供论文 PDF / epub / 链接，要求"读这篇方法论文""精读""整理方法论文献""做方法论文阅读笔记" |
| **方法复现报告** | 复现包概览、环境与方法、仿真复现、经验例证复现（conditional）—— 按 Full / Partial / Docs-only 三模式 | 用户提供论文 + 复现材料（代码/数据/replication package），要求"复现方法""评估方法可复现性" |

**适用方法论贡献类型**（决策 8）：

- **new_method**：新方法（estimator / test / procedure）
- **new_evaluation**：新评估方式（diagnostic / benchmark / falsification test）
- **new_process**：新流程 / workflow（端到端 pipeline + R/Python 包）
- **new_estimate**：新估计（新 point estimator / 区间估计）

**不适用**（fallback 到其他 skill）：

- 经验论文（仅应用既有方法做实证发现）→ `quant-paper-reader` 或 `qual-paper-reader`
- 纯综述 / 教科书章节 / 评论文 → 通用文献笔记
- 纯软件工具论文（仅开发包）→ 通用工具笔记

---

## 适用的 AI Agent

本 skill 遵循通用的 Agent Skills 规范（`SKILL.md` + YAML frontmatter），可在以下 agent 系列安装：

| Agent | 安装目录 |
|-------|---------|
| **Claude Code**（Claude 系列） | `~/.claude/skills/method-paper-reader/` |
| **Codex CLI**（Codex 系列） | `~/.codex/skills/method-paper-reader/` |
| **Qoder** | `~/.qoder-cn/skills/method-paper-reader/`（个人）或项目内 `.qoder/skills/` |

Agent 需要具备的能力（均为通用能力，无私有工具依赖）：

- 读取 PDF / Markdown / JSON 文件
- 运行 Python 脚本（`scripts/` 目录下的渲染与图表截取工具）
- 向 Obsidian vault 写入文件

**Agent 无需任何私有工具**——所有操作通过通用文件读写与命令执行完成。多 Agent 可共享同一 vault（状态记录在 JSON 的 `status` 字段中）。

---

## 使用前的注意事项

### 1. 依赖安装

| 依赖 | 用途 | 安装方式 |
|------|------|---------|
| **Python 3.10+** | 渲染脚本、全文抽取、图表截取 | 标准安装 |
| **PyMuPDF**（fitz） | 论文 PDF 全文抽取（`extract_paper.py`）与图表截取（`extract_figures.py`） | `pip install pymupdf` |
| **pdf2image + pytesseract**（可选） | 扫描版 PDF 的 OCR 回退 | `pip install pdf2image pytesseract`；系统另需 tesseract 与 poppler（macOS：`brew install tesseract poppler`，中文论文另需 chi_sim 语言包） |

`render_note.py` 与 `init_note.py` 仅使用 Python 3 标准库；OCR 依赖仅在 PDF 为纯图片扫描版时需要。

### 2. 提示词触发

在对话中输入以下类型的关键词即可触发本 skill（无需 `/` 前缀）：

- `读这篇方法论文` / `精读方法论文` / `整理方法论文献` / `做方法论文阅读笔记` → 工作流 A
- `复现方法` / `评估方法可复现性` / `跑这篇方法论文的代码` → 工作流 B
- 同时要求精读与复现 → 自动执行 A + B
- `/method-paper-reader` → 手动调用

### 3. 需要准备的文件与工具

**至少需要**：

- 论文 PDF 文件（或可访问的 DOI / URL）
- Obsidian vault（或让 skill 在项目目录下自动创建 `Automatic Reading/` 结构）

**推荐但非必须**：

- Zotero + Better BibTeX 插件（用于自动确定 citekey）
- Obsidian（本 skill 产出的 MD 在 Obsidian 中体验最佳——wikilink 解析、图谱视图、Dataview 查询均开箱即用）
- 复现材料包（代码 + 数据，作者通常在期刊 replication archive 提供）

### 4. 写入位置（vault 强制）

检测到 Obsidian vault 时（读取 `obsidian.json` 的 vault 列表，`open: true` 优先），**笔记与报告强制写入 vault**；仅当用户明确表示「不要动 Obsidian」时，才降级写入当前项目目录。产出写入 vault 根目录下的以下结构：

```
Automatic Reading/
├── Method Notes/                  # 方法论阅读笔记 MD（本 skill 专属）
├── Method Replication Report/     # 方法复现报告 MD（本 skill 专属）
├── Attachments/<citekey>/         # 图表截图 PNG（按论文分目录）
└── Data/                          # 结构化中间产物（JSON / JSONL）
```

**与 qual / quant 不共享目录**（决策 U1）：本 skill 产出在 `Method Notes/` 与 `Method Replication Report/`，不与 `Reading Notes/` / `Replication Report/` 混用。

### 5. 红线规则

- **所有笔记与报告必须经过 JSON → 校验 → 渲染的管线**，不得直接手写 MD 定稿
- **阅读笔记的引文、页码、Theorem 编号必须来自原文核对**，严禁凭记忆转述、严禁虚构出处
- **证明附录的讲解由 LLM 生成**——每条 theorem 块底部加"原文页码"链接，附录头部加 LLM 警告 callout
- **复现结果必须真实来自运行输出**；LLM 不得伪造仿真结果；跑不通的脚本必须如实记录失败原因
- **「我的阅读感受」占位区 Agent 不代写**，留给用户手写
- **复现包不修改**，仅复制到隔离环境运行
- **proof 不在复现报告里重写**——证明讲解在阅读笔记附录，复现报告只链回

### 6. 篇幅控制

- **精读笔记默认 6000 字**（5500–6500 浮动），skill 在生成前会**询问用户确认目标字数**；用户可在 **1500–7000 字**之间任意指定
- **证明附录 300–1500 字**（与正文分开指定），**单条证明硬上限 2000 字**
- 篇幅分配方案 C（**方法-设计双峰**）：
  - 新方法说明 32%（最重）
  - 研究设计 20%
  - 动机 + 综述 25%
  - 结果 10%（最轻，以图为主）
  - 结论 8%
  - 前言 5%
- 篇幅 ≤ 3000 字触发简化模式：方法说明字段从 5+1 简化为 3+1（practical_guidelines 仍必填）；研究设计从 a+b+c 简化为 a+b
- 复现报告不设字数上限，以覆盖完整程度为验收标准

### 7. 复现模式（决策 11）

| 模式 | 触发条件 | 报告内容 |
|---|---|---|
| `full` | 有代码 + 有数据 + 包 < 100 MB + 无 LLM / HPC 依赖 | 全部四块齐全 |
| `partial` | 巨型包（> 100 MB） / LLM API 不可复现 / 缺数据 / 缺代码 | 跑"能跑的部分"，其余标 skipped |
| `docs-only` | 仅 README / Codebook，无任何可执行复现资源 | 仅复现包概览 |
| `skip` | 用户主动跳过 | 仅复现包概览 |

Agent 先用 `scan_replication.py assess` 硬规则扫描 + `assess_replicability.md` 软判断，给出建议 mode，**用户确认**后按 mode 执行。

---

## 文件清单

```
method-paper-reader/
├── SKILL.md                              # Skill 主文档（工作流定义与规则）
├── README.md                             # 本文件
├── schemas/
│   ├── reading-note.schema.json          # 精读笔记 JSON Schema（v1.0）
│   └── replication-report.schema.json    # 复现报告 JSON Schema（v1.0）
├── assets/
│   ├── templates/
│   │   ├── reading-note.md               # 精读笔记渲染模板（含证明附录 TOC）
│   │   └── replication-report.md         # 复现报告渲染模板（按 mode 切换）
│   └── prompts/
│       ├── contribution_focus_router.md  # 路由判断 prompt
│       ├── proof_explainer.md            # 证明讲解 prompt（含 2000 字硬上限）
│       └── assess_replicability.md       # 复现包评估 prompt
├── scripts/
│   ├── extract_paper.py                  # 论文 PDF 全文抽取
│   ├── extract_figures.py                # PDF 图表自动截取
│   ├── render_note.py                    # JSON 校验 + 渲染 → MD
│   ├── init_note.py                      # 生成精读笔记 JSON 骨架
│   ├── scan_replication.py               # 复现包扫描 + 可复现性评估（决策 11）
│   ├── run_replication.py                # 跑仿真 + illustration
│   └── fetch_proof_subskill.py           # 调用外部 proof skill 的 wrapper
├── references/
│   ├── obsidian-conventions.md           # Obsidian vault 命名、frontmatter、双链约定
│   ├── reading-guide.md                  # 方法论精读方法论 + 篇幅分配表
│   ├── replication-guide.md              # 方法复现报告写作指南（四块式 + 三模式）
│   ├── methods-econometrics.md           # 计量方法库（继承自 quant）
│   ├── methods-bigdata.md                # 文本分析 / ML 方法库（继承自 quant）
│   ├── methods-simulation.md             # 仿真方法库（继承自 quant）
│   ├── methods-methodology.md            # 方法论贡献类型学（4 类 + 案例库）
│   └── terminology-glossary.md           # 中英术语对照表（约 120 条，"中文（英文）"首现规则的工作表）
├── Data/                                 # 示例 JSON 源文件 + 图表附件（<citekey>_attachments/）
│   ├── fu2026_note.json                  # Fu 2026 跑一次产出的 JSON
│   ├── fu2026_replication.json
│   ├── hazlett2026_note.json
│   ├── hazlett2026_replication.json
│   ├── bicalho2026_note.json
│   ├── bicalho2026_replication.json
│   ├── benoit2025_note.json
│   └── benoit2025_replication.json
└── examples/                             # 示例产出（可直接阅读验证）
    ├── Fu_2026_Heterogeneous_方法论阅读笔记.md + 方法复现报告.md
    ├── Hazlett_2026_Post-Treatment_方法论阅读笔记.md + 方法复现报告.md
    ├── Bicalho_2026_Prognosis_方法论阅读笔记.md + 方法复现报告.md
    └── Benoit_2025_LLM_方法论阅读笔记.md + 方法复现报告.md
```

图表附件不在 examples/ 内：技能目录中位于 `Data/<citekey>_attachments/*.png`，
vault 中位于 `Automatic Reading/Attachments/<citekey>/`。

### 未入库的第三方材料

4 篇示例论文的 **原文 PDF 与复现包不随本仓库分发**（期刊版权 + 体积：最大的复现包约 907 MB，超出 GitHub 单文件上限）。如需重跑示例流程，请按下表自行获取后放入 `assets/`：

| 论文 | 原文 | 复现包 |
|------|------|--------|
| Fu (2026, *APSR*) | [doi.org/10.1017/S0003055426101580](https://doi.org/10.1017/S0003055426101580) | 同期刊 replication archive（`Fu2026Files`） |
| Hazlett (2026, *Political Analysis*) | [doi.org/10.1017/pan.2026.10047](https://doi.org/10.1017/pan.2026.10047) | 同期刊 replication archive（Code Ocean 胶囊） |
| Bicalho (2026, *Political Analysis*) | [doi.org/10.1017/pan.2026.10050](https://doi.org/10.1017/pan.2026.10050) | 同期刊 replication archive（约 907 MB） |
| Benoit et al. (2025, *AJPS*) | [doi.org/10.1111/ajps.70050](https://doi.org/10.1111/ajps.70050) | [Harvard Dataverse 10.7910/DVN/XY1FFE](https://doi.org/10.7910/DVN/XY1FFE) |

仓库内的 `Data/` 与 `examples/` 已包含全部示例产出（含本次实跑重新生成的图、表格渲染截图与原文截图），**不下载上述材料也可直接阅读验证**。

---

## 快速开始

1. 将 `method-paper-reader/` 放入你的 AI Agent 的 skills 目录
2. 准备一篇方法论论文 PDF（4 篇示例：Fu 2026 / Hazlett 2026 / Bicalho 2026 / Benoit 2025）和一个 Obsidian vault
3. 在对话中说：**「读这篇方法论文」** 并附上 PDF
4. Skill 会询问贡献类型（路由判断）、期望的正文/附录篇幅，然后自动完成全文抽取 → 精读 → 图表截取 → 证明附录讲解 → 渲染 → 写入 vault
5. 如需复现，说 **「复现」**（或附复现材料），skill 会自动评估可复现性 + 用户确认 mode 后产出四块式复现报告
6. 打开 Obsidian 阅读笔记，在「我的阅读感受」占位区写下你自己的体会
7. 最后回到原文核对笔记中的引文与页码——**这一步不能省：本技能不能替代真实的阅读**

---

## 决策历史

本 skill 基于 13 轮结构化决策问答 + 4 篇示例论文（Fu / Hazlett / Bicalho / Benoit）覆盖 4 类典型场景形成的需求基线：

| 决策 | 方案 |
|---|---|
| 与 qual/quant 关系 | 独立技能，目录不共享（`Method Notes/` + `Method Replication Report/`） |
| 复现报告覆盖范围 | 全部覆盖（proofs + simulations + illustrations），按文章实际决定跑哪块 |
| research_design 内容 | 长篇 a+b+c / 短篇 a+b |
| 数理证明实现 | 双轨（内嵌子流 + 外部 skill 降级） |
| 新方法说明字段 | 长篇 5+1 字段 / 短篇 3+1 字段（含必填 practical_guidelines） |
| 证明附录粒度 | 按作者 Theorem / Proposition / Lemma / Remark 顺序 |
| 篇幅分配 | 方法-设计双峰（32% / 20%） |
| 4 种贡献类型 | 主+扩展（new_process 加 pipeline_steps，new_evaluation 加 benchmark_protocol） |
| 路由判断 | 自动判断 + 一键确认 + 提前终止 |
| 复现报告结构 | 四块式（overview / environment / simulation / illustration） |
| 复现包模式 | 三模式自动判断（full / partial / docs-only）+ 用户确认 |
| 证明附录长度 | 单条 2000 字硬上限，单 MD 文件，TOC 索引 |
| proof_appendix JSON 字段 | B 结构化数组（{toc, blocks}） |

第二轮改进（2026-08-28）：术语首现「中文（英文）」规范 + `terminology-glossary.md` 术语表、实施流程与方法逻辑 mermaid 图（`procedure_mermaid` / `mechanism_mermaid` 字段）、「实际运用指南要点」`> [!tip]` callout、全文公式 LaTeX 化、复现报告图表嵌入与诚实性铁律（详见 `references/` 各指南）。
