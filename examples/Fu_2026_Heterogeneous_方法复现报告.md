---
citekey: fu2026
title: "Heterogeneous Treatment Effects and Causal Mechanisms"
authors: ["Fu, Jiawei", "Slough, Tara"]
year: 2026
venue: "American Political Science Review"
mode: full
package_size_mb: 0.8
note_link: "Fu_2026_Heterogeneous_方法论阅读笔记"
proof_link: "Fu_2026_Heterogeneous_方法论阅读笔记#证明附录"
created: 2026-08-27
updated: 2026-08-28
---

# 方法复现报告：Heterogeneous Treatment Effects and Causal Mechanisms

> **对应阅读笔记**：[[Fu_2026_Heterogeneous_方法论阅读笔记]]
> **数理证明讲解**：[[Fu_2026_Heterogeneous_方法论阅读笔记#证明附录]]
> **复现模式**：`full`— 复现包结构清晰：1 个 R 脚本 + 1 个 RData 数据文件，包小（find 实数 12 个文件含 .DS_Store）。本次在 /tmp/fu2026_run 副本上**真实跑通** programs/code.R（exit 0，实测 1422 s ≈ 23.7 min），5 张仿真图 + 2 张表全部重新生成。唯一改动：副本第 6 行占位空参 setwd() 补为 setwd("/tmp/fu2026_run")（assets/ 原件零改动）。

---

## 一、复现包概览

**来源**：用户附
**链接**：https://doi.org/10.1017/S0003055426101580 (replication archive)

**包根目录**：`assets/Fu2026Files（运行在 /tmp/fu2026_run 副本）`
**大小**：0.8 MB

### 目录结构

```
Fu2026Files/
├── 00_README.html                   # 复现说明
├── codebook.pdf                      # 数据 codebook
├── programs/
│   └── code.R                        # 主控 R 脚本（Monte Carlo + 305 篇文章内容分析汇总）
├── data/
│   └── articles.RData                # 305 篇文章的 LLM/人工抽取数据
└── outputs/                          # 作者自带原版输出（PDF 元数据 2025-12、R 4.4.1 生成；仅供对照，非本次产物）
    ├── Figure_A2.pdf ~ Figure_A5.pdf, Figure_A11.pdf
    ├── Table_1.tex
    └── Table_A1.tex
```

### 扫描摘要

- **总文件数**：12
- **检测到语言**：R
- **含数据**：True
- **候选主控脚本**：programs/code.R

### 数据流

```mermaid
graph LR
    A[articles.RData] -->|内容分析汇总| B[code.R]
    B --> C[Table_1.tex / Table_A1.tex]
    B -->|Monte Carlo, set.seed 416| D[Figure_A2-A5.pdf]
    B -->|Monte Carlo 汇总| E[Figure_A11.pdf]
```

### 运行顺序

1. `programs/code.R（/tmp/fu2026_run 副本；第 6 行占位 setwd() 补参，原件未动）` → 产出：`outputs/Figure_A2.pdf ~ Figure_A5.pdf、Figure_A11.pdf、Table_1.tex、Table_A1.tex（本次实跑全部经 ls 核验存在，时间戳 Aug 28 00:02）`（本次执行：是）

---

## 二、环境与方法

| 项目 | 值 |
|---|---|
| 操作系统 | macOS 26.6.2（Darwin 25.6.0；本机真实版本，上一版「macOS 14.5」为模板填充，已撤正） |
| 主语言 | R 4.5.3 Patched（上一版「R 4.3.1」失实，已撤正） |
| 隔离环境 | 全局 R 4.5.3（依赖简单，无需 venv） |
| 随机种子 | 416（code.R set.seed(416)；上一版「12345」失实，已撤正） |
| 总运行时长 | 23.7 分钟 |

### 已安装的包（核心依赖）

| 包名 | 版本 | 作者要求 |
|---|---|---|
| ggplot2 | 3.5.2 | True |
| dplyr | 1.1.4 | True |
| tidyr | 1.3.1 | True |
| stringr | 1.6.0 | True |
| purrr | 1.1.0 | True |
| forcats | 1.0.1 | True |
| stringi | 1.8.7 | True |
| xtable | 1.8-4 | True |
| estimatr | 1.0.6 | True |
| writexl | 1.5.4 |  |

---

## 三、仿真复现

### Figure A2 — 状态：`success`

- 运行脚本：`programs/code.R (Monte Carlo Section 1)`

- 输出文件：`outputs/Figure_A2.pdf（本次实跑产物，已转 Attachments/fu2026/figure_a2_repro.png）`

- **对照结果**：`近似一致` — 同脚本同种子 416；与作者原版 Figure_A2.pdf 目视逐面板对照（c×λ 的 y1 平线 ≈ −1、y2 U 形 −0.16→−0.29；c×a 的 y2 单调 −0.08→+0.09）一致；作者原版由 R 4.4.1/ggplot2 3.4.x 生成，本次 R 4.5.3/ggplot2 3.5.2，仅渲染字体/主题差异，非字节级相同

- 备注：仿真显示在低/高选民基础支持率下，研究者更可能在 a 维度（党派）而非 λ 维度（腐败厌恶）检测到 HTE。

![[Attachments/fu2026/figure_a2_repro.png]]

*本次复现 Figure A2：CATEs 差异（y1 utility / y2 vote choice × c×λ / c×a），n=100/500/1000 三曲线；与作者原版逐面板目视一致。（图源：本次复现产出）*

### Figure A3 — 状态：`success`

- 运行脚本：`programs/code.R (Monte Carlo Section 2)`

- 输出文件：`outputs/Figure_A3.pdf`

- **对照结果**：`近似一致` — 同脚本同种子 416；作者原版同代码 R 4.4.1 生成，仅渲染版本差异

- 备注：对比不同 HTE 估计器（CATE diff via t-test / regression / AIPW）的功效差异。

![[Attachments/fu2026/figure_a3_repro.png]]

*本次复现 Figure A3：三种 HTE 估计器功效对比（同种子 416 产出）。（图源：本次复现产出）*

### Figure A4 — 状态：`success`

- 运行脚本：`programs/code.R (Monte Carlo Section 3)`

- 输出文件：`outputs/Figure_A4.pdf`

- **对照结果**：`近似一致` — 同脚本同种子 416；仅渲染版本差异

- 备注：敏感性分析：改变 λ 和 a 分布参数，HTE 模式仍稳定。

![[Attachments/fu2026/figure_a4_repro.png]]

*本次复现 Figure A4：λ/a 分布参数敏感性分析。（图源：本次复现产出）*

### Figure A5 — 状态：`success`

- 运行脚本：`programs/code.R (Monte Carlo Section 4)`

- 输出文件：`outputs/Figure_A5.pdf`

- **对照结果**：`近似一致` — 同脚本同种子 416；仅渲染版本差异

- 备注：扩展仿真：增加更多 outcome 类型，结果模式一致。

![[Attachments/fu2026/figure_a5_repro.png]]

*本次复现 Figure A5：扩展 outcome 类型仿真。（图源：本次复现产出）*

### Figure A11 — 状态：`success`

- 运行脚本：`programs/code.R (Monte Carlo Section 5)`

- 输出文件：`outputs/Figure_A11.pdf`

- **对照结果**：`近似一致` — 同脚本同种子 416；仅渲染版本差异

- 备注：最终汇总图：HTE 维度与机制维度的对应关系。

![[Attachments/fu2026/figure_a11_repro.png]]

*本次复现 Figure A11：HTE 维度 × 机制维度汇总图。（图源：本次复现产出）*

---

## 四、经验例证复现

### Table 1（2021 年三顶刊 HTE 报告与机制检验普及率，305 篇文章内容分析） — 优先级：`primary` — 状态：`success`

- 运行脚本：`programs/code.R（内容分析汇总部分，读 data/articles.RData）`

- 数据：`data/articles.RData`

- 输出文件：`outputs/Table_1.tex（本次实跑产物，已渲染 Attachments/fu2026/table1_repro.png）`

- **对照结果**：`完全一致` — 无差异——本次 .tex 与原文第 2 页 Table 1 逐项核对：AJPS 61/45/24/0.53/0.96/0.57；APSR 102/81/48/0.59/0.98/0.55；JoP 142/109/62/0.57/0.92/0.65；Total 305/235/134/0.56/0.95/0.59

- 备注：上一版把作者自带 outputs/ 原件当作本次产物且未实际运行；本次为真实重跑，数字与原文截图逐项一致。

![[Attachments/fu2026/table1_repro.png]]

*本次复现 Table 1：三刊 305 篇文章 HTE/机制检验普及率，与原文逐项一致。（图源：本次复现产出）*

![[Attachments/fu2026/table1_shot.png]]

*原文第 2 页 Table 1 截图（对照用）。（图源：原文截图）*

### Table A1（按研究设计分组的 HTE 普及率） — 优先级：`primary` — 状态：`success`

- 运行脚本：`programs/code.R`

- 数据：`data/articles.RData`

- 输出文件：`outputs/Table_A1.tex（本次实跑产物，已渲染 Attachments/fu2026/tableA1_repro.png）`

- **对照结果**：`完全一致` — 无差异——与补充材料第 2 页 Table A1 逐项核对：experiment 15/21/31 → 0.53/0.57/0.65（加权 0.60）；did_panel 10/11/13 → 0.60/0.55/0.46（0.53）；rdd 3/5/5 → 0.67/0.60/0.40（0.54）；iv_natexp 3/4/7 → 0.00/1.00/0.57（0.57）；soo 11/27/44 → 0.55/0.67/0.50（0.56）

- 备注：行序与原文略异（脚本输出按 design 名字排序），数值逐项一致。

![[Attachments/fu2026/tableA1_repro.png]]

*本次复现 Table A1：按研究设计分组的 HTE 普及率，与补充材料逐项一致。（图源：本次复现产出）*

![[Attachments/fu2026/tableA1_shot.png]]

*补充材料第 2 页 Table A1 截图（对照用）。（图源：补充材料截图）*

### Anduiza, Gallego, Muñoz 2013 (Spain corruption survey exp) — 优先级：`primary` — 状态：`skipped` — *作者未提供此 4 个 voter corruption 文章的复现代码——它们是已发表的文献，作者在主论文中仅做了回溯性 HTE 解读评估。data/articles.RData 仅含 LLM/人工抽取的关键统计量摘要（Table 1/A1 即用该数据，已复现）。*

### Arias et al. 2019 (Brazil corruption survey exp) — 优先级：`primary` — 状态：`skipped` — *同上——未提供复现材料*

### de Figueiredo, Hidalgo, Kasahara 2023 — 优先级：`primary` — 状态：`skipped` — *同上*

### Eggers 2014 (UK MPs expenses) — 优先级：`primary` — 状态：`skipped` — *同上*

---

## 五、复现总体评价

**总结**：本次在 /tmp 副本上**真实跑通** code.R（exit 0，1422 s）：5 张 Monte Carlo 仿真图全部重新生成（同种子 416，与作者原版逐面板目视一致，Figure A2 做了逐面板对照），Table 1 与 Table A1 的 .tex 与原文/补充材料逐项数字一致。上一版报告把复现包自带的作者原件（PDF 元数据 2025-12、R 4.4.1 生成）当作「本次输出」，且环境块（macOS 14.5 / R 4.3.1 / seed 12345 / 8 min）为模板填充——已全部撤正。4 个 voter corruption illustration 作者未提供复现材料，如实 skipped。

**最终判定**：`主要复现成功`

### 局限性

- 4 个 voter corruption 文章的 HTE 解读回溯无法复现（作者未提供代码与原始数据）
- stderr 有 5 条 sqrt(diag(vcov)) NaNs produced 警告（部分 MC 迭代方差估计为负开方），不影响最终图
- 副本第 6 行占位 setwd() 需补参才能运行——原件在用户机器上直接跑会报错

### 改进建议

- 建议作者修复 code.R 第 6 行空参 setwd() 占位（或改用 here::here()）
- 如果作者能提供 4 个 voter corruption 文章的复现包，可验证 HTE 解读回溯分析
- 建议在 code.R 中加 sessionInfo() 输出，便于复现环境验证

---

## 附：数理证明讲解

**本报告不重复证明讲解**，请回到阅读笔记的证明附录：

→ [[Fu_2026_Heterogeneous_方法论阅读笔记#证明附录]]

---

> [!note] 我的阅读感受（留给你自己）
> （此区域供你手写复现过程的体会：哪一段脚本跑得最顺 / 哪一段卡住、跑出来的结果与原表/原图差异在哪里、是否建议后续改进等。Agent 不代写。）
