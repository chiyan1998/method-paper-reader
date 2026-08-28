{{! ============================================================
  方法论论文复现报告模板 · 渲染契约(method-paper-reader v1.0)
  - 决策 10:四块式(overview / environment / simulation / illustration)
    + 证明讲解链接(指向阅读笔记附录,不重复)
  - 决策 11:三模式(full / partial / docs-only)+ skip
    模式影响每个块的渲染深度;模板按 mode 切换可见性
  - 与 quant 复现报告区别:proof 不在复现报告里重写,只链回阅读笔记附录
============================================================ !}}
---
citekey: {{citekey}}
title: "{{title}}"
authors: [{{#authors}}"{{.}}", {{/authors}}]
year: {{year}}
venue: "{{venue}}"
mode: {{mode}}
package_size_mb: {{package_size_mb}}
note_link: "{{note_link}}"
proof_link: "{{proof_link}}"
created: {{created}}
updated: {{updated}}
---

# 方法复现报告：{{title}}

> **对应阅读笔记**：[[{{note_link}}]]
> **数理证明讲解**：[[{{proof_link}}]]
> **复现模式**：`{{mode}}`{{#mode_rationale}}— {{mode_rationale}}{{/mode_rationale}}

---

## 一、复现包概览

**来源**：{{overview.source}}{{#overview.source_url}}
**链接**：{{overview.source_url}}
{{/overview.source_url}}
**包根目录**：`{{overview.package_root}}`
**大小**：{{package_size_mb}} MB

### 目录结构

```
{{overview.directory_tree}}
```

### 扫描摘要

- **总文件数**：{{overview.scan_summary.total_files}}
- **检测到语言**：{{#overview.scan_summary.languages_detected}}{{.}}, {{/overview.scan_summary.languages_detected}}
- **含数据**：{{overview.scan_summary.has_data}}
- **候选主控脚本**：{{#overview.scan_summary.master_candidates}}{{.}}, {{/overview.scan_summary.master_candidates}}

### 数据流

```mermaid
{{overview.data_flow_diagram}}
```

### 运行顺序

{{#overview.run_order}}
{{step}}. `{{script}}` → 产出：`{{produces}}`（本次执行：{{#executed}}是{{/executed}}{{^executed}}否{{/executed}}）
{{/overview.run_order}}

{{#figures@概览}}
![[{{file}}]]

*{{label}}。{{caption}}*
{{/figures@概览}}

---

## 二、环境与方法

| 项目 | 值 |
|---|---|
| 操作系统 | {{environment.os}} |
| 主语言 | {{environment.language}} {{environment.language_version}} |
| 隔离环境 | {{environment.isolation}} |
| 随机种子 | {{environment.random_seed}} |
| 总运行时长 | {{environment.runtime_minutes}} 分钟 |

### 已安装的包（核心依赖）

| 包名 | 版本 | 作者要求 |
|---|---|---|
{{#environment.packages}}
| {{name}} | {{version}} | {{required}} |
{{/environment.packages}}

---

## 三、仿真复现

{{#simulation_results}}
### {{target}} — 状态：`{{status}}`{{#skip_reason}} — *{{skip_reason}}*{{/skip_reason}}

{{#script}}
- 运行脚本：`{{script}}`
{{/script}}
{{#output}}
- 输出文件：`{{output}}`
{{/output}}

{{#comparison}}
- **对照结果**：`{{match}}`{{#diff_reason}} — {{diff_reason}}{{/diff_reason}}
{{/comparison}}

{{#notes}}
- 备注：{{notes}}
{{/notes}}
{{#figures}}

![[{{file}}]]

*{{caption}}（图源：{{source}}）*
{{/figures}}

{{/simulation_results}}
{{^simulation_results}}

*本次复现无 simulation 步骤（可能作者论文不含 Monte Carlo 仿真或 mode = partial/docs-only）。*
{{/simulation_results}}

---

## 四、经验例证复现

{{#illustration_results}}
### {{name}} — 优先级：`{{priority}}` — 状态：`{{status}}`{{#skip_reason}} — *{{skip_reason}}*{{/skip_reason}}

{{#script}}
- 运行脚本：`{{script}}`
{{/script}}
{{#data}}
- 数据：`{{data}}`
{{/data}}
{{#output}}
- 输出文件：`{{output}}`
{{/output}}

{{#comparison}}
- **对照结果**：`{{match}}`{{#diff_reason}} — {{diff_reason}}{{/diff_reason}}
{{/comparison}}

{{#notes}}
- 备注：{{notes}}
{{/notes}}
{{#figures}}

![[{{file}}]]

*{{caption}}（图源：{{source}}）*
{{/figures}}

{{/illustration_results}}
{{^illustration_results}}

*本次复现无 illustration 步骤。*
{{/illustration_results}}

---

## 五、复现总体评价

**总结**：{{overall_assessment.summary}}

**最终判定**：`{{overall_assessment.verdict}}`

{{#?overall_assessment.limitations}}
### 局限性

{{#overall_assessment.limitations}}
- {{.}}
{{/overall_assessment.limitations}}
{{/overall_assessment.limitations}}

{{#?overall_assessment.improvements_suggested}}
### 改进建议

{{#overall_assessment.improvements_suggested}}
- {{.}}
{{/overall_assessment.improvements_suggested}}
{{/overall_assessment.improvements_suggested}}

---

## 附：数理证明讲解

**本报告不重复证明讲解**，请回到阅读笔记的证明附录：

→ [[{{proof_link}}]]

---

> [!note] 我的阅读感受（留给你自己）
> （此区域供你手写复现过程的体会：哪一段脚本跑得最顺 / 哪一段卡住、跑出来的结果与原表/原图差异在哪里、是否建议后续改进等。Agent 不代写。）
