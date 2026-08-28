---
citekey: hazlett2026
title: "Post-Treatment Problems: What Can We Say about the Effect of a Treatment among Sub-Groups Who (Would) Respond in Some Way?"
authors: ["Hazlett, Chad", "McMurry, Nina", "Shinkre, Tanvi"]
year: 2026
venue: "Political Analysis"
doi: "10.1017/pan.2026.10047"
methods: ["因果推断", "后处理变量", "主分层", "部分识别", "修剪界"]
contribution_focus: ["new_method", "new_evaluation"]
tags: ["后处理偏误", "中介分析", "主分层", "因果识别", "政治学方法论", "部分识别"]
status: 已读
rating: 5
related: ["[[frangakis2002]]", "[[imai2010]]", "[[montgomery2018]]", "[[imbens1994]]", "[[manski1990]]"]
replication_link: [[Hazlett_2026_Post-Treatment_方法复现报告]]
created: 2026-08-27
updated: 2026-08-28
---

# Post-Treatment Problems: What Can We Say about the Effect of a Treatment among Sub-Groups Who (Would) Respond in Some Way?

> **译名**：后处理问题：在响应/未响应的子群中处理效应可以告诉我们什么

> [!note] 我的阅读感受（留给你自己）
> （此区域供你手写个人阅读感受：印象最深的论点、存疑之处、与自身研究的关联等。笔记生成时此处为空，请随时补写；重新渲染时会自动保留你已写下的内容。）

**贡献类型标签**：new_method, new_evaluation

## 摘要与关键词

研究者常常关心处理在某些子群（如真正实施了干预、通过注意力检查的子群、表现出特定机制响应的子群）中对结果的效应。然而，直接对后处理变量（post-treatment variable）的取值进行条件化会引入严重偏误，且多种既有识别策略的假设在实践中难以成立。本文提出处理响应平均因果效应（treatment reactive average causal effect，TRACE）——在「如果被处理则会实现特定后处理变量值」的子群上的总效应。通过推理非响应子群的效应，可以识别和估计 TRACE 的合理取值范围。本文用三个例子演示该方法的应用：(i) 警察感知种族对警察暴力的影响（可能点识别的情形）；(ii) 利比里亚社区警务干预的影响；(iii) 当面谈话对跨性别权利支持的影响。

**关键词**：中介分析（mediation analysis）、后处理偏误（post-treatment bias）、主分层（principal stratification）、TRACE（treatment reactive average causal effect）、修剪界（trimming bounds）

## 所属研究领域

政治学方法论研究中后处理变量偏误的诊断与修正框架，属于因果识别文献谱系。

## 研究动机与研究问题

在政治学实证研究中，研究者常常想回答"在某些子群中的处理效应"——例如，真正实施了干预的小区对警务效果有什么影响？通过注意力检查的选民对宣传有什么反应？表现出特定机制响应的群体对处理有什么反应？这些问题的共同特征是：**研究者关心的子群是由一个后处理变量 $M$ 定义的**。

后处理变量偏误问题在政治学中普遍存在但未被充分诊断。Montgomery, Nyhan, Torres (2018) 已经指出，即使在随机实验中，对后处理变量取值进行条件化也会损害处理效应估计。然而实践中，许多研究者仍然这样做——比如把样本限制在"通过注意力检查"的子群里估计处理效应，把样本限制在"有效实施了干预"的子群里估计项目效果。

这种做法有两大问题。第一，**统计上的偏误**：因为 $M$ 是 $D$（处理）和 $U$（未观测混杂）的共同结果（即对撞变量（collider）），对 $M$ 条件化会在 $D$ 和 $U$ 之间打开后门路径，导致 $D$ 和 $Y$ 之间出现非因果关联。第二，**识别假设的局限**：既有策略（如直接比较 $M=1$ 子群、幸存者平均因果效应（survivor average causal effect，SACE）、工具变量（instrumental variable，IV）类的局部平均处理效应（local average treatment effect，LATE）、中介分析（mediation analysis）的受控直接效应（controlled direct effect，CDE））依赖的假设在实践中往往不可信——序贯可忽略性（sequential ignorability）、单调性（monotonicity）等。

本文的核心动机是为"在响应子群中评估处理效应"这一普遍但困难的问题提供一个新的识别策略（TRACE + 修剪界（trimming bounds）），并明确刻画其假设、给出可操作的估计方法。

在政治学中普遍存在的「在响应子群中评估处理效应」的问题（例如，在有效实施了干预的子群、在通过注意力检查的子群、在表现机制响应的子群），如何在不依赖不可信假设的前提下，识别和估计处理效应的合理范围？

## 文献综述与研究缺口

与"在响应子群中评估处理效应"相关的文献大致沿四条脉络展开。

第一条是**朴素条件化**（naive conditioning）：研究者直接对后处理变量 $M$ 的取值进行条件化，估计 $M=1$ 子群内的处理效应。该做法由 Montgomery, Nyhan, Torres (2018) 批判——即使在随机实验中，对后处理变量条件化也会引入对撞偏倚（collider bias），使处理效应估计偏离真实值。

第二条是**主分层**（principal stratification）框架（Frangakis, Rubin 2002），将总体分为四类主分层：依从者（complier，$M(1)=1, M(0)=0$）、逆反者（defier）、恒取者（always-taker）、恒不取者（never-taker）。该脉络衍生出多个识别目标：SACE、LATE、按实际处理分析（as-treated）、按方案分析（per-protocol）等。LATE 在 IV 框架下可识别，但需假设排他性假设（exclusion restriction，即 $D$ 不直接影响 $Y$），这一假设在本文关心的"$D$ 对 $Y$ 的处理效应"问题中不成立。

第三条是**中介分析**（Imai, Keele, Tingley 2010；Pearl 2001），通过中介变量分解总效应为直接效应与间接效应。但该脉络依赖序贯可忽略性假设——给定处理后，中介与结果无未观测混杂——这一假设在观察研究中常不可信。

第四条是**有界估计目标**（bounded estimands；Manski 1990；Horowitz, Manski 1995；Imai 2008），通过部分识别给出处理效应的界。本文继承该脉络，扩展到"在响应子群中的处理效应"。

这四条脉络的共同缺口：它们都试图给出"在某种子群中的处理效应"的点估计或界，但依赖的假设（排他性假设、序贯可忽略性、单调性）在政治学实际研究中往往不成立。本文通过引入 **TRACE**（一个不依赖这些强假设的新识别目标）+ **修剪界**（无假设的界）+ **对非响应组效应的推理**（reasoning about the non-reactive group，通过 $\mathrm{TRACE}(0)$ 的合理范围来收紧界），填补这一缺口。

作者还系统比较了 TRACE 与 4 个相关估计目标（estimand）（LATE、SACE、中介分析的 CDE、$\mathrm{DIM}_{M=1}$）的区别，给出"什么时候 TRACE 优于既有估计目标"的判定准则（详见方法说明）。

## 新方法说明

**方法名**：TRACE + 修剪界 + 以 $\mathrm{TRACE}(0)$ 假设收紧界

本文的核心逻辑分三步。

第一步，**定义新估计目标**。在主分层框架下，作者将总体按"如果被处理（$D=1$），后处理变量 $M$ 取什么值"分为两类：
- 响应组（reactive）：$M(1) = 1$
- 非响应组（non-reactive）：$M(1) = 0$
TRACE 定义为"响应组"中的总处理效应：$\mathrm{TRACE} = E[Y(1) - Y(0) \mid M(1) = 1]$。

第二步，**给出无假设修剪界**。作者证明在不做任何假设的情况下，TRACE 的界由控制组 $Y$ 分布中最低与最高 $M_{11}$ 比例分数的均值（记作 $Y(0)^{M_{11}}_{\text{low}}$ 与 $Y(0)^{M_{11}}_{\text{top}}$）决定：
$$\mathrm{TRACE} \in \left[\, E[Y(1) \mid M(1)=1] - Y(0)^{M_{11}}_{\text{top}},\;\; E[Y(1) \mid M(1)=1] - Y(0)^{M_{11}}_{\text{low}} \,\right]$$
这是**尖锐的**（sharp）——没有额外假设时无法进一步收紧。

第三步，**通过 $\mathrm{TRACE}(0)$ 收紧**。作者引入 $\mathrm{TRACE}(0) = E[Y(1) - Y(0) \mid M(1) = 0]$（非响应组的总效应）。研究者可以基于理论或上下文给出 $\mathrm{TRACE}(0)$ 的合理范围（如 $\mathrm{TRACE}(0) \approx 0$、$\mathrm{TRACE}(0) \leq \mathrm{TRACE}$、$\mathrm{TRACE}(0) \geq 0$），这些约束**代数上**限制 TRACE 的可能取值，与修剪界结合，得到更紧的界。

当 $\mathrm{TRACE}(0) = 0$ 时（如 Type 3「必要条件中介（necessary condition mediator）」），TRACE **点识别**为 $E[Y(1) \mid M(1)=1]$。

直觉上，这是一个"由不能严格识别的子群（响应组），退到可以更直接分析的非响应子群，再把结论代数上拉回来"的优雅策略。

```mermaid
flowchart TD
    A["后处理变量 M 定义响应子群"] --> B["定义估计目标 TRACE：响应组总效应"]
    B --> C["无假设修剪界（尖锐）"]
    C --> D["施加 TRACE(0) 的合理范围假设"]
    D --> E["代数收紧得到最终界"]
    D -.->|"TRACE(0)=0（Type 3）"| F["点识别"]
```

### 关键创新点

本文相对既有方法的三个关键差异点。

第一，**新识别目标 TRACE**——比 LATE 更一般（包括恒取者），比中介分析的 CDE 更弱假设（不需序贯可忽略性），比朴素条件化更稳健（避免对撞偏倚）。

第二，**无假设修剪界**——即便研究者没有任何先验，TRACE 的界是尖锐的（sharp），可作为最坏情形估计的基准。

第三，**$\mathrm{TRACE}(0)$ 收紧策略**——把"在响应组中的处理效应"问题转化为"研究者能在多大程度上约束非响应组的效应"问题，让理论与上下文知识有了代数上的可表达方式。这种"避开困难子群、转向相邻子群"的策略在 SACE 文献中也有先例（Zhang, Rubin 2003），但本文是首个在"后处理响应"语境下系统化它的。

### 核心假设

TRACE 方法依赖以下假设（按强弱排序）：

1. **条件可忽略性**（conditional ignorability）：给定协变量 $X$，处理 $D$ 与潜在结果 $(Y(0), Y(1), M(0), M(1))$ 条件独立。这是潜在结果框架（potential outcomes framework）的标准假设。
2. **单调性** [可选，用于收紧界]：$M(1) \geq M(0)$，即不存在逆反者。如果不假设单调性，修剪界仍可用但更宽。
3. **$\mathrm{TRACE}(0)$ 的合理范围** [用于收紧界]：研究者对非响应组的处理效应施加约束。常见约束包括：
   - $\mathrm{TRACE}(0) = 0$（Type 3 必要条件中介）
   - $\mathrm{TRACE}(0) \leq 0$ / $\geq 0$（基于方向假设）
   - $\mathrm{TRACE}(0) \leq \mathrm{TRACE}$（基于 $M$ 作用的单调性）
   - $\mathrm{TRACE}(0) < C$（基于外部理论或先验）

4. **$M$ 对所有单位可观察** [可选]：若 $M$ 仅在处理组可观察，修剪界仍可用但额外宽。
5. **测量尺度与潜在结果** [关键]：$Y$ 的测量应保证机制效应的可加可分性，避免非线性变换引入伪信号（与 Fu & Slough 2026 框架一致）。

### 走一遍：例子 / 证明草图

作者给出 3 个示例走一遍方法。

**示例 1：警察感知种族对警察暴力的影响（Type 3 必要条件中介）**。
设 $D$ 表示"警察感知司机为少数族裔"，$M$ 表示"是否发生拦截"，$Y$ 表示"拦截中是否发生警察暴力"。由于 $Y$ 的定义"仅在拦截中发生"——$M=0$ 时 $Y$ 必然为 0（警察暴力不可能在没有拦截时发生）——这是 Type 3 必要条件中介情形。
关键论证：若可排除逆反者（被感知为少数族裔不被拦截、被感知为非少数族裔更可能被拦截的不对称），则 $M(1)=0$ 群体仅含恒不取者，恒不取者的 $Y(1) = Y(0) = 0$（永远不被拦截），所以 $\mathrm{TRACE}(0) = 0$ → TRACE 点识别为 $E[Y(1) \mid M(1)=1]$。
估计仅需：（a）处理组的拦截中暴力率 $\Pr(Y=1 \mid D=1)$；（b）控制组的拦截中暴力率 $\Pr(Y=1 \mid D=0)$；（c）$M(1)=1$ 的概率（即被拦截率）。与 Knox, Lowe, Mummolo (2020) 的结果可对照。

**示例 2：利比里亚社区警务干预对群体暴力（mob violence）的影响**。
Morse (2024) 实验数据，处理 $D$ 为社区警务项目（45/93 社区），$M$ 为"超过 20% 居民报告 CWF 存在"，$Y$ 为群体暴力实例数。
TRACE = 在"会形成 CWF 的社区"（实施型，implementing types）中的处理效应。无先验的修剪界：$[-0.438, 0.397]$。作者用 $\mathrm{TRACE}(0)$ 假设（实施差的社区效应应该非正，因为无 CWF 难以减少群体暴力）收紧下界。
Figure 2 展示在 $\mathrm{TRACE}(0)$ 不同假设下，TRACE 的可能取值——给读者一个"我可以多紧地识别 TRACE"的工具。

**示例 3：Broockman & Kalla 2016 当面谈话对跨性别权利支持的影响**。
$M$ 为"对话后对跨性别群体感觉变积极"，$Y$ 为支持跨性别权利政策的程度。
这是 Type 2（理论关心的机制，mechanism of interest）情形——$M$ 不是 $D$ 影响 $Y$ 的唯一通道，但是理论关心的机制。
作者展示修剪界 + $\mathrm{TRACE}(0)$ 假设如何给出可解释的界。

走完 3 个示例后，读者应能理解：TRACE + 修剪界 + $\mathrm{TRACE}(0)$ 假设的组合，在不同应用场景下能给出从"宽界"到"点识别"的连续答案。

> [!tip] 实际运用指南要点
> 实际运用 TRACE 时，研究者应当遵循以下 7 条操作指南：
> 
> 1. **明确所处情形属于 4 种 Type 中的哪一种**：Type 1——操纵、注意力或实施检查（manipulation/attention/implementation checks）；Type 2——理论关心的机制（mechanism of interest）；Type 3——必要条件中介（necessary condition mediator）；Type 4——$M$ 的处理响应式测量（treatment-responsive measurement of $M$）。Type 决定了可用的识别策略——Type 3 可点识别，其他类型需界。
> 
> 2. **先报告无假设修剪界**：作为最低基线，让读者知道"在不引入任何先验时，TRACE 至少能在 $[a, b]$ 区间"。
> 
> 3. **基于理论逐步收紧**：用 $\mathrm{TRACE}(0)$ 的合理约束（$=0$、$\leq 0$、$\leq C$）逐步收紧界。每次收紧都要在文中说明"用了什么先验"。
> 
> 4. **对 Type 3 情形尝试点识别**：若 $M$ 是 $Y$ 的必要条件（如示例 1），且可排除逆反者，则 $\mathrm{TRACE}(0)=0$ → TRACE 点识别为 $E[Y(1) \mid M(1)=1]$。这是最强结论。
> 
> 5. **不要直接比较 $M=1$ 子群内的处理效应**：这是朴素条件化，会引入对撞偏倚（Montgomery et al. 2018）。朴素估计与 TRACE 界的差距就是偏误的量级。
> 
> 6. **检验单调性是否合理**：如果应用情形可能存在逆反者（不对称响应），修剪界会显著宽于单调性下的界。要在文中明确说明是否假设单调性。
> 
> 7. **报告结果的稳健性**：用 Figure 2 风格的"TRACE 对 $\mathrm{TRACE}(0)$ 假设"图，展示不同先验下 TRACE 的可能取值——给读者一个"识别强度"的直观感受。

![[Attachments/hazlett2026/fig1.png]]

*Figure 1。后处理因果结构图*展示 $D, M, Y, U$ 之间的因果关系——$M$ 是对撞变量，对 $M$ 条件化会引入 $D$–$U$ 后门

## 研究设计

### 输入 / 输出 / 适用边界

**输入**：
- 一个处理变量 $D$（实验/准实验中可随机化）
- 一个后处理变量 $M$（理论上关心的"响应"标志，**不要直接条件化**）
- 一个结果变量 $Y$
- 一个或多个预处理协变量 $X$
- 理论或上下文对 $M$ 与 $Y$ 关系的理解

**输出**：
- 无假设修剪界：$\mathrm{TRACE} \in [a, b]$
- 在 $\mathrm{TRACE}(0)$ 假设下的收紧界：$\mathrm{TRACE} \in [a', b']$
- 当 Type 3 + 单调性满足时：TRACE 点估计 $= E[Y(1) \mid M(1)=1]$
- 配套的自助法（bootstrap）置信区间

**适用边界**：
- 适用：所有 4 种 Type 情形；可观察 $M$（最好）；研究者在"在响应子群中的效应"上有真实兴趣
- 不适用：把 $M$ 看作纯粹的"控制变量"而非机制的情形（应改用中介分析）；没有可信的 $\mathrm{TRACE}(0)$ 假设的情形（修剪界可能太宽）
- 警示适用：$M$ 难以观察或只能在处理组观察时——修剪界显著变宽

### 实施流程 / 步骤分解

实施 TRACE 分析的 6 步流程：

Step 1（理论准备）：确定研究属于 4 种 Type 中的哪一种。明确 $M$ 的"响应"含义。

Step 2（计算修剪界）：用样本统计量计算
- 估计 $M_{11} = \Pr(M(1) = 1)$（控制组 $M=1$ 比例作为估计量）
- 估计 $E[Y(1) \mid M(1) = 1]$（处理组 $M=1$ 的平均 $Y$）
- 在控制组 $Y$ 分布中，按 $M_{11}$ 比例取最低/最高分位数的均值，得到修剪界。

Step 3（施加 $\mathrm{TRACE}(0)$ 假设）：基于理论给出 $\mathrm{TRACE}(0)$ 的合理范围——$C \leq \mathrm{TRACE}(0) \leq D$。常见假设：
- $C = 0$（Type 3 必要条件）
- $C = -\infty, D = 0$（$\mathrm{TRACE}(0)$ 非正，理论推断）
- $C = 0, D = \mathrm{TRACE}$（$\mathrm{TRACE}(0) \leq \mathrm{TRACE}$，Type 1 隐含的"响应组效应不小于非响应组"）

Step 4（代数收紧界）：用恒等式 $\mathrm{TRACE} = \frac{1}{1-M_{11}}\left[ E[Y(1) \mid M(1)=1] - M_{11} \cdot E[Y(0) \mid M(1)=1] \right] - \frac{M_{11}}{1-M_{11}} \cdot \mathrm{TRACE}(0)$，代入 $\mathrm{TRACE}(0)$ 范围，得到收紧的 TRACE 范围。

Step 5（自助法置信区间）：用自助法重复 Step 2–4，得到 TRACE 界的 95% 置信区间。

Step 6（敏感性分析）：报告不同 $\mathrm{TRACE}(0)$ 假设下界的变化（Figure 2 风格的图）。

**关键调优参数**：修剪的分位数（默认按 $M_{11}$ 比例）、自助法重复次数（$\geq 1000$）、$\mathrm{TRACE}(0)$ 假设的不同情形。

**收敛性 / 计算成本**：修剪界解析计算 $O(n \log n)$；自助法加 $\times B$ 倍（如 1000），仍可在分钟级完成。

```mermaid
flowchart TD
    S1["Step 1 理论准备：判定 Type 1–4 情形"]
    S2["Step 2 计算无假设修剪界"]
    S3["Step 3 施加 TRACE(0) 假设范围"]
    S4["Step 4 代数收紧得 TRACE 界"]
    S5["Step 5 自助法置信区间"]
    S6["Step 6 敏感性分析：比较不同假设下的界"]
    S1 --> S2 --> S3 --> S4 --> S5 --> S6
```

### 设计意图与 trade-off

**为什么选择主分层作为框架？**

主分层框架（Frangakis, Rubin 2002）是处理"潜在中介变量"问题的标准工具——它把后处理变量的潜在取值 $M(0), M(1)$ 纳入模型，避免了直接对 $M$ 条件化引入的对撞偏倚。TRACE 在这个框架内选择了一个新的切片（"如果被处理则会取特定 $M$ 值的子群"），既不与 LATE 重合（依从者 + 恒取者），也不与 SACE 重合（仅恒取者），也不与 CDE 重合（直接效应，不含 $M$ 的中介作用）。

**为什么 TRACE 优于既有估计目标在响应子群问题中？**

| 估计目标 | 子群 | 关键假设 | TRACE 的相对优势 |
|---|---|---|---|
| 朴素条件化 | $M=1$ | 无 | TRACE 无对撞偏倚 |
| LATE | 依从者（$M(1)=1, M(0)=0$） | 单调性 + 排他性假设 | TRACE 不需排他性假设（保留 $D \to Y$ 的直接效应） |
| SACE | 恒取者（$M(1)=1, M(0)=1$） | 无 | TRACE 包括依从者，样本量更大 |
| CDE | 全体 | 序贯可忽略性 | TRACE 不需此强假设 |
| $\mathrm{DIM}_{M=1}$ | $M=1$ | 无 | $\mathrm{DIM}_{M=1}$ = TRACE + 偏项；TRACE 显式给出偏项 |

**作者的关键设计选择**：选择**新建估计目标（TRACE）**而非**改造既有估计目标**——通过明确"在响应子群中的总效应"这一目标，让理论与方法直接对齐，避免既有估计目标内部的概念混乱（如 LATE 是否包含恒取者的争议）。

**与 Imai, Keele, Tingley (2010) 的关系**：中介分析的估计目标（CDE、自然直接效应、自然间接效应）在序贯可忽略性假设下可识别；当该假设不成立时，需要界——这正是本文思路的延伸（从"中介效应界"到"响应子群效应界"）。

**理论与实践的差距**：本文的 TRACE 框架对 4 种 Type 情形给出系统识别策略，但应用时仍需研究者用理论判断自己的情形属于哪一类。这一判断本身可能存在争议——是实践中最容易出错的地方。

## 结果

**Figure 1**。展示后处理问题的因果结构：$D$ 影响 $Y$，可能通过 $M$；$M$ 与 $Y$ 之间可能存在未观测混杂 $U$。

> 解读：直观呈现后处理偏误的来源——对 $M$ 条件化会打开 $D$–$U$ 后门路径。


**Figure 2**。在 Liberia 实证中，TRACE 在不同 $\mathrm{TRACE}(0)$ 假设下的取值范围。无假设修剪界：$[-0.438, 0.397]$；施加 $\mathrm{TRACE}(0) \leq 0$ 假设：下界由 $-0.438$ 收紧至 $0$；单调性假设下进一步收紧。

> 解读：展示 TRACE 界对 $\mathrm{TRACE}(0)$ 假设的敏感性——给读者一个'识别强度'的直观感受。

![[Attachments/hazlett2026/fig2.png]]

*Figure 2。Liberia 实证中 TRACE 界对 $\mathrm{TRACE}(0)$ 假设的敏感性*

*Figure 2。Liberia 实证中 TRACE 界对 $\mathrm{TRACE}(0)$ 假设的敏感性*展示不同先验下识别强度——给读者一个'我能多紧地识别 TRACE'的工具

## 结论与启示

本文在政治学方法论研究中做出了三重贡献。第一，**新识别目标**：提出 TRACE，解决了"在响应子群中评估处理效应"这一普遍但困难的问题的识别——填补了朴素条件化（对撞偏倚）、LATE（需排他性假设）、SACE（仅恒取者）、中介分析（需序贯可忽略性）之间的空白。

第二，**系统化识别策略**：证明无假设修剪界是尖锐的、单调性下能收紧、Type 3 情形下能点识别——给研究者一个"按 4 种 Type 情形逐步推进识别"的标准化流程。

第三，**3 个实证示例**：Liberia 社区警务、Broockman-Kalla 当面谈话、警察感知种族——覆盖 Type 1/2/3 各种情形，证明方法在不同场景下的可操作性。

对后续研究的启示：（1）在 4 种后处理问题类型中，研究者应根据 $M$ 与 $Y$ 的关系选择最合适的识别策略；（2）无假设修剪界应作为最低基线报告，让读者知道"在零假设下能识别什么"；（3）收紧界时必须明确说明"用了什么先验"，让读者评估结论对先验的敏感性。

局限性：本文主要在随机分配设置下讨论；观察研究中还需要条件可忽略性。

## 文献网络

- [[frangakis2002]] — 本文引用：Frangakis & Rubin (2002) — 主分层框架奠基
- [[imai2010]] — 本文引用：Imai, Keele, Tingley (2010) — 因果中介分析框架
- [[montgomery2018]] — 本文引用：Montgomery, Nyhan, Torres (2018) — 后处理条件化偏误的实证警示
- [[imbens1994]] — 同议题：Imbens & Angrist (1994) — LATE 框架，本文与 LATE 做系统对比
- [[manski1990]] — 本文引用：Manski (1990) — 部分识别理论奠基

## 证明附录

> [!warning] 讲解由 LLM 生成，请回到原文核对
> 本附录按作者原文中 Theorem / Proposition / Lemma / Remark 等结果的顺序展开；若原文未使用编号标签，则按内容给出描述性标题。每条讲解 ≤ 2000 字，附录顶部含 TOC 索引便于跳读。

### 目录

- [TRACE 的无假设修剪边界（式 6–7）（Proposition，p. 5）](#trim-bounds)
- [修剪边界的尖锐性（Proposition，p. 5）](#sharpness)
- [结合 TRACE(0) 假设的收紧边界（Proposition，p. 7）](#combined-bounds)
- [单调性修剪边界（式 16–20）（Proposition，p. 10）](#monotonicity-bounds)
- [TRACE(0) = 0 时的点识别（Proposition，p. 10）](#trace0-zero)

### TRACE 的无假设修剪边界（式 6–7）（Proposition，p. 5） {#trim-bounds}

> **作者原文陈述**：For the trimming bounds on the TRACE: $E[Y(0) \mid M(1) = 1]$ is bounded between the average outcome among controls in the lowest and highest $M_{11}$ fractions of the control outcome distribution, where $M_{11} = \Pr(M(1) = 1)$.

> **原文 LaTeX**：
>
> $$
> Y(0)_{\text{low}}^{M_{11}} \leq E[Y(0) \mid M(1)=1] \leq Y(0)_{\text{top}}^{M_{11}}
> $$

**讲解**（internal，置信度 0.85）：

这一结果给出**修剪界**的解析形式——在无任何额外假设时，TRACE 的最弱识别结果。

**核心论断**：未观测变量 $E[Y(0) \mid M(1) = 1]$（控制组中"如果被处理会取 $M=1$ 值"的子群的潜在 $Y$）虽然不可直接估计，但其取值范围由控制组 $Y$ 分布的极端分位数决定：
- 下界：控制组 $Y$ 分布中最低 $M_{11}$ 比例的均值
- 上界：控制组 $Y$ 分布中最高 $M_{11}$ 比例的均值

其中 $M_{11} = \Pr(M(1) = 1)$ 是"如果被处理会取 $M=1$ 值"的子群比例——可由控制组 $M=1$ 比例作为估计量。

**直觉解释**：在控制组中，$Y$ 取值最低的 $M_{11}$ 比例对应"即便被处理，$Y$ 也会很低"的人；最高 $M_{11}$ 比例对应"即便被处理，$Y$ 也会很高"的人。这两个极端值定义了 TRACE 的最坏情形。

**为什么这个界是尖锐的（sharp）？**：作者证明，不引入任何额外假设时，$E[Y(0) \mid M(1)=1]$ 可以取到这两个极端值中的任何一个——具体来说，假设"潜在结果极端重排"是可能的（虽然通常不现实）。所以修剪界不能更紧。

**计算实现**：从数据中取控制组 $Y$ 分布的 $0\%$、$M_{11}\%$、$100\% - M_{11}\%$、$100\%$ 分位数即可。

**直觉总结**：修剪界是"在不引入任何先验时的诚实回答"——告诉读者"在什么都不知道的情况下，TRACE 至少在 $[a, b]$ 之间"。这一界是后续用 $\mathrm{TRACE}(0)$ 假设收紧的起点。

**关键步骤**：

- 定义 $M_{11} = \Pr(M(1) = 1)$，可由控制组 $M=1$ 比例估计
- 在控制组 $Y$ 分布中，按 $M_{11}$ 比例取最低/最高分位数的均值
- 这两个均值定义 $E[Y(0) \mid M(1)=1]$ 的最弱可识别界
- 证明：在所有可想象的潜在结果重排中，$E[Y(0) \mid M(1)=1]$ 必落在 $[\text{low}, \text{top}]$ 之间

> 💡 **直觉**：在最坏情形下（不对潜在结果作任何假设），$E[Y(0) \mid M(1)=1]$ 取控制组 $Y$ 分布的极端分位数。

### 修剪边界的尖锐性（Proposition，p. 5） {#sharpness}

> **作者原文陈述**：The trimming bounds are sharp: there exist potential outcomes consistent with the observed data and any assumption set such that the bounds are achieved.

> **原文 LaTeX**：
>
> $$
> \forall y_{\text{low}}, y_{\text{top}} \in [Y(0)_{\text{low}}^{M_{11}}, Y(0)_{\text{top}}^{M_{11}}], \exists (Y(0), Y(1), M(0), M(1)) \text{ consistent with data such that } E[Y(0) \mid M(1)=1] = y
> $$

**讲解**（internal，置信度 0.82）：

这一结果证明修剪界是**尖锐的**（sharp）——没有额外假设时无法进一步收紧。

**核心论断**：对于修剪界内部的任意值 $y \in [\text{low}, \text{top}]$，都存在一个与观察数据一致的潜在结果配置 $(Y(0), Y(1), M(0), M(1))$，使得 $E[Y(0) \mid M(1)=1] = y$。这意味着修剪界是"最紧的可能界"——任何更紧的界都需要排除某些 $y$ 取值，即引入额外假设。

**直觉解释**：修剪界之所以是尖锐的，是因为作者证明了"潜在结果可以任意重排"——只要重排后的结果仍满足观察数据（控制组 $M=1$ 比例、处理组 $M=1$ 比例、处理组 $Y$ 均值等），那么 $E[Y(0) \mid M(1)=1]$ 可以取到任意值。

**为什么这个性质重要？**：它告诉读者"修剪界是诚实的最坏情形"——如果你想让它更紧，必须付出假设的代价（单调性、$\mathrm{TRACE}(0)$ 范围等）。这一性质是"用 $\mathrm{TRACE}(0)$ 假设收紧"策略的合法性基础。

**直觉总结**：修剪界是"免费午餐（free lunch）"——在零假设下你能得到的最紧界。要更紧，就必须引入假设并承担误设风险。

**关键步骤**：

- 构造潜在结果的反例：给定 $y \in [\text{low}, \text{top}]$，构造 $(Y(0), Y(1), M(0), M(1))$ 配置
- 验证构造的潜在结果与所有观察统计量一致（控制组 $M=1$ 比例、处理组 $Y$ 均值等）
- 计算新配置下的 $E[Y(0) \mid M(1)=1]$，确认等于 $y$
- 结论：修剪界内的每个值都可实现 → 界尖锐

> 💡 **直觉**：对潜在结果作任何不违反观察数据的重排，$E[Y(0) \mid M(1)=1]$ 都可能变化——所以修剪界是零假设下的最紧界。

### 结合 TRACE(0) 假设的收紧边界（Proposition，p. 7） {#combined-bounds}

> **作者原文陈述**：Combining the trimming bounds (无假设修剪边界) with an assumption that $\mathrm{TRACE}(0) \leq C$ yields a tighter bound: $\mathrm{TRACE} \in [E[Y(1) \mid M(1)=1] - (1-M_{11})C/M_{11} - Y(0)^{M_{11}}_{\text{top}},\; E[Y(1) \mid M(1)=1] - (1-M_{11})C/M_{11} - Y(0)^{M_{11}}_{\text{low}}]$.

> **原文 LaTeX**：
>
> $$
> \text{TRACE}(0) \leq C \Rightarrow \text{TRACE} \geq \frac{E[Y(1) \mid M(1)=1] - (1-M_{11})C/M_{11} - Y(0)_{\text{top}}^{M_{11}}}{M_{11}}
> $$

**讲解**（internal，置信度 0.83）：

这一结果展示如何用 $\mathrm{TRACE}(0)$ 假设代数收紧修剪界。

**核心论断**：当研究者对 $\mathrm{TRACE}(0)$ 有上界假设（如 $\mathrm{TRACE}(0) \leq C$），可将 $C$ 代入恒等式代数收紧 TRACE 的下界。

**恒等式回顾**：
$$\mathrm{TRACE} = \frac{1}{M_{11}}\left[ E[Y(1) \mid M(1)=1] - (1-M_{11}) \cdot E[Y(0) \mid M(1)=1] \right] - \frac{1-M_{11}}{M_{11}} \cdot \mathrm{TRACE}(0)$$

代入 $\mathrm{TRACE}(0) \leq C$：
$$\mathrm{TRACE} \geq \frac{1}{M_{11}}\left[ E[Y(1) \mid M(1)=1] - (1-M_{11}) \cdot E[Y(0) \mid M(1)=1] \right] - \frac{1-M_{11}}{M_{11}} \cdot C$$
$$= \frac{1}{M_{11}}\left[ E[Y(1) \mid M(1)=1] - (1-M_{11}) \cdot \left( E[Y(0) \mid M(1)=1] + C \right) \right]$$

用修剪界替换 $E[Y(0) \mid M(1)=1]$ → 得到最终收紧界。

**常见 $C$ 的设定**：
- $C = 0$（$\mathrm{TRACE}(0)$ 非正）→ 下界收紧最显著
- $C = -\infty$（无假设）→ 退化为修剪界
- $C = E[Y(1) \mid M(1)=1]$（$\mathrm{TRACE}(0) \leq \mathrm{TRACE}$，Type 1 隐含）→ 进一步收紧

**直觉总结**：$\mathrm{TRACE}(0)$ 的上界假设能"拉低"TRACE 的下界——因为 TRACE 和 $\mathrm{TRACE}(0)$ 共享"总效应"，约束一边能收紧另一边。

**关键步骤**：

- 写出 TRACE 与 $\mathrm{TRACE}(0)$ 的恒等式
- 代入 $\mathrm{TRACE}(0) \leq C$，得到 TRACE 的下界表达式
- 用修剪界替换未识别的 $E[Y(0) \mid M(1)=1]$
- 得到收紧的 TRACE 区间

> 💡 **直觉**：约束非响应组的处理效应 → 收紧响应组的处理效应。两者共享总效应，约束一边自动收紧另一边。

### 单调性修剪边界（式 16–20）（Proposition，p. 10） {#monotonicity-bounds}

> **作者原文陈述**：Under monotonicity of M in D ($M(1) \geq M(0)$), the trimming bounds on the TRACE are tighter: $\mathrm{TRACE} \in [Y(1)_{M(1)=1} - Y(0)^{M_{11}}_{\text{top}},\; Y(1)_{M(1)=1} - Y(0)^{M_{11}}_{\text{low}}]$.

> **原文 LaTeX**：
>
> $$
> M(1) \geq M(0) \Rightarrow \text{monotonicity-based MT bounds apply}
> $$

**讲解**（internal，置信度 0.8）：

这一结果给出**单调性假设下**更紧的修剪界。

**核心论断**：若假设 $M$ 在 $D$ 上单调（$M(1) \geq M(0)$，即不存在逆反者），则未观测的 $E[Y(0) \mid M(1) = 1]$ 可被进一步约束：
- 在 $M(1) = 1$ 的子群中，无逆反者意味着 $M(0) = 0$（依从者或恒取者）；
- 在控制组 $M=1$ 的子群中，全部是恒取者；
- 所以 $E[Y(0) \mid M(1) = 1]$ 中恒取者部分可由 $E[Y \mid D=0, M=1]$ 识别；
- 依从者部分仍需界（界更窄，因为依从者比例被约束）。

**为什么单调性能收紧？**：因为它消除了逆反者这一最棘手的子群（他们的潜在结果 $M(0)=1$ 与 $M(1)=0$ 是反直觉的）。逆反者比例 $\pi_{\text{Def}} = \Pr(\text{Def})$ 可识别为 0（假设下），让依从者和恒取者之间的转换关系变清晰。

**单调性下的界公式**：
$$\mathrm{TRACE}^{\text{MT}}_{\text{low}} = E[Y(1) \mid M(1)=1] - E[Y(0) \mid M(1)=1]^{\text{MT}}_{\text{high}}$$
$$\mathrm{TRACE}^{\text{MT}}_{\text{high}} = E[Y(1) \mid M(1)=1] - E[Y(0) \mid M(1)=1]^{\text{MT}}_{\text{low}}$$

其中 $E[Y(0) \mid M(1)=1]^{\text{MT}}_{\text{high}}$ 与 $E[Y(0) \mid M(1)=1]^{\text{MT}}_{\text{low}}$ 是用控制组 $Y$ 分布 + $\pi_C$ 比例计算的更紧界（$\pi_C$ 是依从者在 $M(1)=1$ 群体中的比例）。

**直觉总结**：单调性让研究者知道"如果被处理会取 $M=1$"的人里有哪些是不论是否被处理都会取 $M=1$ 的（恒取者，可识别），有哪些是只在被处理时取 $M=1$ 的（依从者，需界但更窄）。

**关键步骤**：

- 假设 $M(1) \geq M(0)$，无逆反者
- 识别恒取者比例 = 控制组 $M=1$ 比例（$= \pi_{AT}$）
- 依从者比例 $\pi_C$ =（处理组 $M=1$ 比例 - 控制组 $M=1$ 比例）/ 处理组 $M=1$ 比例（可识别）
- $E[Y(0) \mid M(1)=1] = E[Y(0) \mid \text{AT}] \times \frac{\pi_{AT}}{\pi_{AT}+\pi_C} + E[Y(0) \mid C] \times \frac{\pi_C}{\pi_{AT}+\pi_C}$
- 第一项已识别；第二项用控制组 $Y$ 分布的 $\pi_C$ 比例分位数给界

> 💡 **直觉**：单调性把未识别的 $E[Y(0) \mid M(1)=1]$ 拆成已识别的恒取者部分 + 更窄的依从者部分。

### TRACE(0) = 0 时的点识别（Proposition，p. 10） {#trace0-zero}

> **作者原文陈述**：Under the assumption that $\mathrm{TRACE}(0) = 0$ (i.e., the treatment has no effect on Y for units that would not respond in M), the TRACE is point identified as $E[Y(1) \mid M(1) = 1]$.

> **原文 LaTeX**：
>
> $$
> \text{TRACE}(0) = 0 \Rightarrow \text{TRACE} = E[Y(1) \mid M(1)=1]
> $$

**讲解**（internal，置信度 0.9）：

这一结果给出 Type 3 必要条件中介情形下的**点识别**结果。

**核心论断**：若非响应组（$\mathrm{TRACE}(0)$）的处理效应为 0，则响应组（TRACE）的处理效应**点识别**为 $E[Y(1) \mid M(1) = 1]$——即处理组中 $M=1$ 群体的平均 $Y$。

**关键论证**：
- 定义非响应组 = $M(1) = 0$ 子群
- 定义响应组 = $M(1) = 1$ 子群
- 总效应 $E[Y(1) - Y(0)] = \Pr(M(1)=1) \times \mathrm{TRACE} + \Pr(M(1)=0) \times \mathrm{TRACE}(0) = \Pr(M(1)=1) \times \mathrm{TRACE} + 0$
- 所以 $\Pr(M(1)=1) \times \mathrm{TRACE} = E[Y(1) - Y(0)]$
- 而 $E[Y(1) - Y(0)]$ 在随机分配（random assignment）下可识别 $= E[Y \mid D=1] - E[Y \mid D=0]$
- 所以 $\mathrm{TRACE} = (E[Y \mid D=1] - E[Y \mid D=0]) / \Pr(M(1)=1) = E[Y(1) \mid M(1)=1]$

**为什么 Type 3 情形满足 $\mathrm{TRACE}(0) = 0$？**：Type 3 是 $M$ 为 $Y$ 的必要条件——$M=0$ 时 $Y$ 必然为 0。那么对 $M(1)=0$ 的人，即便 $D=1$，$Y(1)$ 仍为 0；同时 $Y(0) = 0$（这些人不被处理时也无 $M=0 \Rightarrow Y=0$）。所以 $Y(1) - Y(0) = 0 - 0 = 0$ → $\mathrm{TRACE}(0) = 0$。

**直觉总结**：当 $M$ 是 $Y$ 的必要条件，且 $M(1)=0$ 的子群 $Y$ 必然为 0 时，TRACE 与简单均值估计的差异消失了——点识别。这一情形在示例 1（警察拦截 → 警察暴力）中完美应用。

**应用条件**：(1) $M$ 是 $Y$ 的必要条件（$M=0 \Rightarrow Y=0$）；(2) 可排除逆反者（使得 $M(1)=0$ 群体仅含恒不取者）；(3) 实验或可忽略处理分配。

**关键步骤**：

- 识别总效应 $E[Y(1) - Y(0)] = E[Y \mid D=1] - E[Y \mid D=0]$
- 分解总效应 $= \Pr(M(1)=1) \times \mathrm{TRACE} + \Pr(M(1)=0) \times \mathrm{TRACE}(0)$
- Type 3 假设 $M=0 \Rightarrow Y=0$，所以 $M(1)=0$ 子群 $Y(1)=Y(0)=0$ → $\mathrm{TRACE}(0)=0$
- 代入得 $\mathrm{TRACE} = (E[Y \mid D=1] - E[Y \mid D=0]) / \Pr(M(1)=1)$
- 化简 $= E[Y(1) \mid M(1)=1] = E[Y \mid D=1, M=1]$

> 💡 **直觉**：当 $M$ 是 $Y$ 的必要条件时，非响应组的处理效应自动为 0 → TRACE 与简单均值估计一致 → 点识别。

## 方法复现报告

→ [[Hazlett_2026_Post-Treatment_方法复现报告]]
