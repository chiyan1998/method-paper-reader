{{! ============================================================
  方法论论文精读笔记模板 · 渲染契约(method-paper-reader v1.0)
  - 与 qual/quant 同款 Mustache-like 语法
  - 替换了:
    * 理论框架与命题 → method_explanation(决策 5)
    * research_design 内容(决策 3:长篇 a+b+c,短篇 a+b)
    * results 简化为以图为主(决策 1+7,10% 篇幅)
    * 末尾追加 proof_appendix 块(决策 6/12/13,顶部含 TOC)
  - 「我的阅读感受」占位区规则与 qual/quant 一致
  - 二轮改进:*_mermaid 字段(存在块,模板补 ``` 围栏)、
    实际运用指南要点用 > [!tip] callout(多行值由渲染器自动补 > 前缀)
============================================================ !}}
---
citekey: {{citekey}}
title: "{{title}}"
authors: [{{#authors}}"{{.}}", {{/authors}}]
year: {{year}}
venue: "{{venue}}"
doi: "{{doi}}"
methods: [{{#methods}}"{{.}}", {{/methods}}]
contribution_focus: [{{#contribution_focus}}"{{.}}", {{/contribution_focus}}]
tags: [{{#tags}}"{{.}}", {{/tags}}]
status: {{status}}
rating: {{rating}}
related: [{{#related_works}}"[[{{citekey}}]]", {{/related_works}}]
replication_link: {{replication_link}}
created: {{created}}
updated: {{updated}}
---

# {{title}}

> {{#title_zh}}**译名**：{{title_zh}}{{/title_zh}}

> [!note] 我的阅读感受（留给你自己）
> （此区域供你手写个人阅读感受：印象最深的论点、存疑之处、与自身研究的关联等。笔记生成时此处为空，请随时补写；重新渲染时会自动保留你已写下的内容。）

**贡献类型标签**：{{#contribution_focus}}{{.}}, {{/contribution_focus}}

## 摘要与关键词

{{abstract.zh}}

**关键词**：{{#keywords}}{{zh}}（{{en}}）、{{/keywords}}

## 所属研究领域

{{field}}

## 研究动机与研究问题

{{motivation}}

{{research_question}}
{{#figures@动机}}

![[{{file}}]]

*{{label}}。{{caption}}*{{#note}}{{note}}{{/note}}
{{/figures@动机}}

## 文献综述与研究缺口

{{literature_review}}
{{#figures@综述}}

![[{{file}}]]

*{{label}}。{{caption}}*{{#note}}{{note}}{{/note}}
{{/figures@综述}}

## 新方法说明

**方法名**：{{method_explanation.method_name}}

{{method_explanation.mechanism_logical}}
{{#method_explanation.mechanism_mermaid}}

```mermaid
{{.}}
```
{{/method_explanation.mechanism_mermaid}}

### 关键创新点

{{method_explanation.key_innovation}}
{{#method_explanation.core_assumptions}}

### 核心假设

{{method_explanation.core_assumptions}}
{{/method_explanation.core_assumptions}}
{{#method_explanation.worked_example_or_proof_sketch}}

### 走一遍：例子 / 证明草图

{{method_explanation.worked_example_or_proof_sketch}}
{{/method_explanation.worked_example_or_proof_sketch}}
{{#method_explanation.pipeline_steps}}

### 端到端 pipeline 步骤

{{method_explanation.pipeline_steps}}
{{/method_explanation.pipeline_steps}}
{{#method_explanation.benchmark_protocol}}

### 评估协议

{{method_explanation.benchmark_protocol}}
{{/method_explanation.benchmark_protocol}}

> [!tip] 实际运用指南要点
> {{method_explanation.practical_guidelines}}
{{#figures@新方法}}

![[{{file}}]]

*{{label}}。{{caption}}*{{#note}}{{note}}{{/note}}
{{/figures@新方法}}

## 研究设计

### 输入 / 输出 / 适用边界

{{research_design.interface}}

### 实施流程 / 步骤分解

{{research_design.procedure}}
{{#research_design.procedure_mermaid}}

```mermaid
{{.}}
```
{{/research_design.procedure_mermaid}}
{{#research_design.design_rationale}}

### 设计意图与 trade-off

{{research_design.design_rationale}}
{{/research_design.design_rationale}}

## 结果

{{#results.blocks}}
**{{target}}**。{{finding}}{{#interpretation}}

> 解读：{{interpretation}}
{{/interpretation}}

{{#figure_file}}
![[{{figure_file}}]]

*{{figure_caption}}*
{{/figure_file}}
{{/results.blocks}}
{{#figures@结果}}

![[{{file}}]]

*{{label}}。{{caption}}*{{#note}}{{note}}{{/note}}
{{/figures@结果}}

## 结论与启示

{{conclusion}}
{{#figures@结论}}

![[{{file}}]]

*{{label}}。{{caption}}*{{#note}}{{note}}{{/note}}
{{/figures@结论}}

## 文献网络

{{#related_works}}
- [[{{citekey}}]] — {{relation}}：{{note}}
{{/related_works}}

## 证明附录

> [!warning] 讲解由 LLM 生成，请回到原文核对
> 本附录按作者原文中 Theorem / Proposition / Lemma / Remark 等结果的顺序展开；若原文未使用编号标签，则按内容给出描述性标题。每条讲解 ≤ 2000 字，附录顶部含 TOC 索引便于跳读。

### 目录

{{#proof_appendix.toc}}
- [{{label}}（{{type}}，p. {{original_page}}）](#{{anchor}})
{{/proof_appendix.toc}}

{{#proof_appendix.blocks}}
### {{label}}（{{type}}，p. {{original_page}}） {#{{anchor}}}

> **作者原文陈述**：{{statement}}

{{#original_latex}}
> **原文 LaTeX**：
>
> $$
> {{original_latex}}
> $$
{{/original_latex}}

**讲解**（{{source_skill}}，置信度 {{confidence}}）：

{{explanation}}

{{#?key_steps}}
**关键步骤**：
{{#key_steps}}
- {{.}}
{{/key_steps}}
{{/key_steps}}

{{#intuition}}
> 💡 **直觉**：{{intuition}}
{{/intuition}}

{{/proof_appendix.blocks}}

{{#replication_link}}
## 方法复现报告

→ {{replication_link}}
{{/replication_link}}
