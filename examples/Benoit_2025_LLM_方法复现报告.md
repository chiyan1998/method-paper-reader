---
citekey: benoit2025
title: "Using large language models to analyze political texts through natural language understanding"
authors: ["Benoit, Kenneth", "De Marchi, Scott", "Laver, Conor", "Laver, Michael", "Ma, Jinshuai"]
year: 2025
venue: "American Journal of Political Science"
mode: partial
package_size_mb: 5
note_link: "Benoit_2025_LLM_方法论阅读笔记"
proof_link: "Benoit_2025_LLM_方法论阅读笔记#证明附录"
created: 2026-08-27
updated: 2026-08-28
---

# 方法复现报告：Using large language models to analyze political texts through natural language understanding

> **对应阅读笔记**：[[Benoit_2025_LLM_方法论阅读笔记]]
> **数理证明讲解**：[[Benoit_2025_LLM_方法论阅读笔记#证明附录]]
> **复现模式**：`partial`— 复现包的关键限制：**LLM API 调用本身不可复现**（商用 LLM 随时间演化）。作者提供 LLM 输出 .rds 数据 + Rmd 脚本生成结果表/图。本次在 /tmp/benoit2025_run 副本上**真实 knit 8 个主 Rmd**（Table_3–7 + Figure_1–3，全部 exit 0，合计 147 s），输出与原文逐项一致；SI Rmd 本次未跑（上一版声称已跑、无磁盘证据，已撤正）；原始 LLM 调用保持 skipped。

---

## 一、复现包概览

**来源**：用户附
**链接**：https://doi.org/10.7910/DVN/XY1FFE (Harvard Dataverse)

**包根目录**：`assets/Benoit - AJPS - LLM files（运行在 /tmp/benoit2025_run 副本）`
**大小**：5 MB

### 目录结构

```
Benoit - AJPS - LLM files/          # 文件在根目录（无 data/ 子目录；上一版 illustration data 字段的 data/ 前缀已撤正）
├── README.txt                       # 复现说明 + 作者测试环境矩阵
├── Codebook.pdf
├── Table_3.Rmd ~ Table_7.Rmd        # 5 个主表 Rmd（本次全部 knit）
├── Figure_1.Rmd ~ Figure_3.Rmd      # 3 个主图 Rmd（本次全部 knit）
├── SI_A_Table_A1.Rmd 等 6 个 SI Rmd  # 本次**未**运行
├── data_llms_all_reported.rds       # 主 LLM 评分（作者原始调用产物）
├── data_llms_all_replication.rds    # 作者第二次 LLM 评分
├── data_llms_all_openweight.rds     # open-weight LLM 评分
├── data_experts.rda / data_mp.rda   # 专家 benchmark / Manifesto Project
├── data_bl_detail.rda / data_kluwer_logscores.rda
├── data_masked.csv
└── SI_B_*.dta 等 Stata 数据
```

### 扫描摘要

- **总文件数**：30
- **检测到语言**：R
- **含数据**：True
- **候选主控脚本**：Table_3.Rmd, Table_4.Rmd, Table_5.Rmd, Table_6.Rmd, Table_7.Rmd

### 数据流

```mermaid
graph LR
    A[原始 manifestos] -->|GPT-4o/Claude/Gemini 原始调用, 不可复现| B[LLM scores .rds]
    C[专家 survey] --> D[experts benchmark .rda]
    B --> E[ensemble means]
    D --> E
    E --> F[Table 3-7 / Figure 1-3 本次 knit]
    G[MP data / Kluwer] --> F
```

### 运行顺序

1. `Table_3.Rmd` → 产出：`Table_3.md/.html（knit exit 0）`（本次执行：是）
2. `Table_4.Rmd` → 产出：`Table_4.md/.html（exit 0）`（本次执行：是）
3. `Table_5.Rmd` → 产出：`Table_5.md/.html（exit 0）`（本次执行：是）
4. `Table_6.Rmd` → 产出：`Table_6.md/.html（exit 0）`（本次执行：是）
5. `Table_7.Rmd` → 产出：`Table_7.md/.html（exit 0）`（本次执行：是）
6. `Figure_1.Rmd ~ Figure_3.Rmd` → 产出：`Figure_1–3.md/.html + *_files/ 图（exit 0）`（本次执行：是）
7. `SI_*.Rmd（6 个）` → 产出：`SI 表/图`（本次执行：否）
8. `(原始 LLM API 调用)` → 产出：`LLM scores .rds`（本次执行：否）

---

## 二、环境与方法

| 项目 | 值 |
|---|---|
| 操作系统 | macOS 26.6.2（Darwin 25.6.0；上一版「macOS 14.5」为模板填充，已撤正） |
| 主语言 | R 4.5.3 Patched（作者 README 测试矩阵为 R 4.5.1；上一版「R 4.3.1」失实，已撤正） |
| 隔离环境 | 全局 R 4.5.3；本次补装 pacman 0.5.1 / irr 0.85 / randomizr 2.0.1 |
| 随机种子 | 无（8 个主 Rmd 为确定性数据汇总，无随机步骤） |
| 总运行时长 | 2.5 分钟 |

### 已安装的包（核心依赖）

| 包名 | 版本 | 作者要求 |
|---|---|---|
| dplyr | 1.1.4 | True |
| ggplot2 | 3.5.2 | True |
| haven | 2.5.5 | True |
| irr | 0.85 | True |
| purrr | 1.1.0 | True |
| stringr | 1.6.0 | True |
| tibble | 3.3.0 | True |
| tidyr | 1.3.1 | True |
| writexl | 1.5.4 | True |
| knitr | 1.50 | True |
| rmarkdown | 2.29 | True |

---

## 三、仿真复现

*本次复现无 simulation 步骤（可能作者论文不含 Monte Carlo 仿真或 mode = partial/docs-only）。*

---

## 四、经验例证复现

### Table 3（LLM ensemble vs 专家 benchmark 相关性上界，6 议题） — 优先级：`primary` — 状态：`success`

- 运行脚本：`Table_3.Rmd`

- 数据：`data_llms_all_reported.rds, data_experts.rda`

- 输出文件：`Table_3.md（knit 产物；渲染为 Attachments/benoit2025/table3_repro.png）`

- **对照结果**：`完全一致` — 无差异——knit 输出与原文第 7 页 Table 3 逐项一致：Economic .88 [.85,.90]、Social .91 [.89,.93]、Immigration .88 [.86,.91]、EU .95 [.93,.96]、Environment .84 [.82,.87]、Decentralization .78 [.74,.82]

- 备注：LLM 调用本身不可复现——本条复现的是「给定作者 .rds 输出后的汇总与上界计算」。

![[Attachments/benoit2025/table3_repro.png]]

*本次 knit 的 Table 3：人类复现上界（split-sample 专家相关），与原文逐项一致。（图源：本次复现产出）*

![[Attachments/benoit2025/table3_shot.png]]

*原文第 7 页 Table 3 截图（对照用）。（图源：原文截图）*

### Table 4（missingness：各 LLM 返回「missing」比例） — 优先级：`primary` — 状态：`success`

- 运行脚本：`Table_4.Rmd`

- 数据：`data_llms_all_reported.rds`

- 输出文件：`Table_4.md（渲染为 table4_repro.png）`

- **对照结果**：`完全一致` — 无差异——与原文第 11 页 Table 4 逐项一致：Overall .21/.09/.16（Claude 3.5 / GPT-4o / Gemini 1.5 pro）；GPT-4o missingness 系统性更低

![[Attachments/benoit2025/table4_repro.png]]

*本次 knit 的 Table 4：missing score 比例，与原文逐项一致。（图源：本次复现产出）*

![[Attachments/benoit2025/table4_shot.png]]

*原文第 11 页 Table 4 截图（对照用）。（图源：原文截图）*

### Table 5（LLM 评分信度：intra/inter-LLM ICC 与 Kripp α） — 优先级：`primary` — 状态：`success`

- 运行脚本：`Table_5.Rmd`

- 数据：`data_llms_all_reported.rds`

- 输出文件：`Table_5.md（渲染为 table5_repro.png）`

- **对照结果**：`完全一致` — 无差异——与原文第 12 页 Table 5 逐项一致：前四议题 ICC ≥ .90；Environment .80/.79/.76/.74；Decentralization .66/.62/.69/.57；Overall .91/.90

![[Attachments/benoit2025/table5_repro.png]]

*本次 knit 的 Table 5：信度系数，与原文逐项一致。（图源：本次复现产出）*

![[Attachments/benoit2025/table5_shot.png]]

*原文第 12 页 Table 5 截图（对照用）。（图源：原文截图）*

### Table 6（reproduction & replication：二次 ensemble 与 open-weight 模型） — 优先级：`primary` — 状态：`success`

- 运行脚本：`Table_6.Rmd`

- 数据：`data_llms_all_reported.rds, data_llms_all_replication.rds, data_llms_all_openweight.rds, data_experts.rda`

- 输出文件：`Table_6.md（渲染为 table6_repro.png）`

- **对照结果**：`完全一致` — 无差异——与原文第 13 页 Table 6 逐项一致：second ensemble .97/.97/.96/.98/.92/.69；replication vs reported .87/.90/.89/.91/.76/.40；open-weight ensemble .95/.95/.93/.96/.92/.78

- 备注：replication 列用作者第二次 LLM 调用 .rds（非本次新调用）。

![[Attachments/benoit2025/table6_repro.png]]

*本次 knit 的 Table 6：reproduction/replication 相关矩阵，与原文逐项一致。（图源：本次复现产出）*

![[Attachments/benoit2025/table6_shot.png]]

*原文第 13 页 Table 6 截图（对照用）。（图源：原文截图）*

### Table 7（coalition 预测效度：LLM vs Klüver/MP 落在成员区间内比例） — 优先级：`primary` — 状态：`success`

- 运行脚本：`Table_7.Rmd`

- 数据：`data_llms_all_reported.rds, data_kluwer_logscores.rda`

- 输出文件：`Table_7.md（渲染为 table7_repro.png）`

- **对照结果**：`完全一致` — 无差异——与原文第 15 页 Table 7 逐项一致：LLM in-bounds .76/.75/.53/.57/.78/.43（overall .64）vs MP .36/.45/.14/.45/.18/.61（overall .38）

![[Attachments/benoit2025/table7_repro.png]]

*本次 knit 的 Table 7：LLM 0.43–0.78 vs MP 0.14–0.61，与原文逐项一致。（图源：本次复现产出）*

![[Attachments/benoit2025/table7_shot.png]]

*原文第 15 页 Table 7 截图（对照用）。（图源：原文截图）*

### Figures 1–3（LLM vs 专家散点 / MP boxplot / 三源密度） — 优先级：`primary` — 状态：`success`

- 运行脚本：`Figure_1.Rmd ~ Figure_3.Rmd`

- 数据：`data_llms_all_reported.rds, data_experts.rda, data_mp.rda`

- 输出文件：`Figure_1–3.md + *_files/（渲染为 figure1–3_repro.png）`

- **对照结果**：`近似一致` — 散点/密度图由同 .rds 确定性生成；Figure 1 面板 r 标注 .87/.92/.89/.91/.82/.49 与原文第 8 页一致；图形渲染因 ggplot2 版本（3.5.2 vs 作者 3.4.x）有主题差异

![[Attachments/benoit2025/figure1_repro.png]]

*本次 knit 的 Figure 1：LLM ensemble vs 专家均值散点（r .87–.92，Decentralization .49）。（图源：本次复现产出）*

![[Attachments/benoit2025/figure1_shot.png]]

*原文第 8 页 Figure 1 截图（对照用）。（图源：原文截图）*

![[Attachments/benoit2025/figure2_repro.png]]

*本次 knit 的 Figure 2：MP per301/per302 分布——几乎无 manifesto 倡导去中心化。（图源：本次复现产出）*

![[Attachments/benoit2025/figure2_shot.png]]

*原文第 9 页 Figure 2 截图（对照用）。（图源：原文截图）*

![[Attachments/benoit2025/figure3_repro.png]]

*本次 knit 的 Figure 3：LLM/专家/MP 三源密度对比。（图源：本次复现产出）*

![[Attachments/benoit2025/figure3_shot.png]]

*原文第 10 页 Figure 3 截图（对照用）。（图源：原文截图）*

---

## 五、复现总体评价

**总结**：本次**真实 knit 8 个主 Rmd**（exit 0，147 s）：Table 3–7 数字与原文逐项一致，Figures 1–3 面板标注一致（渲染主题因 ggplot2 版本略异）。复现包核心限制仍是**原始 LLM API 调用不可复现**——本次复现的是「给定作者 .rds 后的汇总管线」。上一版「SI Rmd 已跑」无磁盘证据已撤正（SI 本次仍未跑）；环境块模板填充（macOS 14.5 / R 4.3.1 / seed 12345）已按本机真实值撤正。

**最终判定**：`部分复现成功`

### 局限性

- 原始 LLM API 调用无法重跑（商用 LLM 演化）
- SI 6 个 Rmd 本次未运行（Table B5–B7、C1–C3、D1、E1、I1 未核验）
- Open-weight LLM 复现需要本地 GPU（DeepSeek-V3 671B ~140 GB VRAM）
- 完整复现需要商用 LLM API 访问 + 200+ 美元/月 费用

### 改进建议

- 如能提供当年使用的 GPT-4o / Claude 3.5 快照的 model hash，可以加强可复现性
- 建议作者未来发表时同时提供 open-weight LLM 作为 baseline，让读者可本地复现

---

## 附：数理证明讲解

**本报告不重复证明讲解**，请回到阅读笔记的证明附录：

→ [[Benoit_2025_LLM_方法论阅读笔记#证明附录]]

---

> [!note] 我的阅读感受（留给你自己）
> （此区域供你手写复现过程的体会：哪一段脚本跑得最顺 / 哪一段卡住、跑出来的结果与原表/原图差异在哪里、是否建议后续改进等。Agent 不代写。）
