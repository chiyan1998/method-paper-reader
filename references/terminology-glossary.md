# 术语对照表(方法论论文中文译名规范)

> 用途:method-paper-reader 写中文笔记时的术语规范。术语在笔记中**首次出现**用"中文译名（英文原文）"(全角括号),之后用中文译名或已引入的通行缩写(如 HTE、CATE、TRACE)。代码/包/产品名(pwtest、GPT-4o、Langchain、R、Stata、CHES 等)与作者自创估计量名(TRACE 等)保留原文不译。
> 表内"缩写"列给出允许在后文单独使用的缩写;为空则后文必须用中文译名。

## 因果推断与处理效应

| 英文 | 中文译名 | 缩写 | 备注 |
|---|---|---|---|
| heterogeneous treatment effects | 异质处理效应 | HTE | |
| average treatment effect | 平均处理效应 | ATE | |
| conditional average treatment effect | 条件平均处理效应 | CATE | |
| causal mechanism | 因果机制 | | |
| mechanism activation | 机制激活 | | |
| HTE-as-mechanism-test | HTE 机制检验 | | fu2026 所指"以 HTE 作为机制证据"的做法,亦可原文照写 |
| mechanism detector variable | 机制检测变量 | MDV | 作者自创概念（Fu & Slough 2026）,后文用 MDV |
| treatment reactive average causal effect | 处理响应平均因果效应 | TRACE | 作者自创估计量（Hazlett et al. 2026）,后文一律用 TRACE;TRACE(0) 指非响应组上的效应 |
| trimming bounds | 修剪界 | | 部分识别文献常用术语（源于 Lee 2009）,不得混用英文"trimming bounds" |
| sharp | 尖锐的 | | 修饰"界":"尖锐界"指无额外假设时不可再收紧的界 |
| estimand | 估计目标 | | 亦译"目标参数""待估量",本表用"估计目标" |
| post-treatment variable | 后处理变量 | | |
| pretreatment covariates | 预处理协变量 | | |
| placebo outcomes | 安慰剂结果 | | |
| mediation analysis | 中介分析 | | 亦称"因果中介分析",本表用"中介分析" |
| mediator | 中介变量 | | 亦译"中介物",本表用"中介变量" |
| total effect | 总效应 | | |
| direct effect | 直接效应 | | |
| indirect effect | 间接效应 | | |
| average direct effect | 平均直接效应 | ADE | |
| average indirect effect | 平均间接效应 | AIE | |
| controlled direct effect | 受控直接效应 | CDE | |
| sequential ignorability | 序贯可忽略性 | | 亦译"序贯无混杂性",本表用"序贯可忽略性" |
| exclusion restriction | 排他性假设 | | 亦译"排他性条件""排除性限制",本表用"排他性假设" |
| monotonicity | 单调性 | | |
| principal stratification | 主分层 | | 亦译"主层分析""主层",本表用"主分层" |
| complier | 依从者 | | 四类主分层之一;亦译"遵从者",本表用"依从者" |
| defier | 逆反者 | | 四类主分层之一;亦译"违抗者" |
| always-taker | 恒取者 | | 四类主分层之一;亦译"总是接受者" |
| never-taker | 恒不取者 | | 四类主分层之一;亦译"从不接受者" |
| local average treatment effect | 局部平均处理效应 | LATE | |
| survivor average causal effect | 幸存者平均因果效应 | SACE | |
| collider | 对撞变量 | | 因果图（DAG）术语,亦译"碰撞节点",本表用"对撞变量" |
| potential outcome | 潜在结果 | | Neyman–Rubin 框架核心概念 |
| potential outcomes framework | 潜在结果框架 | | 亦译"潜在结果进路",本表用"潜在结果框架" |
| additive separability | 可加可分性 | | |
| measurement artifact | 测量伪影 | | 亦译"测量假象",本表用"测量伪影" |
| unobserved confounders | 未观测混杂因素 | | confounder 一律译"混杂因素" |

## 研究设计与识别

| 英文 | 中文译名 | 缩写 | 备注 |
|---|---|---|---|
| research design | 研究设计 | | |
| randomized experiment | 随机实验 | | |
| natural experiment | 自然实验 | | |
| instrumental variable | 工具变量 | IV | |
| regression discontinuity design | 回归不连续设计 | RD | 亦译"断点回归",本表用"回归不连续" |
| cutoff | 断点 | | RD 设计中的阈值;亦译"截断点""阈值",本表用"断点" |
| continuity test | 连续性检验 | | RD 设计中检验协变量在断点两侧是否连续 |
| as-if random | 如同随机 | | 亦译"仿佛随机""准随机",本表用"如同随机";自然实验文献常用语（Dunning 2012） |
| covariate balance test | 协变量平衡检验 | | |
| omnibus balance test | 综合平衡检验 | | 亦译"总体检验",本表用"综合平衡检验" |
| prognosis | 预后能力 | | 协变量对潜在结果的预测能力（Bicalho et al. 2026）;后文不得裸用"prognosis" |
| prognostic score | 预后分数 | | 提出于 Hansen (2008);亦译"预测分数",本表用"预后分数" |
| attention check | 注意力检查 | | |
| sensitivity analysis | 敏感性分析 | | |
| power analysis | 功效分析 | | 亦译"检验力分析",本表用"功效分析" |
| credibility revolution | 信度革命 | | 计量经济学常用语（Angrist 等）;亦译"可信性革命",本表用"信度革命" |
| theoretical implications of empirical models | 经验模型的理论含义 | TIEM | 文献标签（Abramson et al. 2022; Slough 2023）,后文用 TIEM |

## 统计与机器学习

| 英文 | 中文译名 | 缩写 | 备注 |
|---|---|---|---|
| statistical power | 统计功效 | | 亦译"检验力",本表用"统计功效" |
| p-value | p 值 | | |
| significance level | 显著性水平 | | |
| Type I error | 第一类错误 | | |
| false positive | 假阳性 | | |
| false negative | 假阴性 | | |
| test statistic | 检验统计量 | | |
| quantile | 分位数 | | |
| coefficient of determination | 决定系数 | R² | 通常直接写作符号 R²,后文可单独使用 R² |
| multiple comparisons correction | 多重比较校正 | | |
| false discovery rate | 错误发现率 | FDR | |
| bootstrap | 自助法 | | 亦译"自举法",本表用"自助法" |
| heteroscedasticity | 异方差 | | |
| machine learning | 机器学习 | ML | |
| random forest | 随机森林 | | |
| gradient boosting | 梯度提升 | | |
| causal forest | 因果森林 | | CATE/HTE 估计器,实现为 grf 包 |
| double machine learning | 双重机器学习 | DML | |
| data generating process | 数据生成过程 | DGP | |
| winsorize | 缩尾 | | 亦译"缩尾处理""温莎化",本表用"缩尾" |

## LLM 文本分析

| 英文 | 中文译名 | 缩写 | 备注 |
|---|---|---|---|
| large language model | 大语言模型 | LLM | |
| natural language understanding | 自然语言理解 | NLU | |
| text-as-data | 文本即数据 | TaDa | 亦直接英文照写;本表用"文本即数据" |
| wordfish | wordfish | | 保留原文(量表方法名) |
| wordscores | wordscores | | 保留原文(量表方法名) |
| structural topic model | 结构化主题模型 | STM | |
| bag-of-words model | 词袋模型 | | |
| ensemble methods | 集成方法 | | 亦译"集成学习";benoit2025 中指多个 LLM 输出取均值 |
| prompt | 提示词 | | 亦译"提示语",本表用"提示词" |
| zero-shot | 零样本 | | |
| few-shot | 少样本 | | |
| temperature | 温度 | | LLM 采样温度参数;参数设置语境保留"temperature=0"写法 |
| random seed | 随机种子 | | |
| metadata | 元数据 | | 亦译"元信息",本表用"元数据" |
| expert survey | 专家调查 | | |
| open-weight model | 开放权重模型 | | 与"开源"（open source）有别,本表用"开放权重" |
| proprietary model | 专有模型 | | 亦译"闭源模型",本表用"专有模型" |
| party position | 政党立场 | | |
| issue dimension | 议题维度 | | issue 一律译"议题" |
| manifesto | 政党宣言 | | 本语料指政党竞选宣言 |
| coalition agreement | 联盟协议 | | |

## 效度、信度与验证

| 英文 | 中文译名 | 缩写 | 备注 |
|---|---|---|---|
| validity | 效度 | | |
| reliability | 信度 | | |
| concurrent validity | 并发效度 | | 亦译"同时效度",本表用"并发效度" |
| predictive validity | 预测效度 | | |
| ground truth | 地面真值 | | 亦直接英文照写或译"金标准",本表用"地面真值" |
| Pearson correlation coefficient | 皮尔逊相关系数 | | 人名部分保留原文音译 |
| replication | 复制研究 | | 亦译"再生产研究";与 reproducibility（可复现性）区分 |
| reproducibility | 可复现性 | | 与 replication（复制研究）区分 |

## 其他(软件/数据/期刊相关)

| 英文 | 中文译名 | 缩写 | 备注 |
|---|---|---|---|
| pwtest | pwtest | | 保留原文(R 包名,Bicalho et al. 2026) |
| R | R | | 保留原文(编程语言名) |
| Langchain | Langchain | | 保留原文(LLM 应用框架名) |
| GPT-4o | GPT-4o | | 保留原文(模型名) |
| Claude 3.5 Sonnet | Claude 3.5 Sonnet | | 保留原文(模型名) |
| Gemini 1.5 Pro | Gemini 1.5 Pro | | 保留原文(模型名) |
| DeepSeek-V3 | DeepSeek-V3 | | 保留原文(模型名) |
| LLaMA-3.3-70B | LLaMA-3.3-70B | | 保留原文(模型名) |
| Gemma-3-27B | Gemma-3-27B | | 保留原文(模型名) |
| Amazon Mechanical Turk | Amazon Mechanical Turk | MTurk | 保留原文(众包平台名),后文可用 MTurk |
| Manifesto Project | Manifesto Project | MP | 保留原文(数据集名),后文可用 MP |
| Chapel Hill Expert Survey | 查佩尔希尔专家调查 | CHES | 数据集名,后文用 CHES |
| American Journal of Political Science | American Journal of Political Science | AJPS | 期刊名,用缩写 |
| American Political Science Review | American Political Science Review | APSR | 期刊名,用缩写 |
| Journal of Politics | Journal of Politics | JoP | 期刊名,用缩写 |
| Political Analysis | Political Analysis | | 期刊名,保留原文 |
