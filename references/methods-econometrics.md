# 计量经济学方法库

> 何时加载本文件：精读或复现涉及计量因果识别方法（DID/IV/RDD/面板固定效应/匹配/合成控制/事件研究）的论文时；
> 按需只读相关条目，不必全读。frontmatter 的 `methods` 标签优先取各条目名。

使用说明：每个条目按"定位 → 识别假设 → 计量式 → 实现要点 → 威胁与诊断 → 检查点"组织。
填写精读笔记 JSON 的 research_design / method_explanation 字段时，以"关键识别假设"小节为核对清单；
填写复现报告时，以"精读与复现检查点"为跑码前后的核对清单。

## 1. 双重差分（DID）

**一句话定位**：利用处理组与对照组在政策前后的结果差分之差识别平均处理效应（ATE），
适用于有明确政策时点、面板或重复截面数据的情形。

**关键识别假设**：
- 平行趋势假设（parallel trends）：若无处理，两组结果的时间趋势相同；这是核心假设，只能间接检验（看事前趋势）；
- 无同期混淆事件：政策时点没有其他只影响处理组的冲击；
- 无预期效应（anticipation）：个体不在政策前提前反应；
- 交错 DID（staggered DID）额外要求：处理效应在同组内不随已处理时长剧烈变化，否则双向固定效应（TWFE）估计量会因"坏对照组"（已处理组被当作对照）产生偏误甚至符号反转。

**基本计量式**：

$$
Y_{it} = \alpha_i + \lambda_t + \beta\, D_{it} + X_{it}'\gamma + \varepsilon_{it}
$$

其中 $D_{it}$ 为处理哑变量，交错时点下 $\beta$ 的 TWFE 估计是对各组各期处理效应的加权平均，
权重可能为负（Goodman-Bacon 分解）。现代替代估计量：

- Callaway–Sant'Anna(2021)：以"从未处理组/尚未处理组"为对照，先估计组-期平均处理效应 $ATT(g,t)$ 再聚合；
- Sun–Abraham(2021)：事件研究口径，按队列（cohort）分层加权；
- de Chaisemartin–D'Haultfœuille（dCdH）、Borusyak–Jaravel–Spiess 插补法：逻辑类似，均为"干净对照"路线。

**实现要点**：
- Stata：`reghdfe y treat, absorb(id time) cluster(id)`；交错情形用 `csdid`、`did_imputation`、`eventstudyinteract`；
- R：`fixest::feols(y ~ treat | id + time, cluster = ~id)`；交错情形用 `did`（Callaway–Sant'Anna）、`didimputation`、`fixest::sunab()`；
- Python：`linearmodels.PanelOLS` 或 `pyfixest`；交错情形用 `differences`（Callaway–Sant'Anna 移植）或导出至 R/Stata 处理。

**常见威胁与诊断检验**：
- 平行趋势不成立：画事件研究图看事前期系数是否显著异于 0（注意事前检验功效低，不显著≠成立）；
- 组间可比性差：核对基期协变量平衡表（balance table）；
- 依时间变化的混淆因素：加入组-期层面的控制变量或组特定线性趋势做稳健性；
- 标准误低估：在处理分配层级（州/市）聚类（cluster）；组数少时用 wild bootstrap。

**精读与复现检查点**：
- 读论文时问：处理时点是否交错？用的是 TWFE 还是现代估计量？事前趋势图给了吗、几期？聚类层级与处理分配层级一致吗？对照组是否可能也被政策波及（溢出）？
- 跑代码时核对：对照复现包中处理变量的构造规则与论文描述；重画事件研究图核对事前系数；若是 2021 年后的论文仍用交错 TWFE 且无异质性检验，在批判部分记下这一点；确认 `absorb`/`feols` 的固定效应维度与聚类设定与论文一致。

## 2. 工具变量（IV/2SLS）

**一句话定位**：当核心解释变量与误差项相关（遗漏变量、反向因果、测量误差）时，
借助只通过该变量影响结果的外生工具识别局部平均处理效应（LATE）。

**关键识别假设**：
- 相关性（relevance）：工具 $Z$ 与内生变量 $X$ 相关，可检验（一阶段 F 统计量）；
- 排他性约束（exclusion restriction）：$Z$ 只通过 $X$ 影响 $Y$，不可直接检验，只能靠制度背景论证；
- 独立性：$Z$ 与潜在结果无关（类似随机分配）；
- 单调性（monotonicity）：不存在"defier"（工具使其反向选择处理的个体），保证估计的是 compliers 的 LATE。

**基本计量式**（两阶段最小二乘，2SLS）：

$$
\text{一阶段： } X_i = \pi_0 + \pi_1 Z_i + W_i'\phi + u_i; \qquad
\text{二阶段： } Y_i = \beta_0 + \beta_1 \hat{X}_i + W_i'\delta + \varepsilon_i
$$

**实现要点**：
- Stata：`ivregress 2sls y (x = z), robust` 或 `ivreg2`（报告弱工具检验）；
- R：`fixest::feols(y ~ 1 | x ~ z)` 或 `ivreg::ivreg()`；
- Python：`linearmodels.iv.IV2SLS`。

**常见威胁与诊断检验**：
- 弱工具变量（weak IV）：一阶段 F < 10（单一工具的经验门槛）需警惕；报告 Kleibergen–Pagan rk Wald F（异方差稳健）；弱工具下改用 Anderson–Rubin 置信区间或 LIML；
- 排他性受疑：看论文是否给出"工具→结果"不存在其他渠道的论证与安慰剂检验；
- 过度识别检验（Hansen J）：仅在工具数 > 内生变量数时可用，通过不代表所有工具都外生；
- 内生性检验（Durbin–Wu–Hausman）：检验 $X$ 是否真的内生，不内生则 OLS 更有效。

**精读与复现检查点**：
- 读论文时问：工具的制度来源是什么、排他性论证是否可信？报告了一阶段 F 吗（还是藏在附录）？结论是 LATE——compliers 是谁、外推到总体是否合理？工具是历史的/自然的，是否存在遗留渠道？
- 跑代码时核对：一阶段系数符号与显著性是否与原文一致；标准误是否为 IV 稳健标准误（手算两阶段会得到错误标准误）；样本在 IV 与 OLS 回归中是否一致（不一致则对比无意义）。

## 3. 断点回归（RDD）

**一句话定位**：利用处理在运行变量（running variable）某阈值处的不连续分配，
比较阈值两侧个体来识别阈值处的局部因果效应。

**关键识别假设**：
- 无精确操纵（no precise manipulation）：个体不能精确控制运行变量跨过阈值，否则两侧不可比；
- 连续性：阈值处除处理外，其他潜在结果与协变量均连续变化；
- 模糊断点（fuzzy RDD）额外要求（类似 IV）：阈值处处理概率的跳跃单调、且只通过处理影响结果。

**基本计量式**（参数形式；实践中更常用局部线性非参数估计）：

$$
Y_i = \alpha + \tau D_i + f(R_i - c) + D_i \cdot g(R_i - c) + \varepsilon_i
$$

- 锋利断点（sharp RDD）：$D_i = \mathbf{1}[R_i \geq c]$，阈值完全决定处理，$\tau$ 直接由跳跃识别；
- 模糊断点（fuzzy RDD）：阈值只改变处理概率，$\tau = \dfrac{\text{阈值处 } Y \text{ 的跳跃}}{\text{阈值处 } D \text{ 的跳跃}}$（Wald 形式，等价于以阈值为工具的 IV）。

**实现要点**：
- Stata：`rdrobust y r`（默认局部线性 + MSE 最优带宽），`rdplot` 画图；
- R：`rdrobust::rdrobust(y, r)`（与 Stata 同源包），`rddensity` 做操纵检验；
- Python：`rpy2` 调 rdrobust，或 `rdrobust` 的官方 Python 版（`pip install rdrobust`）。

**常见威胁与诊断检验**：
- 断点操纵：McCrary 密度检验（运行变量在阈值处密度是否连续）；协变量在阈值处是否平衡；
- 带宽与多项式阶数敏感性：报告不同带宽（0.5×/2×最优带宽）下的稳健性；避免高阶全局多项式，优先局部线性/二次；
- 甜甜圈效应（donut RDD）：阈值附近观测可能被操纵时，剔除邻近点重做；
- 推断：采用 rdrobust 的偏差校正稳健置信区间，不要只看常规 p 值。

**精读与复现检查点**：
- 读论文时问：运行变量是什么、能否被操纵（分数/年龄/收入门槛常被刷）？给没给密度检验与协变量平衡图？带宽怎么选的、有没有带宽敏感性？是 sharp 还是 fuzzy、一阶段跳跃多大？
- 跑代码时核对：阈值 $c$ 与运行变量的中心化（$R_i - c$）是否与原文一致；复现 `rdplot` 图看跳跃是否肉眼可见；带宽算法版本差异（rdrobust 版本不同结果可能略有出入）需记录；核对模糊设计的一阶段（处理概率跳跃）是否复现。

## 4. 面板固定效应（Panel Fixed Effects）

**一句话定位**：利用个体维度（及时间维度）的固定效应吸收所有不随时间（及个体）变化的可观测与不可观测混淆因素，
是应用最广的基础面板方法，也是 DID 等设计的载体。

**关键识别假设**：
- 严格外生性：时变回归元与各期误差项无关（控制个体与年份效应后，无随时间变化的混淆）；
- 识别来自组内变异（within variation）：变量在个体内随时间必须有足够变化，否则系数靠少数变异支撑。

**基本计量式**（双向固定效应，TWFE）：

$$
Y_{it} = \alpha_i + \lambda_t + \beta X_{it} + \varepsilon_{it}
$$

**实现要点**：
- Stata：`reghdfe y x, absorb(id year) cluster(id)`（替代旧式 `xtreg, fe`）；
- R：`fixest::feols(y ~ x | id + year, cluster = ~id)`；
- Python：`linearmodels.PanelOLS(y, x, entity_effects=True, time_effects=True)` 或 `pyfixest`。

**常见威胁与诊断检验**：
- TWFE 用于交错处理时的负权重问题（见 DID 条目）：这是近年文献最大雷区，先判断论文设计是否属于该情形；
- 序列相关导致标准误低估：至少聚类到个体层；常见稳健性做法是汇报更高层级聚类；
- 组内估计的衰减偏误（attenuation bias）：测量误差在组内转换后被放大，组内变异小时尤其严重；
- 偶然参数问题：短面板（T 小）下个体效应估计噪声大，线性面板下可接受，非线性模型（logit FE）需谨慎。

**精读与复现检查点**：
- 读论文时问：固定效应吸收了什么层级的混淆（个体？年份？行业×年份？）？识别变异来自哪里（谁在变）？聚类层级合理吗？关键自变量的组内变异有多大？
- 跑代码时核对：`absorb`/固定效应维度与论文完全一致；单例观测（singleton）的处理方式（reghdfe 默认剔除，会改变样本）；聚类设定；如论文用 `xtreg` 而你用 `reghdfe`，点数应一致、标准误可能略异，记录在复现对照备注里。

## 5. 匹配（Matching:PSM/CEM）

**一句话定位**：在可观测协变量上把处理组与对照组配成可比样本，
依赖"基于可观测变量的选择"（selection on observables），常与 DID 联用（PSM-DID）。

**关键识别假设**：
- 条件独立假设（CIA / unconfoundedness）：给定协变量 $X$，处理分配与潜在结果独立——本质假设，不可检验；
- 共同支撑（common support / overlap）：处理组与对照组的 $X$ 分布有重叠区域。

**基本计量式**（倾向得分匹配，PSM）：

$$
p(X_i) = \Pr(D_i = 1 \mid X_i), \qquad
\hat{\tau}_{ATT} = \frac{1}{N_1} \sum_{i: D_i=1} \Big( Y_i - \sum_{j \in C(i)} w_{ij} Y_j \Big)
$$

**实现要点**：
- Stata：`teffects psmatch (y) (d x1 x2)`，或 `psmatch2`（用户命令）；CEM 用 `cem`；
- R：`MatchIt`（支持最近邻/PSM/CEM 一站式），`marginaleffects` 做匹配后估计；
- Python：`causalml`、`psmpy`，或 `statsmodels` + 手写最近邻；CEM 实现较少，可走 R。

**常见威胁与诊断检验**：
- 匹配质量：匹配后协变量平衡表，标准化均差（standardized mean difference）< 0.1 为常用门槛；倾向得分直方图看共同支撑；
- 匹配后仍有混杂：CIA 只看可观测变量，论文需论证不可观测因素不重要（或用 PSM-DID 兜底）；
- 估计量选择：最近邻/卡尺/核匹配/半径匹配结果应稳健；有无放回、1:1 还是 1:k 要说清；
- 匹配后的推断：倾向得分是估计出来的，普通标准误无效，用 bootstrap（Abadie–Imbens 指出最近邻匹配 bootstrap 不严格，实践中仍常用）或匹配后回归调整。

**精读与复现检查点**：
- 读论文时问：CIA 可信吗——哪些重要变量没进匹配模型？给了平衡表和共同支撑图吗？匹配后样本损失了多少？是否做了匹配后双重稳健（AIPW）或 PSM-DID?
- 跑代码时核对：倾向得分模型的协变量清单与函数形式（logit/probit）；卡尺、有无放回、匹配比例；匹配后样本量与原文表格一致；CEM 的粗化分箱规则（cem 的 cutpoints）是否写明——这是 CEM 复现最常见的失败点。

## 6. 合成控制法（SCM）

**一句话定位**：为处理单元构造未处理单元的加权组合（"合成对照"），
使其在政策前的结果与协变量轨迹贴合处理单元，适用于单一（或少数）处理单元、长事前期的总量数据。

**关键识别假设**：
- 处理单元的结果可由潜在对照池（donor pool）的凸组合（权重非负、和为 1）良好拟合；
- 无溢出：政策不影响对照池单元；无同期仅冲击处理单元的事件；
- 事前拟合良好：长的、贴合的事前轨迹是事后反事实可信的前提。

**基本计量式**：

$$
\min_{\mathbf{w}} \; ( \mathbf{Y}_1^{pre} - \mathbf{Y}_0^{pre} \mathbf{w} )' V ( \mathbf{Y}_1^{pre} - \mathbf{Y}_0^{pre} \mathbf{w} ),
\quad \text{s.t. } w_j \geq 0,\; \sum_j w_j = 1
$$

处理效应 = 处理后实际值 − 合成值。合成 DID（synthetic DID, Arkhangelsky et al. 2021）在 SCM 权重之上叠加双向固定效应校正，可视为 SCM 与 DID 的折中。

**实现要点**：
- Stata：`synth`（经典）、`sdid`（合成 DID）、`synth_runner`（安慰剂批量跑）；
- R：`Synth`、`tidysynth`（tidy 接口）、`gsynth`；
- Python：`pysyncon`、`scpi` 生态，或 `SparseSC`。

**常见威胁与诊断检验**：
- 事前拟合差：看事前 RMSPE 与轨迹图；拟合差则事后差距不可解释为因果；
- 推断：无传统标准误，用安慰剂检验（placebo in space）——把处理伪分配给每个对照单元，看真实处理单元的效应是否落在安慰剂分布极端；报告安慰剂 p 值（效应排序占比）；
- 时间安慰剂（placebo in time）：把政策时点提前，应无效应；
- 对照池污染：剔除可能受政策波及或经历自身冲击的单元；权重过度集中于少数单元时注意外推风险。

**精读与复现检查点**：
- 读论文时问：对照池怎么选的、剔除了谁？事前拟合图给没给、RMSPE 多大？安慰剂检验做了几个、排位如何？权重表是否披露（哪几个对照撑起合成）？
- 跑代码时核对：预测变量（协变量 + 哪些事前年份的结果）清单与原文一致——这是 SCM 结果最敏感的输入；对照池构成；优化得到的权重向量与原文权重表对照；安慰剂分布图是否复现。

## 7. 事件研究（Event Study）

**一句话定位**：以处理时点为基准把数据对齐到"事件时间"，
估计处理前后各期效应系数，既展示动态效应轨迹，又是 DID 事前趋势检验的标准工具。

**关键识别假设**：与 DID 相同（平行趋势、无预期）；交错时点下同样存在 TWFE 污染，
需用 Sun–Abraham 或 Callaway–Sant'Anna 等按队列分层的估计量。

**基本计量式**：

$$
Y_{it} = \alpha_i + \lambda_t + \sum_{k = -K, \, k \neq -1}^{L} \mu_k \, \mathbf{1}[t - T_i = k] + X_{it}'\gamma + \varepsilon_{it}
$$

其中 $T_i$ 为个体处理时点，通常以 $k = -1$（处理前一期）为基准期省略；
两端常做分箱（binning）处理（$k \leq -K$、$k \geq L$ 合并）。

**实现要点**：
- Stata：`eventstudyinteract`（Sun–Abraham）、`csdid` 输出事件时间聚合、`reghdfe` 手设事件哑变量；
- R：`fixest::feols(y ~ sunab(cohort, period) | id + period)` 或 `i()` 语法，`did` 包的 `aggte(..., type = "dynamic")`；
- Python：`pyfixest` 的 `i()`/`sunab` 等价语法；其余按队列方法建议走 R/Stata。

**常见威胁与诊断检验**：
- 基准期选择：省略哪一期直接决定所有系数解读，读图先看基准期；
- 事前系数显著：提示平行趋势存疑或预期效应；注意多重检验——看整体形态而非单点显著；
- 交错设计下用普通 TWFE 事件研究：事前系数可能因坏对照组而"虚假显著"(Sun–Abraham 2021)，优先看队列稳健估计量；
- 分箱与样本构成变化：事件时间两端的系数由子集样本估计，样本构成随 $k$ 变化会造成轨迹假象。

**精读与复现检查点**：
- 读论文时问：事件研究图是装饰还是核心证据？基准期、置信区间、分箱方式写明了吗？交错设计用了哪个估计量？事前系数形态支持平行趋势吗（还是只是功效不足）？
- 跑代码时核对：事件时间变量构造（$t - T_i$）与基准期设定；分箱端点；复现图与原文逐点对照（系数与置信区间）；若原文用 TWFE 而你用 Sun–Abraham 重估，差异本身应写入复现报告的"扩展检验"部分。

## 附：方法标签对照

frontmatter `methods` 字段取值（与 obsidian-conventions.md 第 6 节一致）：
`DID`、`IV`、`RDD`、`面板固定效应`、`匹配`、`合成控制`、`事件研究`；
一文多方法全部列出，主方法在前（如 `["DID", "事件研究"]`）。
