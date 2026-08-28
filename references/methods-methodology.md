# 方法论论文类型学（method-paper-reader）

> 何时加载本文件：工作流 0（路由判断）阶段 + 字段填写时参考。
> 本文件定义 method-paper-reader 服务的方法论论文**4 种贡献类型**（决策 8），
> 配合 4 篇示例论文作为 case library。

## 1. 4 种贡献类型学（决策 8）

### 1.1 `new_method`（新方法）

**定义**：作者提出一个全新的 estimator / test / procedure / algorithm，用于解决既有方法在
政治学实践中的某个具体弊端。

**典型特征**：

- 论文标题常含 "New"、"A new approach"、"Estimating..."、"A Framework for..."
- 必含 Theorem / Proposition / Lemma
- 必含 simulation 实验（与既有方法对比 Type-I error / power / bias）
- 通常有 1–N 个 empirical illustration
- 代码通常较完整（含 simulation scripts + data）

**method_explanation 字段侧重**：

- `method_name`：作者给方法取的名字 + 形式化定义 / 数学表达
- `mechanism_logical`：方法的核心逻辑——为什么这样设计能解决该问题
- `key_innovation`：相对既有方法的 1–2 个关键差异点
- `core_assumptions`：方法依赖的关键假设清单
- `worked_example_or_proof_sketch`：作者给的例子或证明草图
- `practical_guidelines`：**重点**讲"什么时候用、怎么用、不能用的场景"

**典型文献**：

- **Fu & Slough 2026 APSR** "Heterogeneous Treatment Effects and Causal Mechanisms" —
  提出"HTE-as-mechanism-test" framework，识别用 HTE 检测因果机制的合法条件
- **Hazlett, McMurry & Shinkre 2026 PA** "Post-Treatment Problems" — 提出
  "treatment reactive average causal effect (TRACE)"，用 "non-reactive group" 做部分识别

### 1.2 `new_evaluation`（新评估方式）

**定义**：作者提出一个新的 diagnostic / benchmark / metric / falsification test，
用于评估既有方法或新方法的某种属性。

**典型特征**：

- 论文标题常含 "Evaluating"、"Assessing"、"Testing"、"Diagnosing"、"A diagnostic for..."
- 必含 formal test / bound / diagnostic 形式
- 通常给出"什么情况下不工作"的具体条件
- 与 new_method 经常共存（"新方法 + 新评估"）

**method_explanation 字段侧重**（除 5 字段外 + 扩展 `benchmark_protocol`）：

- `benchmark_protocol`：评估协议——用什么数据 / 指标 / 假设来评估方法
- `practical_guidelines`：**重点**讲"如何用这个评估来检测你跑的方法有没有问题"

**典型文献**：

- **Fu & Slough 2026 APSR** — 识别"HTE 检测机制的 misinterpretation"风险（共存 new_method）
- **Bicalho, Bouyamourn & Dunning 2026 PA** "Power of Prognosis" — 提出
  "prognosis-weighted balance test" 评估 balance test 的 power / specificity

### 1.3 `new_process`（新流程 / workflow）

**定义**：作者提出一个端到端 pipeline（数据收集 → 清洗 → 估计 → 报告的协议），
或者开发一个新软件包 / 工具 / workflow。

**典型特征**：

- 论文标题常含 "Workflow"、"Pipeline"、"Protocol"、"An R package"、"A framework for..."
- 必含步骤分解 / 伪代码 / 函数列表
- 通常配套 R / Python / Julia 包
- 可能没有 formal Theorem，但有"步骤正确性"的论证

**method_explanation 字段侧重**（除 5 字段外 + 扩展 `pipeline_steps`）：

- `pipeline_steps`：端到端步骤分解——数据收集 → 清洗 → 估计 → 报告，每步说"在干什么、输入输出"
- `practical_guidelines`：**重点**讲"怎么一步步把这个 pipeline 跑起来"

**典型文献**：

- **Benoit et al. 2026 AJPS** "Using LLMs to Analyze Political Texts" — 提出
  "ensemble of LLMs + 6-step workflow" 用于政治文本分析（共存 new_method 的验证协议）
- **Bicalho et al. 2026 PA** — 提供 `pwtest` R 包实施 prognosis-weighted balance test

### 1.4 `new_estimate`（新估计）

**定义**：作者给某个已有量 / 参数提供一个新的 point estimator 或区间估计。
**与 new_method 的差别**：方法可能是算法的全部，估计可能只是其中的"估计量"那一步。

**典型特征**：

- 论文标题常含 "Estimating"、"An estimator for..."
- 主要贡献是"估计量的形式"或"估计的渐近性质"
- 通常不涉及完整的 workflow 或 procedure

**method_explanation 字段侧重**：

- `method_name`：估计量的名字 + 数学定义
- `mechanism_logical`：**重点**讲"为什么这个估计量在某些条件下优于既有估计量"
- `key_innovation`：与既有估计量的差异
- `practical_guidelines`：**重点**讲"在什么数据条件下用这个估计量"

**典型文献**：

- **与传统定量文献的差别**：quant 论文的 identification strategy 章节也是"新估计"的载体，
  但 quant 的精读笔记结构（研究设计、数据、识别、结果）能覆盖；method 笔记仅在"论文首要贡献
  是提出新估计量本身"时使用（如 Bickel 1975 关于 efficient estimator 那种纯方法论文）。

## 2. 4 篇示例论文的 contribution_focus 分类（决策 8 验证）

| 论文 | contribution_focus | 主要扩展字段 | 模式 | 触发原因 |
|---|---|---|---|---|
| **Fu & Slough 2026 APSR** | `["new_method", "new_evaluation"]` | `benchmark_protocol` | full | 典型论文 |
| **Hazlett et al. 2026 PA** | `["new_method", "new_evaluation"]` | `benchmark_protocol` | full | 长证明 + 3 illustration |
| **Bicalho et al. 2026 PA** | `["new_method", "new_process"]` | `pipeline_steps` | partial | 893 MB 巨型包 |
| **Benoit et al. 2026 AJPS** | `["new_process", "new_method"]` | `pipeline_steps` | partial | LLM API 不可复现 |

## 3. 4 种类型的路由关键（决策 9）

**路由 prompt（`contribution_focus_router.md`）判断 4 种类型的特征**：

| 类型 | 摘要关键词 | 章节标题特征 | 必含结构 |
|---|---|---|---|
| `new_method` | "we propose a new estimator/framework/approach" | 含 "Method"、"Framework"、"Estimator"、"Model" | Theorem/Proposition + Simulation |
| `new_evaluation` | "we propose a new test/benchmark/diagnostic" | 含 "Evaluation"、"Test"、"Benchmark"、"Diagnostic"、"Falsification" | Formal test + Bound + Diagnostic |
| `new_process` | "we propose a workflow/pipeline/protocol" | 含 "Workflow"、"Pipeline"、"Protocol"、"Steps" | 步骤图 + 伪代码 + R/Python 包 |
| `new_estimate` | "we propose a new estimator for [param]" | 含 "Estimation"、"Estimator"、"Inference" | Asymptotic properties + Simulation |

**多 focus 的判定**：

- 一篇论文可同时属于 2 个 focus，**`contribution_focus` 用数组存储**
- 例：Fu 2026 = new_method（HTE 框架）+ new_evaluation（机制检测的诊断规则）

## 4. 路由到其他 skill 的情况

如果论文**不属于**以上 4 类，路由 prompt 应**提前终止**并提示：

| 论文类型 | fallback |
|---|---|
| 经验论文（仅应用既有方法做实证发现） | `quant-paper-reader` 或 `qual-paper-reader` |
| 纯综述 / 教科书章节 | 通用文献笔记工作流 |
| 纯软件工具（无方法论创新） | 软件工具笔记工作流 |
| 政治学 / 经济学理论建模（无新方法） | `theory-paper-reader`（如果存在） |

## 5. 与 qual / quant 论文的边界

| 维度 | method | quant | qual |
|---|---|---|---|
| 主要贡献 | 新方法 / 评估 / 流程 / 估计 | 经验发现 | 经验发现（定性） |
| Theorem 必有性 | 通常必有 | 偶尔 | 几乎无 |
| Simulation 必有性 | 经常 | 偶尔（稳健性检验） | 几乎无 |
| R/Python 包 | 经常配套 | 经常配套（复现包） | 偶尔 |
| 阅读笔记核心 | 新方法说明（32%） | 识别策略（~15%） | 案例分析（~32%） |
| 复现核心 | 仿真 + illustration | 真实数据 + 估计 | 案例材料 + 编码 |

## 6. 经典案例库（v1 实施前补充）

以下 4 篇论文是 method-paper-reader 的"case library"——路由判断、字段填写、proof 讲解都可参考：

### 6.1 Fu & Slough 2026 APSR — 典型 case

- **Citekey**: `fu2026`
- **Title**: Heterogeneous Treatment Effects and Causal Mechanisms
- **Venue**: American Political Science Review
- **Contribution**: new_method（HTE-as-mechanism-test framework）+ new_evaluation
- **Proof 数量**: Remark 1, Remark 2, Theorem 1, Proposition 1（≥ 4 条）
- **Empirical illustrations**: 4 个 voter corruption 论文（未提供复现材料）
- **Simulation**: Monte Carlo in Supplementary Material
- **复现模式**: full（如材料齐全）
- **典型使用**: 测试"标准 method-paper-reader 流程"

### 6.2 Hazlett, McMurry & Shinkre 2026 PA — 长证明 case

- **Citekey**: `hazlett2026`
- **Title**: Post-Treatment Problems: What Can We Say about the Effect of a Treatment among Sub-Groups Who (Would) Respond in Some Way?
- **Venue**: Political Analysis
- **Contribution**: new_method（TRACE）+ new_evaluation（trimming bounds）
- **Proof 数量**: Theorem + Proposition × 多个（附录 A-E 全是长证明；≥ 8 条）
- **Empirical illustrations**: 3 个 (police stops hypothetical, Liberia, Broockman-Kalla)
- **典型使用**: 测试"长证明附录" + "3 illustration 优先级"

### 6.3 Bicalho, Bouyamourn & Dunning 2026 PA — 巨型包 case

- **Citekey**: `bicalho2026`
- **Title**: The Power of Prognosis: Improving Covariate Balance Tests with Outcome Information
- **Venue**: Political Analysis
- **Contribution**: new_method（prognosis-weighted test）+ new_process（pwtest R 包）
- **Proof 数量**: 几个 (含 asymptotic 推导)
- **Empirical illustrations**: 15+ study replications
- **Simulation**: HPC 生成，含 907 MB 仿真数据
- **复现模式**: partial（巨型包 → 警告 + 建议只下载核心）
- **典型使用**: 测试"巨型包警告流程" + "partial mode"

### 6.4 Benoit et al. 2026 AJPS — LLM 不可复现 case

- **Citekey**: `benoit2025`（注意：论文是 2026 期刊发表但原稿是 2025）
- **Title**: Using large language models to analyze political texts through natural language understanding
- **Venue**: American Journal of Political Science
- **Contribution**: new_process（LLM workflow）+ new_method（验证协议）
- **Proof 数量**: 1-2 个（主要是 workflow 论证）
- **Empirical illustrations**: 2 个 (manifestos + coalitions)
- **Simulation**: 无
- **复现模式**: partial（LLM API 不可复现 → 只对照 .rds 数据）
- **典型使用**: 测试"LLM 不可复现检测" + "pipeline_steps 扩展字段"
