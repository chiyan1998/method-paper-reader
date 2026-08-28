---
citekey: hazlett2026
title: "Post-Treatment Problems: What Can We Say about the Effect of a Treatment among Sub-Groups Who (Would) Respond in Some Way?"
authors: ["Hazlett, Chad", "McMurry, Nina", "Shinkre, Tanvi"]
year: 2026
venue: "Political Analysis"
mode: docs-only
package_size_mb: 50
note_link: "Hazlett_2026_Post-Treatment_方法论阅读笔记"
proof_link: "Hazlett_2026_Post-Treatment_方法论阅读笔记#证明附录"
created: 2026-08-27
updated: 2026-08-28
---

# 方法复现报告：Post-Treatment Problems: What Can We Say about the Effect of a Treatment among Sub-Groups Who (Would) Respond in Some Way?

> **对应阅读笔记**：[[Hazlett_2026_Post-Treatment_方法论阅读笔记]]
> **数理证明讲解**：[[Hazlett_2026_Post-Treatment_方法论阅读笔记#证明附录]]
> **复现模式**：`docs-only`— 复现包代码与数据俱在（24 个实际文件 + Code Ocean Docker 胶囊），但**本次会话未执行任何脚本**：作者环境是 Code Ocean Docker（REPRODUCING.md 要求 docker build + docker run --platform linux/amd64），本机为 macOS arm64，构建成本高；本轮改进把实跑额度集中在 fu2026 / benoit2025 两个纯 R 小包上。按诚实性铁律，未执行即不得标 success——mode 由上一版的 full 降级为 docs-only，3 个 illustration 全部 skipped，图表以原文截图兜底供读者参照。

---

## 一、复现包概览

**来源**：用户附
**链接**：https://doi.org/10.1017/pan.2026.10047 (replication archive)

**包根目录**：`assets/Hazlett-Post-treatment problems`
**大小**：50 MB

### 目录结构

```
Hazlett-Post-treatment problems/     # 本机 find 实数 24 个文件
├── .codeocean/environment.json    # Code Ocean 胶囊配置
├── .gitignore
├── REPRODUCING.md                 # 要求 docker build + docker run --platform linux/amd64
├── code/
│   ├── run.R                      # 主控脚本
│   ├── run                        # 可执行入口
│   ├── application-1.R            # Liberia 社区警务 + SQF 示例
│   ├── application-2.R            # Broockman-Kalla 示例
│   ├── appendix-5-1.R             # 附录 5.1（grep 核验：不写出图文件）
│   ├── functions.R                # TRACE 边界计算共用函数
│   ├── liberia_cleaning.R         # Liberia 数据清洗
│   ├── broockman_kalla_cleaning.R # BK 数据清洗
│   ├── Verdana.ttf                # showtext 用字体
│   └── LICENSE
├── data/                          # 7 个数据文件（.dta / .RData / .csv）
│   ├── LIB_MK4_processed_data_baseline_commlevel.dta
│   ├── LIB_MK4_processed_data_endline.dta
│   ├── LIB_MK4_sample.csv
│   ├── broockman_kalla_clean.RData
│   ├── broockman_kalla_replication_data.dta
│   ├── liberia_cps.RData
│   ├── sqf_fryer_2003_2013.Rdata
│   └── LICENSE
├── environment/
│   └── Dockerfile                 # Docker 环境（**不是** conda yaml；上一版「conda env」描述失实，已撤正）
└── metadata/
    ├── README.md
    └── metadata.yml
```

### 扫描摘要

- **总文件数**：24
- **检测到语言**：R
- **含数据**：True
- **候选主控脚本**：code/run.R, code/application-1.R, code/application-2.R

### 数据流

```mermaid
graph LR
    A[Liberia raw .dta] -->|liberia_cleaning.R| B[liberia_cps.RData]
    C[BK raw .dta] -->|broockman_kalla_cleaning.R| D[broockman_kalla_clean.RData]
    E[sqf_fryer .Rdata] --> F[application-1.R Section 1]
    B -->|application-1.R| G[../results/figure2.pdf + figure3a/b.pdf]
    D -->|application-2.R| H[../results/figure4.pdf]
    G --> I[run.log]
```

### 运行顺序

1. `code/liberia_cleaning.R` → 产出：`data/liberia_cps.RData`（本次执行：否）
2. `code/broockman_kalla_cleaning.R` → 产出：`data/broockman_kalla_clean.RData`（本次执行：否）
3. `code/application-1.R` → 产出：`../results/figure2.pdf、figure3a.pdf、figure3b.pdf（脚本真实写出路径，非上一版虚构的 outputs/Figure_A1.pdf）`（本次执行：否）
4. `code/application-2.R` → 产出：`../results/figure4.pdf`（本次执行：否）
5. `code/appendix-5-1.R` → 产出：`无图文件输出（grep 核验）`（本次执行：否）

---

## 二、环境与方法

| 项目 | 值 |
|---|---|
| 操作系统 | macOS 26.6.2（Darwin 25.6.0；本机真实版本） |
| 主语言 | R 4.5.3 Patched（本机版本；本次未运行任何 R 脚本） |
| 隔离环境 | 作者提供 Code Ocean Docker 胶囊（environment/Dockerfile；REPRODUCING.md 要求 docker build 后 docker run --platform linux/amd64）；本次未构建、未运行。上一版「conda env（environment/ 下 yaml）」描述失实——该目录只有 Dockerfile。 |
| 随机种子 | 作者代码 set.seed(123) / set.seed(234) / set.seed(5953921)（读取自代码，未执行；上一版「12345」失实，已撤正） |
| 总运行时长 | 0 分钟 |

### 已安装的包（核心依赖）

| 包名 | 版本 | 作者要求 |
|---|---|---|
| ggplot2 | 未核验（依赖仅从代码 library() 读取，未执行） | True |
| tidyverse | 未核验（同上） | True |
| foreach | 未核验（同上） | True |
| fillpattern | 未核验（同上） | True |
| showtext | 未核验（同上；配 code/Verdana.ttf） | True |
| readstata13 | 未核验（同上；读 .dta） | True |
| foreign | 未核验（同上） | True |
| data.table | 未核验（同上） | True |

---

## 三、仿真复现

*本次复现无 simulation 步骤（可能作者论文不含 Monte Carlo 仿真或 mode = partial/docs-only）。*

---

## 四、经验例证复现

### Illustration 1: Hypothetical demonstration (police-perceived race → police violence, SQF) — 优先级：`primary` — 状态：`skipped` — *本次会话未执行脚本（docs-only）。该示例对应原文 Table E2——位于在线附录，本地未保留该 PDF，故无原文截图兜底。*

- 运行脚本：`code/application-1.R (Section 1)`

- 数据：`data/sqf_fryer_2003_2013.Rdata`

- 输出文件：`无（未执行；脚本真实写出路径为 ../results/ 下 figure*.pdf，本示例无独立图文件）`

- **对照结果**：`无法对照` — 未执行，且对照表（Table E2）不在本地原文 PDF 中

- 备注：Type 3「necessary condition mediator」情形——TRACE 点识别为 $E[Y(1) \mid M(1)=1]$。原文报告 Black vs White 边界 6.1%–23.3%、Hispanic vs White 边界 6.7%–23.9%（数字抄录自原文，未经本次运行核验）。

### Illustration 2: Liberia community policing (Morse 2024 data) — 优先级：`primary` — 状态：`skipped` — *本次会话未执行脚本（docs-only）。原文 Figure 2–3 截图兜底如下。*

- 运行脚本：`code/application-1.R (Section 2)`

- 数据：`data/liberia_cps.RData`

- 输出文件：`无（未执行；脚本应写出 ../results/figure2.pdf、figure3a.pdf、figure3b.pdf）`

- **对照结果**：`无法对照` — 未执行，无本机产物可对照；原文数字见截图 caption

- 备注：原文 p12 报告无假设 trimming bounds 对应点估计 −0.438 与 0.397；Figure 2 粉色阴影区为 TRACE(0) ≤ −0.229 的假设集合。上一版「[-0.438, 0.397] 与原文一致」系未运行即声称，已撤正为截图参照。

![[Attachments/hazlett2026/figure2_shot.png]]

*原文第 12 页 Figure 2：Liberia CWF 知晓为中介（outcome = mob violence）；绿点为无假设点边界 −0.438 / 0.397，粉色阴影为 TRACE(0) ≤ −0.229。（图源：原文截图）*

![[Attachments/hazlett2026/figure3_shot.png]]

*原文第 14 页 Figure 3：同一样本 outcome 换为报案犯罪数的 (a)/(b) 两个实施度量面板，结构同 Figure 2。（图源：原文截图）*

### Illustration 3: Broockman-Kalla 2016 (transgender rights canvassing) — 优先级：`primary` — 状态：`skipped` — *本次会话未执行脚本（docs-only）。原文 Figure 4 截图兜底如下。*

- 运行脚本：`code/application-2.R`

- 数据：`data/broockman_kalla_clean.RData`

- 输出文件：`无（未执行；脚本应写出 ../results/figure4.pdf）`

- **对照结果**：`无法对照` — 未执行，无本机产物可对照

- 备注：Type 2「mechanism of interest」情形。原文 p16 脚注 23 报告 ITT 0.271（原文主报告 CACE 0.36）；Figure 4 粉色阴影区标注 −0.369。上一版「TRCA bounds 与原表一致」系未运行即声称，已撤正。

![[Attachments/hazlett2026/figure4_shot.png]]

*原文第 16 页 Figure 4：BK 面对面游说实验，outcome = 政策支持；无假设边界交点标注 −0.369，ITT 0.271。（图源：原文截图）*

---

## 五、复现总体评价

**总结**：本次会话**未执行任何 hazlett 脚本**，verdict 如实标「未实际复现」。复现包本身完整（24 个文件：3 个 illustration 的 R 代码 + 全部数据 + Code Ocean Docker 胶囊），可读性核查结论：主控 run.R 明确、functions.R 集中定义 TRACE 边界计算、脚本真实写出路径为 ../results/figure2.pdf / figure3a.pdf / figure3b.pdf / figure4.pdf + run.log。上一版报告声称「3 个 illustration 全部跑通、conda env、seed 12345、输出 outputs/*.pdf」均无磁盘证据，已全部撤正。三个 illustration 以原文 Figure 2–4 截图兜底（Illustration 1 的对照表 Table E2 在在线附录，本地不可得）。

**最终判定**：`未实际复现`

### 局限性

- 本次未运行：作者环境为 Docker linux/amd64 胶囊，macOS arm64 本机未构建
- Illustration 1 的原文对照表（Table E2）位于在线附录，本地未保留，无法截图兜底
- 依赖清单仅从代码 library() 读取，版本未核验

### 改进建议

- 建议作者在 REPRODUCING.md 增加非 Docker 路径（纯 R + renv 锁文件），降低 macOS 本机复现门槛
- 建议 functions.R 拆分为更小模块（trimming、monotonicity、bootstrap）
- 建议脚本末尾写 sessionInfo() 到 run.log，便于环境核验

---

## 附：数理证明讲解

**本报告不重复证明讲解**，请回到阅读笔记的证明附录：

→ [[Hazlett_2026_Post-Treatment_方法论阅读笔记#证明附录]]

---

> [!note] 我的阅读感受（留给你自己）
> （此区域供你手写复现过程的体会：哪一段脚本跑得最顺 / 哪一段卡住、跑出来的结果与原表/原图差异在哪里、是否建议后续改进等。Agent 不代写。）
