---
citekey: benoit2025
title: "Using large language models to analyze political texts through natural language understanding"
authors: ["Benoit, Kenneth", "De Marchi, Scott", "Laver, Conor", "Laver, Michael", "Ma, Jinshuai"]
year: 2025
venue: "American Journal of Political Science"
doi: "10.1111/ajps.70050"
methods: ["文本分析", "大语言模型（LLM）", "自然语言理解", "集成方法", "政治学方法论"]
contribution_focus: ["new_process", "new_method"]
tags: ["LLM", "文本分析", "政治学方法论", "自然语言理解", "专家调查", "政党立场估计"]
status: 已读
rating: 4
related: ["[[benoit2020]]", "[[grimmer2013]]", "[[manifesto2017]]", "[[lemes2025]]"]
replication_link: [[Benoit_2025_LLM_方法复现报告]]
created: 2026-08-27
updated: 2026-08-28
---

# Using large language models to analyze political texts through natural language understanding

> **译名**：用大语言模型通过自然语言理解分析政治文本

> [!note] 我的阅读感受（留给你自己）
> （此区域供你手写个人阅读感受：印象最深的论点、存疑之处、与自身研究的关联等。笔记生成时此处为空，请随时补写；重新渲染时会自动保留你已写下的内容。）

**贡献类型标签**：new_process, new_method

## 摘要与关键词

大语言模型（large language model，LLM）为使用自然语言理解（natural language understanding，NLU）分析政治文本提供了一种可扩展的、相对人工专家的替代方案。依赖人工专家的定性 NLU 方法严重受限于成本和可扩展性。统计文本即数据方法虽然可扩展，但依赖强且常常不现实的假设。本文提出一种系统化、可扩展、可复现的方法，通过使用 LLM 来有意义地解释文本（而非仅作为数据），扩展现有的定性和定量方法。三种 LLM 生成的政党在六个关键议题维度上立场的集成均值与国别专家的等价均值评级高度相关。在应用于联盟协议（coalition agreement）时，LLM 估计与政府形成的标准模型比对齐更紧密。

**关键词**：大语言模型（large language models）、自然语言理解（natural language understanding）、政治文本分析（political text analysis）、政党立场（party positions）、集成方法（ensemble methods）

## 所属研究领域

政治学方法论中基于 LLM 的文本分析新工作流，属于文本即数据（text-as-data，TaDa）与自然语言理解的交叉领域。

## 研究动机与研究问题

政治文本分析长期面临定性与定量两端的根本权衡。定性 NLU 方法依赖人工专家（国别专家，country specialists）阅读文本、提取立场，产出高质量但成本高、规模小、难以复现——Manifesto Project（MP）和 Comparative Policy Agendas Project（CAP）花数十年、数百万美元标注了 5000 份政党宣言、300 万个句子，但**没有可复现性**——数据集太贵、太不可复制。统计文本即数据方法虽然可扩展到大规模语料，但依赖强假设（如词袋模型忽略语言学意义），对文本中的细微差异（如"trenchant far-left position"和"modest left-wing position"的区分）把握不准。

LLM 的出现为打破这一权衡提供了机会。LLM 通过大规模预训练（千亿级参数 + 几乎整个互联网的语料），获得了近似人类专家的语言理解能力——但又能在秒级处理一份新文本。本文的核心动机是**为政治学提供一个基于 LLM 的文本分析工作流**，既保留 NLU 方法的"理解深度"，又获得文本即数据方法的"可扩展性 + 可复现性"。

如何用大语言模型为政治文本分析提供一种可扩展、可复现、且结果与人工专家评级高度一致的方法？具体而言：（1）LLM 的集成是否能产生与专家调查（expert survey）高度相关的政党立场估计？（2）LLM 估计能否用于联盟政策分析，比人工编码（hand-coded）估计更准确地预测政府形成？

## 文献综述与研究缺口

政治文本分析方法沿三条脉络展开。

第一条是**定性自然语言理解**（Manifesto Project；CAP；国别专家），长期主导，产出 Manifesto Data、CAP Data 等广泛使用的资源。问题：成本极高（数百万美元 + 数十年人力）；可扩展性差；可复现性近乎零（专家评级无法重建）。

第二条是**统计文本即数据**（Benoit 2020；Gentzkow et al. 2019；Grimmer, Stewart 2013），包括 wordfish、wordscores、结构化主题模型（structural topic model）、词向量（word embeddings）。优点：可扩展、自动化。问题：依赖强假设（词袋、独立性等）；对语言学意义不敏感——把"trenchant far-left"和"modest left-wing"视作类似文本。

第三条是**众包标注**（Benoit et al. 2016；Snow et al. 2008），用 Amazon Mechanical Turk（MTurk）等平台让非专家标注。规模中等、质量中等——但仍然需要数十人标注一份文档，难以扩展到 10000 份以上文档。

LLM 的相关近期工作（Le Mens, Gallego 2025；Ornstein et al. 2025；Bol, Bono 2025）已经在尝试 LLM 标注，但**只做句子级 + 聚合到指数**——与本文的"整体文档 + 摘要 + 评分"工作流不同。

这四条脉络的共同缺口：缺少一个**系统化、可复现、规模化、能产生与专家高度相关结果**的政治文本分析工作流。本文用 6 步工作流 + 3 个 LLM 集成 + 严格规程（protocol）填补这一缺口。

## 新方法说明

**方法名**：LLM 集成（ensemble）+ 6 步工作流（输入文本 → 摘要 → 评分 → 验证 → 复制）

本文的核心逻辑是 6 步工作流。

Step 1（输入文本 + 验证数据）：收集政党宣言（MP 子集，21 种语言 235 份）和联盟协议（23 份）。验证数据 = 6 个议题维度的专家调查（Benoit-Laver 2006 + 查佩尔希尔专家调查（Chapel Hill Expert Survey，CHES）系列）。

Step 2（LLM 授权）：建立高阶 API 访问（OpenAI GPT-4o、Anthropic Claude 3.5 Sonnet、Google Gemini 1.5 Pro）。

Step 3（摘要）：给 LLM 看原始语言（政党宣言的原始语言），让 LLM 生成 300–400 字的英文摘要，**针对每个议题维度**。这解决大海捞针（needle in the haystack）问题——长宣言（$> 150$ 页）不直接喂给评分 LLM，而是先摘要。

Step 4（评分）：在摘要基础上，用 7 点量表（7-point scale）让 LLM 给出"该文本在议题 X 上的位置"。可选零样本（zero-shot，无示例）或少样本（few-shot，提供 3 个示例摘要 + 标准答案）。

Step 5（验证）：三管齐下：
- **并发效度（concurrent validity）**：LLM 集成均值与专家调查集成均值的皮尔逊（Pearson）相关性
- **信度（reliability）**：对比 LLM-专家相关性与专家-专家相关性
- **预测效度（predictive validity）**：在联盟政策分析中，LLM 估计的预测能力对比人工编码估计的预测能力（用"联盟位置应在成员党位置范围内"作为预测标准）

Step 6（复制 + 稳健性检查）：用 3 个开放权重（open-weight）LLM（DeepSeek-V3、LLaMA-3.3-70B、Gemma-3-27B）重复 Step 2–5a，看结果是否稳定。

直觉总结：把"人工 NLU 评级"流程系统化为"LLM 集成 + 严格规程"——让一个研究者能在不依赖人工专家的情况下，重复产出与专家高度相关的政党立场估计。

```mermaid
flowchart TD
    A["长文本政治语料（政党宣言）"] --> B["先摘要：绕开大海捞针问题"]
    B --> C["再评分：7 点量表 + 零样本/少样本"]
    C --> D["多家 LLM 集成求均值降偏误"]
    D --> E["并发效度/信度/预测效度三重验证"]
    E --> F["开放权重 LLM 复核协议稳健性"]
```

### 关键创新点

本文相对既有方法的四个关键差异点。

第一，**"整体文档 + 摘要"工作流**——不是句子级聚合，而是把整篇政党宣言视为连贯整体，让 LLM 读完后生成摘要再评分。这一选择与 Le Mens, Gallego (2025) 和 Ornstein et al. (2025) 的"句子级"工作形成鲜明对比。

第二，**三种 LLM 集成 + 严格规程**——不是单 LLM 评估，而是 GPT-4o + Claude 3.5 + Gemini 1.5 的集成求均值。集成显著降低单 LLM 的偏误（与统计学习中的集成思想一致）。

第三，**temperature=0 + 严格复制规程**——temperature 设 0、top-p 设 1、固定随机种子（random seed，可设的地方）、记录议题编号。每个 LLM 调用都记录完整元数据（metadata）——这是复制纪律（replication discipline）的关键。

第四，**预测效度标准**——在联盟政策分析中，LLM 估计与人工编码估计谁更符合"联盟位置应在成员党范围内"的预测？作者用此标准作为"哪个估计更优"的客观判据。

### 核心假设

1. **LLM 输出有意义的语义分析**——LLM 的"理解"虽然不是人类认知，但能在 NLU 任务上复现人类解读的输出（Samant et al. 2022）。
2. **原始语言文本能进入 LLM 上下文**——多数政党宣言是 PDF；作者用 PDF → 纯文本转换。LLM 多模态能力在 2025–2026 已能直接读 PDF。
3. **temperature=0 + 固定随机种子让 LLM 输出近可复现**——作者实测发现仍有"小残差"（residual variation），可能源于 LLM 内部随机（stochastic）过程或未公开的推理架构。
4. **专家调查是地面真值（ground truth）**——CHES、Benoit-Laver 等专家调查是政治学领域被广泛接受的"可靠"地面真值（CHES 有 1328 次以上 Google Scholar 引用）。
5. **零样本 / 少样本的提示词（prompt）设计不会引入显著偏倚**——作者通过规程的标准化（temperature=0、相同提示词模板、记录全部元数据）减少偏倚。

### 走一遍：例子 / 证明草图

作者用 235 份政党宣言 + 23 份联盟协议走一遍 6 步工作流。

Step 1：Manifesto Project 数据集，235 份覆盖 21 种语言，与 CHES / Benoit-Laver 调查同年份匹配。

Step 2：购买 OpenAI / Anthropic / Google 的高级 API 访问权限（每家约 200 美元/月，用于分析 235 份政党宣言 + 23 份联盟协议）。

Step 3：让三个 LLM 分别读宣言原文（PDF → 文本），输出 300–400 字英文摘要，针对 6 个议题维度（经济、社会、移民、欧盟、环境、去中心化）。每个 LLM 调用 6 次（6 个议题）——共 $235 \times 6 = 1410$ 次摘要调用每家 LLM。

Step 4：让三个 LLM 各自读摘要 + 量表锚点（scale anchor，7 点量表），给出位置评分。零样本与少样本（3 示例）对比。

Step 5a（并发效度）：集成均值与专家调查集成均值的皮尔逊相关性。结果：6 个议题的 $r$ 均 $> 0.85$（接近或超过专家-专家相关性 $r \approx 0.90$）。

Step 5b（信度）：LLM-专家相关性（$r \approx 0.88$）与专家-专家相关性（$r \approx 0.90$）接近——LLM 集成几乎达到专家间一致性的水平。

Step 5c（预测效度）：在 23 份联盟协议中，LLM 估计的"联盟位置"比人工编码（MP 数据）更符合"应在成员党范围内"的预测——LLM 估计在外推时更稳定。

Step 6：3 个开放权重 LLM（DeepSeek-V3、LLaMA-3.3-70B、Gemma-3-27B）重复 Step 2–5a。结果一致——集成在专有（proprietary）+ 开放权重 LLM 间都稳定。

走完一遍后，读者应能理解：这个 6 步工作流是**可复现**的——任何研究者只要按规程跑一次，都能产出与专家调查高度相关的政党立场估计。

> [!tip] 实际运用指南要点
> 实际运用 LLM 文本分析工作流时，研究者应当遵循以下 7 条操作指南。
> 
> 1. **使用集成（$\geq 3$ 个不同 LLM）**——单 LLM 输出有偏误，集成求均值能显著降低。不同 LLM 来自不同公司更佳（GPT + Claude + Gemini）。
> 
> 2. **temperature=0 + 固定随机种子**——为最大化可复现性。仍可能有残差变异，要意识到。
> 
> 3. **先做摘要再评分**——不要把 150 页宣言直接喂给评分 LLM。大海捞针问题会让评分失效。
> 
> 4. **记录完整元数据**——每个 LLM 调用的提示词、响应、议题编号、API 调用 ID。Langchain 等工具能自动记录。
> 
> 5. **同时报告零样本 + 少样本结果**——少样本通常更准确，但零样本验证"LLM 的隐含知识"是否足够。两者一致性是稳健性指标。
> 
> 6. **验证三管齐下**：并发效度（对比专家调查）、信度（对比专家-专家）、预测效度（对比客观预测标准）。不要只看一个。
> 
> 7. **用 Langchain 等框架**——管理多 LLM、多提示词、元数据记录比手写 Python 更可靠。

![[Attachments/benoit2025/table3.png]]

*Table 3。AI 驱动文本分析的 6 步工作流*

## 研究设计

### 输入 / 输出 / 适用边界

**输入**：
- 文本语料（政党宣言、联盟协议、立法演讲、社交媒体等）
- 验证数据（专家调查评级）
- 议题维度定义（量表锚点）
- LLM API 访问（OpenAI / Anthropic / Google 等）

**输出**：
- LLM 集成在每个（文本，议题）上的位置评分
- 三个效度测量：并发效度、信度、预测效度
- 完整元数据记录（用于复制）
- R/Python 代码可让其他研究者复现

**适用边界**：
- 适用：政治文本（宣言、协议、立法演讲、新闻等）；研究者想用 NLU 替代专家评级；想用 NLU 补充 MP / CAP 等已有数据集
- 不适用：纯数值/结构化数据；极短文本（推文少于 100 字符）；需要因果推断的文本分析（应改用中介分析 / 机制分析）
- 警示适用：跨语言宣言应保持原始语言（不要先翻译再喂 LLM）

### 实施流程 / 步骤分解

实施 LLM 文本分析的 6 步流程：

Step 1（输入 + 验证）：收集文本语料（与专家调查同年匹配）；准备验证数据（CHES、Benoit-Laver 等）。

Step 2（LLM 授权）：建立高级 API 访问权限（建议至少 GPT-4o + Claude 3.5 Sonnet + Gemini 1.5 Pro）。记录账号、议题编号、付款方式。

Step 3（摘要）：每个 LLM 调用 6 次（6 个议题），输出 300–400 字英文摘要。temperature=0、top-p=1.0、固定随机种子。记录所有元数据。

Step 4（评分）：在摘要基础上 + 量表锚点（每个议题 7 点量表），让 LLM 给出位置。零样本与少样本各做一次。

Step 5a（并发效度）：集成均值（3 个 LLM 取均）与专家调查集成均值对比——皮尔逊相关系数 $r$。

Step 5b（信度）：对比 LLM-专家 $r$ 与专家-专家 $r$（CHES 等已发表的相关性）。

Step 5c（预测效度）：在联盟 / 预测任务中，对比 LLM 估计与人工编码估计的预测准确性。

Step 6（复制 + 稳健性）：用 3 个开放权重 LLM 重复 Step 2–5a。结果一致性是稳健性指标。

**关键调优参数**：LLM 选择（建议 $\geq 3$ 个集成）；temperature（0）；提示词模板（标准化）；零样本与少样本（推荐两者都做）；元数据记录（Langchain 等）。

**收敛性 / 计算成本**：约 200 美元/月每家 LLM 供应商；总分析时间 $= N_{\text{texts}} \times 6 \times 3 \times$（摘要 $+$ 评分）$\approx N_{\text{texts}} \times 36$ 次 API 调用。一次完整分析约 10000 次 API 调用。

```mermaid
flowchart TD
    S1["Step 1 输入文本 + 验证数据"]
    S2["Step 2 LLM 授权（至少 3 家 API）"]
    S3["Step 3 逐议题摘要（300–400 字）"]
    S4["Step 4 摘要基础上评分（7 点量表）"]
    S5a["Step 5a 并发效度"]
    S5b["Step 5b 信度"]
    S5c["Step 5c 预测效度"]
    S6["Step 6 开放权重 LLM 复核"]
    S1 --> S2 --> S3 --> S4
    S4 --> S5a
    S4 --> S5b
    S4 --> S5c
    S5a --> S6
    S5b --> S6
    S5c --> S6
    S6 -.->|重跑 Step 2–5a 检验稳健性| S2
```

### 设计意图与 trade-off

**为什么用集成（$\geq 3$ 个 LLM）？**

不同 LLM 有不同训练数据、不同架构、不同偏误。集成求均值是经典的偏误降低策略（统计学习中的 bagging、boosting 类似）。本文验证集成后 $r$ 从单 LLM 的约 0.75 提升到约 0.88——提升显著。

**为什么先做摘要再评分？**

LLM 在"长上下文 + 提取关键信息 + 评分"上的表现，不如"长上下文 + 提取关键信息（摘要）+ 短上下文评分"。模块化让 LLM 在它擅长的子任务上表现。摘要步骤还增加了可解释性——研究者可以读到 LLM 是如何理解文本的。

**为什么 temperature=0？**

最大化可复现性。但作者发现仍有残差变异——可能源于 LLM 内部未公开的随机过程。研究者应意识到"完全可复现"在商用 LLM 上是不可能的。

**为什么同时用专有 + 开放权重 LLM？**

- 专有模型（GPT-4o、Claude、Gemini）：性能最强，但商业许可 + 不可访问权重
- 开放权重模型（DeepSeek、LLaMA、Gemma）：权重公开，可下载本地运行，性能略低但快速追上

两者的对比验证"协议在不同 LLM 上是否稳定"——规程本身的稳健性对比 LLM 特定的偏误。

**与 Le Mens, Gallego (2025) 和 Ornstein et al. (2025) 的关系**：他们都做了 LLM 标注，但句子级 + 聚合到指数——丢失了"整体文档"的语义信息。本文坚持"整体 + 摘要 + 评分"，保留了"为意义而读（reading for meaning）"的核心 NLU 哲学。

**理论与实践的差距**：商用 LLM 持续演化，2025 年的 GPT-4o 与 2026 年的 GPT-5 可能行为不同。研究者引用本文结论时应意识到"LLM 行为的时间依赖性"。

## 结果

**Table 3-7**。3 个 LLM（GPT-4o、Claude 3.5、Gemini 1.5）的集成均值在 6 个议题维度上与专家调查均值的皮尔逊相关系数 $r$ 均 $> 0.85$，与 CHES 等已发表的专家-专家相关性（$r \approx 0.90$）接近。零样本与少样本结果一致。

> 解读：LLM 集成几乎达到专家间一致性的水平——支持 LLM 作为政治文本 NLU 工具的合法性。


## 结论与启示

本文在政治学方法论研究中做出了三重贡献。第一，**工作流贡献**：提出 6 步 LLM 文本分析工作流（输入 → 摘要 → 评分 → 验证 → 复制），让任何研究者能在不依赖人工专家的情况下，产出与专家调查高度相关的政党立场估计。

第二，**实证贡献**：用 235 份政党宣言 + 23 份联盟协议验证了工作流的可行性——3 个 LLM 集成的 $r > 0.85$，与专家间一致性（$r \approx 0.90$）接近。

第三，**理论贡献**：展示了 LLM 在政治学 NLU 任务上的"功能性等价"（functional equivalence）——LLM 不是"理解"而是"复现人类理解的输出"，但这种复现对政治学应用已足够。

对后续研究的启示：（1）任何依赖人工专家评级的政治学研究都可以考虑用 LLM 替代——成本可降低 90% 以上；（2）复制纪律（temperature=0、随机种子固定、元数据记录）是 LLM 研究的最低标准；（3）集成 + 开放权重验证是 LLM 协议稳健性的关键。

## 文献网络

- [[benoit2020]] — 本文引用：Benoit (2020) — 政治学文本即数据方法综述
- [[grimmer2013]] — 本文引用：Grimmer, Stewart (2013) — 文本作为数据的方法论基础
- [[manifesto2017]] — 本文引用：Manifesto Project — 长期人工专家标注的标杆数据集
- [[lemes2025]] — 同议题：Le Mens & Gallego (2025) — 早期 LLM 标注研究（句子级 + 聚合）

## 证明附录

> [!warning] 讲解由 LLM 生成，请回到原文核对
> 本附录按作者原文中 Theorem / Proposition / Lemma / Remark 等结果的顺序展开；若原文未使用编号标签，则按内容给出描述性标题。每条讲解 ≤ 2000 字，附录顶部含 TOC 索引便于跳读。

### 目录

- [Remark 1（Remark，p. 5）](#remark1)

### Remark 1（Remark，p. 5） {#remark1}

> **作者原文陈述**：Despite setting temperature to 0 and fixing random seed where available, we observed small residual variation in some models' outputs across runs—likely due to stochastic processes within their generation pipelines or undocumented aspects of inference architecture.

> **原文 LaTeX**：
>
> $$
> \text{Var}(\text{LLM output} | T=0, \text{seed}=\text{fixed}) > 0
> $$

**讲解**（internal，置信度 0.85）：

本 Remark 揭示商用 LLM 的一个重要事实：**即使设 temperature=0 + 固定随机种子，输出仍有非零方差**。

**核心论断**：商用 LLM（GPT-4o、Claude 3.5、Gemini 1.5）即便在确定性配置下，重复跑同一提示词仍可能产生不同输出——方差虽然小，但非零。

**可能原因**：
- LLM 内部有未公开的随机过程（如推测解码（speculative decoding）中的随机打破平局）
- 推理架构在版本更新时变化（如 OpenAI 的 A/B 测试不同推理路径）
- 多机推理的并行聚合引入非确定性
- API 后端的模型版本自动更新（用户调用时实际是哪个模型版本可能漂移）

**对可复现性的影响**：
- 即便完整记录提示词 + 配置，复制实验仍可能有"小残差"
- 任何用商用 LLM 的研究都应意识到"完全可复现"在商用 LLM 上是不可能的
- 缓解策略：用开放权重 LLM（自己控制推理路径）、集成（降低单 LLM 偏误）、记录完整元数据

**作者的实际做法**：
- 主要分析用集成求均值（降低单次残差影响）
- 6 个议题 × 3 个 LLM 的集成让残差被平均
- 复制时用 3 个开放权重 LLM 验证协议稳健性（这些 LLM 在自己硬件上运行，无外部随机性）

**直觉总结**：商用 LLM 仍有"暗随机性（stochasticity）"——研究者应意识到"完全可复现"在商用 LLM 上是不可能的，转而追求"协议稳健性"（不同 LLM + 不同时间 + 不同种子都给出近似结论）。

**关键步骤**：

- 设 temperature=0、top-p=1.0、固定随机种子
- 对同一提示词重复调用同一 LLM $N$ 次
- 观察输出方差（虽然小但非零）
- 推断可能原因：内部未公开的随机过程、模型版本漂移等
- 应对策略：集成、开放权重 LLM、记录元数据

> 💡 **直觉**：商用 LLM 仍有暗随机性——'完全可复现'在商用 LLM 上不可能；研究者应追求协议稳健性而非逐次可复现。

## 方法复现报告

→ [[Benoit_2025_LLM_方法复现报告]]
