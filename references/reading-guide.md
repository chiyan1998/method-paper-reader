# 方法论论文精读方法论（method-paper-reader）

> 何时加载本文件：执行工作流 A（文献精读笔记）、进入"结构化精读"环节之前。
> 本文件回答两个问题：如何把一篇方法论论文读透，以及如何把读到的东西填进
> `schemas/reading-note.schema.json` 的每个字段。字段与章节的对应关系以
> `assets/templates/reading-note.md`（渲染契约）为准，本文件不重复模板语法。

## 0. 风格规则（最高优先级，违反任何一条都必须返工）

1. **连续段落优先，自然段分层**。叙述性字段一律写成有逻辑承接的完整段落，句子之间用
   "因为""因此""然而""进而""具体而言"等承接，让读者能顺读到底；内容较长的字段
   （动机、文献综述、新方法说明、证明附录讲解）必须按意思分成 2–4 个自然段
   （JSON 中用 `\n\n` 分隔），不允许一段到底的臃肿长段。只有两种情形
   允许用列表：确属陈列（关键步骤、范围条件、竞争解释），或表格更直观（图表对照表）。
   段落内部绝不使用"小标题：内容"的写法。
2. **适度强调**。关键概念首次出现、核心论断、结论性判断用 **加粗**；英文术语与
   专有名词**确无通行中文译名、必须裸用原文时**才用 *斜体*（有中文译名的术语按规则 8
   写"中文（英文）"，不加斜体）；大节之间或语意明显转折处可用分隔线（`---`）做视觉分割。
   强调手段要灵活组合以提高可读性，但每段至多一两处，目的是聚焦，滥用等于没有强调。
3. **全角标点**。中文行文只用全角标点（，。；：、""()——?!）。半角标点只允许
   出现在英文原文引用、页码标注（如 p. 187）与文件路径内。括号一律用全角（）。
4. **不加括号引用**。正文不出现"（作者 年份）"式引用。值得建档的文献填入
   `related_works` 建 wikilink。
5. **不写元评论**。正文不出现"本节为核心""值得注意的是""综上"式的自我指涉，
   不使用任何提示性 Callout；摘要只保留中文版（英文摘要仅存 JSON 存档，不渲染）；
   例外仅三处，均由模板自动渲染：**证明附录头部的 LLM 警告**（> [!warning]）、
   标题下方的「我的阅读感受」占位区（> [!note]）、实际运用指南要点提示框（> [!tip]）。
6. **不暴露推断过程**。直接写结论，不写"从摘要看""综合来看"这类展示思考过程的表述。
7. **不为篇幅牺牲语义完整**。压缩篇幅时删整句、并整段，不把句子砍成残句；
   每个字段都必须语义自足，删掉任何一句都应当读起来仍然通顺。每个句子都必须是
   严谨的学术完整句——条件、原因、结论讲全，禁止"用 HTE 但不知道机制"这类省略
   前提与机制的电报式缩写；列表条目同样遵守。
8. **术语格式统一**。专业术语首现一律"中文译名（英文原文）"（全角括号），如
   "条件平均处理效应（conditional average treatment effect, CATE）"；后文用中文译名
   或已引入的通行缩写（HTE、CATE、TRACE 等）。**译名以 `references/terminology-glossary.md`
   为准**；禁止裸英文充当句子成分。代码/包/产品名（pwtest、GPT-4o、Langchain、R、CHES 等）
   与作者自创估计量专名保留原文不译。
9. **证据落到具体定理/图表**。阅读笔记的"结果"部分禁止"作者发现 HTE 存在"这类空泛
   转述，必须落到具体 Theorem / Proposition / Figure / Table 编号，并标注原文页码。
10. **公式 LaTeX 化**。正文中的公式、变量、带下标符号一律写进数学模式：行内变量与短式
    用 `$…$`（如 `$X_k$`、`$R^2$`、`$M_{11}$`、`$p$` 值），独立长公式用 `$$…$$` 成块；
    估计量的带参形式同样入数学模式（如 `$\mathrm{TRACE}(0)$`、`$\mathrm{CATE}_Y(X_k = x)$`）。
    **例外**：货币金额（如 $200/月）保持纯文本；代码、包名、函数调用用纯文本或反引号。

## 1. 三遍阅读法在方法论论文上的落地

方法论文与定性 / 定量论文的阅读方式有显著区别：**核心是"先找到方法、再说机制、最后看例子"**。

### 第一遍：速读（10–15 分钟）

- 只看：标题、摘要、引言首末段、结论、各节小标题；
- 产出（填入 JSON）：`motivation`、`research_question`、`contribution_focus` 标签的初稿，
  以及 Theorem / Proposition / Lemma / Remark 的清单（标号 + 页码）；
- 判断题：这篇论文用一句话回答"作者发现了既有方法在政治学实践中的什么**具体弊端/不足/疑问/现象**，
  提出了什么**新方法/新评估/新流程/新估计**，用 N 个例子说服我"。答不出来就先重读引言，不要硬进第二遍；
- 速读阶段不记正文，只记"去哪找"：新方法定义在哪节、Theorem 在哪几节、illustration 在哪几节、
  证明附录在哪（通常 A/B/C/D）。

### 第二遍：精读（主体耗时，约 60% 时间）

- 按"**作者的方法论问题 → 既有文献的不足 → 新方法的定义 → 核心假设 → 实施流程 → 例子 → 结论**"顺序细读；
- 方法论文的论证重心在新方法说明 + 设计 + 例子三节，**必须逐段读**，不能像跳过稳健性检验那样跳过；
- 产出：`literature_review`、`method_explanation`（按决策 5 五字段或三字段 + practical_guidelines）、
  `research_design`（按决策 3 长篇 a+b+c 或短篇 a+b）、`results`、`conclusion`；
- 关键动作：把每个 Theorem/Proposition 的标号和原页码记下来——证明附录要按作者顺序逐条讲解；
  找出作者给出过哪些 empirical illustration；记录作者给出的"实际运用指南"——这些会变成
  `practical_guidelines`（3–8 条、总 300–900 字）的素材。

### 第三遍：核对与补漏（15–30 分钟）

- 重读三处：新方法说明的关键步骤、证明附录的 Theorem 清单、illustration 的结果对照；
- 核对：笔记中每条定理 / 图表都标注原文页码；`contribution_focus` 是否准确反映论文的贡献；
- 产出：`conclusion`、`related_works`、`rating`；
- 本遍不写评价性内容——精读笔记不收录批判性评估，批判性评估属于工作流 B
  （如果后续要做 argument_evaluation，参照 qual-paper-reader；本 skill **默认不做论证评估**，决策 U9）；
  审稿人式的追问只用于你自己确认"读懂了没有"。

## 2. 逐字段填写指引

### abstract / keywords / field

- `abstract.zh` 是忠实翻译稿，保留原文的方法论贡献措辞（"we propose"、"we develop"）；
- `field` 只写定位结论，一两句，如"政治学方法论研究中处理效应异质性 + 因果机制评估的传统"。

### motivation / research_question（**决策 7 篇幅 25%，与文献综述合计**）

- `motivation` 写成引言的浓缩叙述：**重点说明作者为什么要讨论这个方法的问题**（决策 1+7）。
  既有共识是什么、出现了什么与之矛盾的经验现象、为什么既有方法解释不了——一段读完能明白
  "这研究为什么值得做"。**禁止写"作者提出新方法所以值得做"这种循环论证**。
- `research_question` 用自然的疑问句表述，把行为主体、情境条件、待解释行为化在
  句子里，禁止"主体：X；行为：Y"的括号提纲式写法。

### literature_review（**决策 7 篇幅 25%，与 motivation 合计**）

写成"综述—缺口—填补"的连续叙述，三段逻辑：

1. **综述**：按内容概括各条文献脉络研究了什么、形成了什么认识。重点说明
   既有方法在政治学实践中的**具体弊端/不足/疑问/现象**（如 Fu 2026 指出"用 HTE 检测机制存在
   misinterpretation"、Hazlett 2026 指出"按 post-treatment 变量分组会引入 collider bias"）。
2. **缺口**：这些文献没有回答什么——是预期与经验矛盾未被解释、机制未被打开、
   还是结论所依赖的条件未被界定；
3. **填补**：本文用什么新方法/新评估/新流程/新估计补上这个缺口，贡献因此落在哪一类
   （新 estimator、新 test、新 bounds、新 workflow）。

### method_explanation（**决策 5 + 7 篇幅 32%，最重**）

**替代 quant 的 `theory_framework` + `hypotheses` 两节**。

按决策 5，长篇（> 3000 字）填 5+1 字段，短篇（≤ 3000 字）填 3+1 字段：

| 字段 | 长篇 | 短篇 | 写什么 |
|---|---|---|---|
| `method_name` | ✓ | ✓ | 作者给方法取的名字 + 形式化定义 / 数学表达（必填） |
| `mechanism_logical` | ✓ | ✓ | 方法的核心逻辑：一句话说清"为什么这样设计能解决问题"（必填） |
| `key_innovation` | ✓ | ✓ | 相对既有方法的 1–2 个关键差异点（必填） |
| `core_assumptions` | ✓ | ✗ | 方法依赖的关键假设清单（每条完整句子 + 数学表达） |
| `worked_example_or_proof_sketch` | ✓ | ✗ | 作者给的例子或证明草图，把方法走一遍 |
| `pipeline_steps` | conditional | conditional | 决策 8：`new_process` 专属，追加端到端步骤分解 |
| `benchmark_protocol` | conditional | conditional | 决策 8：`new_evaluation` 专属，追加评估协议 + 性能指标 |
| `practical_guidelines` | ✓ | ✓ | **必填，`[!tip]` callout 渲染**：3–8 条、总 300–900 字（决策 U7 + 二轮） |

**`practical_guidelines` 的写法**（决策 U7 + 二轮改进）：

- 3–8 条要点，每条以 **加粗短标题** 开头接说明；总 300–900 字
- 值内用编号列表、条间换行分隔；模板把它渲染进 `> [!tip]` callout（多行值由渲染器自动补
  块引用续行前缀，不会断裂）
- 必须讲清楚三件事：
  1. **在什么场景用得上**（input 条件 / 数据要求 / 假设是否满足）
  2. **怎么用**（步骤 / 公式 / 调参）
  3. **不能用的场景**（assumption violation / 样本量限制 / 与既有方法的冲突）
- 风格：操作指南，不是论文结论复述。读者读完这一段应该能判断"我的研究该不该用这个方法"。

**`mechanism_mermaid` / `procedure_mermaid` 的写法**（可选字段，二轮改进）：

- `mechanism_logical` 含步骤、分支或递进结构 → 配 `mechanism_mermaid` 方法逻辑图；
  纯连续散文（无结构）不配；`procedure` 有 Step 分解 → 配 `procedure_mermaid` 实施流程图
- 值为 mermaid 源码，**不含 ``` 围栏**（模板外侧包围栏；值内含围栏是 lint 报错）
- 风格：`flowchart TD`；节点文字 ≤ 20 字；循环步骤用箭头画回对应节点（`S3 -->|不满足| S1`）；
  并列分支从同一节点多出箭头；节点 ID 用语义短名（S1/S2 或 estimate/combine）
- 示例（procedure_mermaid 片段）：

  ```mermaid
  flowchart TD
      S1["Step 1：估计 prognosis"] --> S2["Step 2：构造平衡统计量"]
      S2 --> S3["Step 3：bootstrap 推断"]
      S3 -->|收敛不佳| S1
  ```

### research_design（**决策 3 + 7 篇幅 20%**）

按决策 3，长篇填 3 字段（interface + procedure + design_rationale），短篇填 2 字段（interface + procedure）：

| 字段 | 长篇 | 短篇 | 写什么 |
|---|---|---|---|
| `interface` | ✓ | ✓ | a：输入/输出/适用边界——什么场景用得上、什么场景用不上、要什么输入数据、产出什么估计量 |
| `procedure` | ✓ | ✓ | b：实施流程/步骤分解——伪代码、estimate 的具体形式、关键 tuning 参数、收敛性/计算成本 |
| `design_rationale` | ✓ | ✗ | c：设计意图与 trade-off——为什么这样设计、相对既有方法的关键差异、作者做出的取舍 |

**禁止**写"如何解决假设问题"（决策 1）。这一节**不替代 quant 的 identification 章节**——quant 的
identification 关心"假设如何成立"，method 的 research_design 关心"方法怎么用、为什么这样设计"。

### results（**决策 1 + 7 篇幅 10%，最轻**）

- `results.blocks` 按原文介绍图表的顺序逐块展开，每块五要素：
  `target`（图表编号）、`finding`（核心发现，必带具体数字）、`interpretation`（作者解读）、
  `figure_file`（截取图路径）、`figure_caption`（图注）；
- **不要展开"结果意义"**——结果意义在新方法说明和结论里已经讲过；这里只记录"作者展示的"事实。
- 方法论文的 results 通常含 simulation results + empirical illustration results，**按原文出现顺序**列出。

### proof_appendix（**决策 6/12/13，独立于主报告字数**）

详见 §3「证明附录写作指南」。

### conclusion（**决策 7 篇幅 8%**）

连续段落，理论与现实层面自然衔接，不用小标题切分。

### related_works / figures

- `related_works`：搜索 vault 已有笔记后再填，只链真实存在的笔记，不虚构。
  跨 skill 文献网络（决策 U10）：如果 method 笔记引用了某篇 substantive 论文（已经在 quant/qual 笔记库里），
  同样用 citekey wikilink 互链。
- `figures`：与 figures.jsonl 一致；method-paper-reader 扩展了 `section` 取值：
  `动机 / 综述 / 新方法 / 设计 / 结果 / 结论 / 附录`。
  原方法图（如 TRACE 的图示）放"新方法"；proof 相关的图放"附录"；其他同 qual/quant 规则。

## 3. 证明附录写作指南（决策 6/12/13）

### 3.1 整体结构

```
## 证明附录
> [!warning] 讲解由 LLM 生成，请回到原文核对
### 目录
- [Theorem 1 (Theorem, p. 4)](#thm1)
- [Remark 1 (Remark, p. 5)](#remark1)
### Theorem 1 (Theorem, p. 4) {#thm1}
> **作者原文陈述**：...
> **原文 LaTeX**：
> $$X \sim N(0,1)...$$
**讲解**（internal，置信度 0.85）：
（≤ 2000 字讲解）
**关键步骤**：
- step 1
- step 2
- step 3
> 💡 **直觉**：...
### Remark 1 (Remark, p. 5) {#remark1}
...
```

### 3.2 单条 block 的字段填写（决策 13）

`proof_appendix.blocks[i]`：

```json
{
  "label": "Theorem 1",
  "type": "Theorem",                    // Theorem / Proposition / Lemma / Remark / Corollary / Definition / Example
  "anchor": "thm1",                     // MD 锚点（label 转 anchor：去掉空格、保留小写）
  "original_page": 4,
  "statement": "作者原文 Theorem 1 文字（必填）",
  "original_latex": "$$X \\sim N(0,1)...$$",  // 格式 1 时填，格式 2 时填空字符串
  "explanation": "（≤ 2000 字讲解）",
  "key_steps": ["step 1", "step 2", "step 3"],
  "intuition": "（一句话直觉）",
  "source_skill": "internal",           // 决策 4 C：internal / formula-derivation / proof-checker
  "confidence": 0.85                    // 决策 U3：LLM 自评
}
```

### 3.3 格式 1 vs 格式 2（决策 12）

- **格式 1**（长附录 / Theorem / Proposition / Lemma / Corollary）：保留原文 LaTeX + 200-600 字讲解
- **格式 2**（短附录 / Remark / Example / Definition）：不保留原文 LaTeX，80-200 字讲解 + 内联必要公式

### 3.4 篇幅控制

- 附录总长由用户指定（默认 800 字）；**不强制 1500 封顶**（决策 12 放开）；
- **单条 explanation 硬上限 2000 字**（决策 12）；超过时 render_note.py 自动截断 + 标 `[TRUNCATED]`；
- 多条证明时按作者顺序排列（决策 6 粒度 A），与原始 Theorem/Proposition/Lemma/Remark 编号一致。

## 4. 篇幅控制（决策 7 方案 C：方法-设计双峰）

正文指各节的叙述性文字（不含列表条目、图表、frontmatter、附录），以 CJK 字符数计。

**推荐篇幅**：6000 字为默认基准（用户可指定 1500–7000 字任意目标值）。

| 章节 | 占比 | 6000 字基准 | 写法要点 |
|---|---|---|---|
| 摘要 + 关键词 + 领域 + 研究问题 | 5% | 300 | 翻译稿 + 标签 |
| 研究动机 + 文献综述 | 25% | 1500 | **重点写"为什么这个方法问题"**（决策 1+7） |
| 新方法说明 | **32%** | **1920** | **最重，决策 5 五/三字段 + practical_guidelines 300–900 字（[!tip]）** |
| 研究设计 | **20%** | **1200** | **决策 3 a/b/(c) 字段** |
| 结果 | 10% | 600 | 轻，以图为主（决策 1+7） |
| 结论 | 8% | 480 | 标准 |

**篇幅关系**：**新方法说明 > 研究设计 > 动机+综述 > 结果 > 结论 > 前言**。
**禁止**把"理论框架"或"假设"独立成节（决策 1）。

**附录**（独立于正文 1500–7000 字范围）：
- 用户指定附录长度 300–1500 字（默认 800）
- 单条 explanation 硬上限 2000 字（决策 12）
- 总长可超出用户指定（按内容自适应，附录大没关系——决策 12 用户明示）

## 5. 4 种 contribution_focus 的字段侧重（决策 8）

| contribution_focus | 字段侧重 |
|---|---|
| `new_method` | `method_explanation` 五字段全填；`research_design` 长篇三字段；不追加扩展字段 |
| `new_evaluation` | `method_explanation` 主体同上 + **追加 `benchmark_protocol`**（评估协议 + 性能指标）；`research_design` 长篇三字段 |
| `new_process` | `method_explanation` 主体同上 + **追加 `pipeline_steps`**（端到端步骤）；`research_design` 长篇三字段（procedure 字段可重） |
| `new_estimate` | `method_explanation` 主体同 `new_method`，但 `mechanism_logical` 重点讲"为什么这个估计量优于既有"；`research_design` 同 `new_method` |

**多 focus 论文**（如 Fu 2026 = new_method + new_evaluation）：
- `contribution_focus` 字段填数组 `["new_method", "new_evaluation"]`
- 扩展字段（如 `benchmark_protocol`）全填
- 渲染时按填写的字段分别渲染

## 6. 常见误区

1. **罗列代替段落**。症状：通篇短句清单、破折号、箭头，读不出推理过程。
   修正：回到第 0 节规则 1，把清单改写为承接式段落。
2. **motivation 写成"作者提出新方法"**。症状：循环论证。
   修正：motivation 必须先讲"既有方法在政治学实践中的弊端/不足"，再讲"作者为什么想解决"。
3. **method_explanation 写成论文复述**。症状：把 abstract 翻译一遍。
   修正：必须按决策 5 字段结构填写，每字段有明确"写什么"。
4. **research_design 写成"如何检验假设"**。症状：套用 quant 的 identification 思维。
   修正：方法论文的 research_design 是"怎么用 + 为什么这样设计"，不关心假设检验（决策 1）。
5. **results 写成"作者发现 HTE 存在"**。症状：空泛转述。
   修正：必须带具体数字 + 图表编号（决策 0 规则 9）。
6. **practical_guidelines 写成论文 conclusion 复述**。症状：抽象、不可操作。
   修正：必须给出"在什么场景用、怎么用、不能用的场景"三件事（决策 U7）。
7. **proof_appendix 把 LaTeX 翻译成中文**。症状：破坏数学可读性。
   修正：保留 LaTeX，讲解者口吻写"这一步在干什么、为什么需要这一步、直觉上等价于什么"（决策 4）。
8. **proof_appendix 缺 TOC**。症状：用户找不到目标定理。
   修正：附录顶部必须有 TOC（决策 12 + 13 + 模板）。
9. **跨 skill 文献网络不连**。症状：method 笔记与 quant/qual 笔记互不引用。
   修正：搜 vault 已有笔记，把真实存在的 citekey 链入（决策 U10）。
10. **忽略 contribution_focus**。症状：method_explanation 字段填得通用，没有按 focus 偏重。
    修正：参考 §5 字段侧重表，按 focus 调整 field 重点。
