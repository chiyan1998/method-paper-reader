---
citekey: bicalho2026
title: "The Power of Prognosis: Improving Covariate Balance Tests with Outcome Information"
authors: ["Bicalho, Clara", "Bouyamourn, Adam", "Dunning, Thad"]
year: 2026
venue: "Political Analysis"
mode: docs-only
package_size_mb: 893
note_link: "Bicalho_2026_Prognosis_方法论阅读笔记"
proof_link: "Bicalho_2026_Prognosis_方法论阅读笔记#证明附录"
created: 2026-08-27
updated: 2026-08-28
---

# 方法复现报告：The Power of Prognosis: Improving Covariate Balance Tests with Outcome Information

> **对应阅读笔记**：[[Bicalho_2026_Prognosis_方法论阅读笔记]]
> **数理证明讲解**：[[Bicalho_2026_Prognosis_方法论阅读笔记#证明附录]]
> **复现模式**：`docs-only`— 本机只有外层 zip（893 MB，zipinfo 实数 **2 个条目**：prognostic_balance.zip + README.txt），内层包从未解压，**本机不存在任何可运行代码**。上一版「partial + 3 个 illustration 跑通、完全一致、total_files 200、directory_tree 详列 code/ 与 data/」系照抄内层 README 的描述、无磁盘证据，全部撤正。按诚实性铁律降级为 docs-only；图表以主文 + 补充材料原文截图兜底。

---

## 一、复现包概览

**来源**：用户附（外层 zip 未解压）
**链接**：https://doi.org/10.1017/pan.2026.10050 (replication archive)

**包根目录**：`assets/Bicalho - PA - Covariate Balance - Files.zip`
**大小**：893 MB

### 目录结构

```
Bicalho - PA - Covariate Balance - Files.zip   # 893 MB 外层 zip
├── README.txt                 # 外层说明（未抄内层结构）
└── prognostic_balance.zip     # 内层 zip（声称含 907 MB 仿真数据 + code/ + data/），**从未解压，内容未核验**
```

### 扫描摘要

- **总文件数**：2
- **检测到语言**：
- **含数据**：
- **候选主控脚本**：

### 数据流

```mermaid
graph LR
    A[外层 zip] -->|未解压| B[prognostic_balance.zip]
    B -.->|README 声称, 未核验| C[code/reproduce_mainpaper.Rmd]
    B -.->|README 声称, 未核验| D[data/simulations 907MB]
    C -.-> E[main paper tables/figures]
```

### 运行顺序

1. `code/reproduce_mainpaper.Rmd（位于内层 zip，未解压）` → 产出：`main paper tables/figures`（本次执行：否）
2. `code/reproduce_appendix.Rmd（位于内层 zip，未解压）` → 产出：`appendix tables/figures`（本次执行：否）

---

## 二、环境与方法

| 项目 | 值 |
|---|---|
| 操作系统 | macOS 26.6.2（Darwin 25.6.0；本机真实版本） |
| 主语言 | R 4.5.3 Patched（本机版本；本次未运行任何 R 脚本） |
| 隔离环境 | 未运行；上一版「R 4.3.1 全局」为模板填充，已撤正 |
| 随机种子 | 未运行，无种子（上一版「12345」为模板填充，已撤正） |
| 总运行时长 | 0 分钟 |

### 已安装的包（核心依赖）

| 包名 | 版本 | 作者要求 |
|---|---|---|
| tidyverse | 未核验（内层代码不可见，仅外层 README 提及） | True |
| MatchIt | 未核验（同上） | True |
| grf | 未核验（同上；causal forest） | True |
| glmnet | 未核验（同上；lasso） | True |

---

## 三、仿真复现

### Simulations (case_complex, case1, case2, case4 等) — 状态：`skipped` — *仿真代码与 907 MB 仿真数据均在内层 zip，未解压、本机不可见；补充材料 Figure A1/A3 截图兜底如下。*

![[Attachments/bicalho2026/figureA1_shot.png]]

*补充材料第 52 页 Figure A1：仿真中 rejection rates 随 X1 prognosis 变化——prognosis-weighted（黑实线）在 as-if random 成立区保持名义水平、在预后强时功效上升；unweighted 在 imbalance 区系统性过拒。（图源：补充材料截图）*

![[Attachments/bicalho2026/figureA3_shot.png]]

*补充材料第 55 页 Figure A3：weighted tests 的 power 随 prognosis R² 变化；右面板「Not Sufficient」协变量下 power 以红色深浅编码。（图源：补充材料截图）*

---

## 四、经验例证复现

### Samii 2013 replication — 优先级：`primary` — 状态：`skipped` — *本机无可运行代码（内层 zip 未解压）。上一版「success / 完全一致 / study_results/samii_2013_table.tex」无磁盘证据，已撤正。原文 Table 1 截图兜底。*

- **对照结果**：`无法对照` — 未执行，无本机产物

- 备注：原文 Table 1（p18）Samii 行：unweighted continuity p 0.188、prognosis-weighted 0.298（as-if random 0.428/0.024），prognosis R² 0.244——prognosis-weighted 仍不拒绝但作者解读为证据较弱。数字抄录自原文截图，未经本次运行核验。

![[Attachments/bicalho2026/table1_shot.png]]

*原文第 18 页 Table 1：15 个研究的 unweighted vs prognosis-weighted p 值汇总；Samii 行 0.188/0.298、prognosis R² 0.244。（图源：原文截图）*

### Boas and Hidalgo 2011 replication — 优先级：`primary` — 状态：`skipped` — *本机无可运行代码（内层 zip 未解压）。上一版「success / 完全一致」无磁盘证据，已撤正。原文 Figure 2 截图兜底。*

- **对照结果**：`无法对照` — 未执行，无本机产物

- 备注：原文 Table 1 Boas-Hidalgo 行：continuity 0.720（unweighted）/ 0.380（weighted），prognosis R² 0.151——prognosis 弱，unweighted 的拒绝不可靠。数字抄录自原文截图。

![[Attachments/bicalho2026/figure2_shot.png]]

*原文第 8 页 Figure 2：15 个研究逐协变量 prognosis vs imbalance 面板（含 Boas-Hidalgo：time.since.app 预后高、imbalance 小）。（图源：原文截图）*

### Fouirnaies and Hall 2014 replication — 优先级：`primary` — 状态：`skipped` — *本机无可运行代码（内层 zip 未解压）。上一版「success / 完全一致」无磁盘证据，已撤正。原文 Figure 1 截图兜底。*

- **对照结果**：`无法对照` — 未执行，无本机产物

- 备注：原文 Table 1 FH 行：continuity 0.000（unweighted 拒绝）/ 0.819（weighted 不拒绝），prognosis R² 0.176——混合案例：imbalance 强 + prognosis 强。数字抄录自原文截图。

![[Attachments/bicalho2026/figure1_shot.png]]

*原文第 6 页 Figure 1：15 研究 imbalance R² vs prognosis R² 散点；Fouirnaies-Hall、Caughey-Sekhon 落在右上（高 imbalance + 高 prognosis）象限。（图源：原文截图）*

### Caughey and Sekhon 2011, Hall 2015, Healy and Malhotra 2013, 等 12 个 sub-study — 优先级：`secondary` — 状态：`skipped` — *本机无可运行代码（内层 zip 未解压）。原文 Table 1 已含全部 15 研究 p 值，见 Samii 条目截图。*

---

## 五、复现总体评价

**总结**：本次会话**未执行任何 bicalho 代码**——本机只有 893 MB 外层 zip（2 个条目），内层包从未解压，verdict 如实标「未实际复现」。上一版报告「partial、3 个 illustration 跑通且完全一致、total_files 200、详列 code/ 与 data/ 的目录树」全部系照抄内层 README 的虚构，已逐条撤正。方法本身（prognosis-weighted balance test）的仿真与 15 研究证据以主文 Figure 1–2、Table 1 与补充材料 Figure A1/A3 截图兜底，caption 抄录原文关键数字（均标注「未经本次运行核验」）。

**最终判定**：`未实际复现`

### 局限性

- 内层 907 MB 包未解压，本机无任何可运行代码与数据
- 893 MB 外层 zip 的磁盘占用本身即复现门槛
- 所有原文数字为截图抄录，未经运行核验

### 改进建议

- 建议作者把仿真数据按 case 拆成可单独下载的子包（每个 ~100 MB），外层 zip 不应再嵌套 907 MB 内层 zip
- 建议把 code/reproduce_mainpaper.Rmd 拆成 simulation 部分 + illustration 部分，便于无 HPC 用户只跑 illustration

---

## 附：数理证明讲解

**本报告不重复证明讲解**，请回到阅读笔记的证明附录：

→ [[Bicalho_2026_Prognosis_方法论阅读笔记#证明附录]]

---

> [!note] 我的阅读感受（留给你自己）
> （此区域供你手写复现过程的体会：哪一段脚本跑得最顺 / 哪一段卡住、跑出来的结果与原表/原图差异在哪里、是否建议后续改进等。Agent 不代写。）
