# 方法论论文复现报告写作指南（method-paper-reader）

> 何时加载本文件：执行工作流 B（方法复现报告），进入"按 mode 执行"环节之前。
> 本文件回答两个问题：方法论论文的"复现"跟定量论文有什么不同，以及如何按
> `schemas/replication-report.schema.json` 的字段填写 + 决策 11 的三模式 + 决策 10 的四块式结构
> 产出一份合格的复现报告。

## 0. 风格规则（最高优先级，违反任何一条都必须返工）

1. **诚实优先于完整（铁律）**。
   - 所有"对照结果"必须来自真实运行输出；LLM 不得伪造仿真结果。跑不通的脚本 →
     记录失败原因 + 环境，**不得**用"理论上应该匹配"之类的措辞。
   - `run_order.executed`、`output`、`environment`、`comparison` 必须与**磁盘证据**逐条一致：
     声称的输出路径必须经 `ls` 确认实际存在；未实际执行的一律 `executed: false` /
     `status: "skipped"`，并在 `skip_reason` 写明。
   - `scan_summary` / `directory_tree` 必须与本机磁盘实际内容一致；**禁止照抄复现包内
     README 的描述**（外层 zip 未解压就写"外层 zip 未解压"；文件数必须实数出来）。
   - `environment` 记录本机真实版本、真实种子与实测时长；禁止多篇雷同的模板填充
     （同样的 OS/版本/种子出现在多份报告即是信号）。
   - 复现包自带的作者产物（PDF/图片/表格输出）被用作报告图片时，图源必须标
     `作者原版输出`，不得声称"本次复现产出"；跑不通时用原文截图兜底并标
     `原文截图` / `补充材料截图`。
2. **复现 ≠ 教学**。本报告不解释"什么是 Monte Carlo""什么是 LASSO"——这些是 quant 复现报告的范围。
   本报告只关注："我跑了作者的代码，得到了什么，与原文一致吗，为什么一致/不一致"。
3. **proof 不在复现报告里重写**。决策 10 块 5 明确："证明讲解链接 → 阅读笔记附录"，
   复现报告不重复 proof 讲解。理由：proof 是阅读笔记的"深入浅出"产物，复现报告是"跑出来"产物，
   两者职责不同，强行合并会让两份笔记都臃肿。
4. **环境与版本**。所有依赖、版本、随机种子必须**真实记录**（不要写"approximately"）。
5. **红色预警**。复现包超大、LLM API 不可用、缺数据等阻断项**必须在 mode_rationale 里写清楚**，
   不藏起来。

## 1. 方法论论文复现 vs 定量论文复现：5 个关键区别

| 维度 | 定量论文（quant） | 方法论文（method） |
|---|---|---|
| 复现目标 | 跑真实数据 → 对照原文表 | 跑仿真 + 跑 illustration → 对照 simulation 表/图 + illustration 数字 |
| 复现包质量 | 通常完整（含 code + data） | **经常不完整**：LLM API 不可复现、巨型仿真数据、商业软件 |
| 模式 | Full only | **Full / Partial / Docs-only 三模式**（决策 11） |
| 复现报告结构 | 4 块（包概览 / 环境 / 数据+结果对照 / 总结） | **4 块（包概览 / 环境 / 仿真复现 / illustration 复现）**（决策 10） |
| 证明 | 通常不含 | **proof 在阅读笔记附录，复现报告只链接** |

## 2. 决策 10：四块式复现报告结构

### 2.1 块 1：复现包概览（`overview` 字段）

**写什么**：

- **source**：复现包来源（用户附 / 期刊官网 / openICPSR / Harvard Dataverse / OSF / GitHub / 不可得）
- **source_url**：下载链接
- **package_root**：解压后的复现包根目录（`Data/<citekey>_replication_package/`）
- **scan_summary**：从 `scan_replication.py scan` 模式直接复用
  - `total_files` / `languages_detected` / `has_data` / `master_candidates`
- **directory_tree**：text 树形图（参考 quant 同款）—— **必做且必须图示化**
  ```
  ├── code/
  │   ├── application-1.R       # Liberia 实证
  │   ├── application-2.R       # Broockman-Kalla 复现
  │   ├── functions.R           # 共用函数
  │   └── run.R                 # 主控脚本
  ├── data/
  │   └── liberia_cps.Rdata
  └── REPRODUCING.md            # 复现说明
  ```
- **data_flow_diagram**：Mermaid 数据流图（节点用文件名、边注明传递的数据集）
- **run_order**：有序列表（每条 step 含 script、produces、executed 三个字段）

**反面教材**：
- ❌ "复现包包含代码和数据"（废话，应有具体数字）
- ❌ 不画树形图（让用户自己 cd 进去看）
- ❌ run_order 不标"本次是否执行"（用户不知道哪段跑了、哪段没跑）

### 2.2 块 2：环境与方法（`environment` 字段）

**写什么**：

- `os`：操作系统（macOS 14.5 / Ubuntu 22.04 等）
- `language`：R / Python / Stata / Julia / MATLAB / 混合 / N/A
- `language_version`：具体版本（R 4.3.1 / Python 3.11.4）
- `isolation`：隔离环境（venv / conda / renv / 全局）
- `random_seed`：随机种子
- `runtime_minutes`：总运行时长
- `packages`：核心依赖表（name / version / required）—— 必填

**反面教材**：
- ❌ "复现环境是 R 4.3"（不够，应该列 R 包版本）
- ❌ 不写 random_seed（结果不可复现）

### 2.3 块 3：仿真复现（`simulation_results` 数组）

**写什么**：

每条 simulation 一个对象：
- `target`：原文表/图编号（如 "Table 1"、"Figure A3"）
- `status`：`success` / `partial` / `skipped` / `failed`
- `skip_reason`：skipped 时的原因（如 "LLM API 不可用"、"包过大跳过仿真数据子目录"）
- `script`：运行的脚本路径
- `output`：输出文件路径
- `comparison.match`：`完全一致` / `近似一致` / `部分一致` / `不一致` / `无法对照`
- `comparison.diff_reason`：差异原因（包版本、随机种子、平台差异等）
- `notes`：备注
- `figures`（二轮改进，逐条必登记）：本结果条目的相关图表，每条 `{file, caption, source}`。
  `file` 为 vault 相对路径（如 `Attachments/fu2026/sim1.png`）；`caption` 一句话说明，
  含与原文的关键数字对照；`source` 四选一：`本次复现产出`（实跑生成）/
  `作者原版输出`（复现包自带产物）/ `原文截图` / `补充材料截图`（跑不通时
  extract_figures.py 截图兜底）。模板自动渲染为 `![[…]]` 嵌入 + 图源标注

**partial mode 的处理**：

- simulation 跑了一部分 → 标 `partial`，`comparison.match` 按实际跑出来的部分评估
- simulation 全部跳过 → `status: "skipped"`，`skip_reason` 写明
- 仿真代码报错 → `status: "failed"`，`skip_reason` 写明失败原因（"packrat 包在 R 4.3 下不兼容"）

**反例**：
- ❌ "全部跑通"（应具体到每个 table）
- ❌ "结果与原文一致"（应给具体数字对比）
- ❌ "可能因随机种子略有差异"（应给实际差异百分比）
- ❌ 只报成败不附图（所有相关图/表应逐张登记进 `figures[]` 嵌入呈现）
- ❌ 把复现包自带的作者产物说成自己跑出来的（图源必须如实区分）

### 2.4 块 4：经验例证复现（`illustration_results` 数组，conditional）

**写什么**：

每条 illustration 一个对象：
- `name`：illustration 名称（如 "Liberia community policing"、"Broockman-Kalla transgender"）
- `priority`：`primary` / `secondary` / `skipped`（决策 §6.5 默认：主方法论 > 次要 > 数据不可得）
- `status` / `skip_reason` / `script` / `data` / `output` / `comparison` / `notes` / `figures`：与块 3 同款

**多 illustration 的优先级**（决策 §6.5）：

默认优先级：
1. **primary**：作者在主论文中明确呈现的应用（"Section 4.1" "Section 4.2"）
2. **secondary**：作者在 supplementary 中呈现的应用
3. **skipped**：数据不可得 / 跑不通

用户可在第 2 步手动调整（"我希望优先看 police stops 那个"）。

**反例**：
- ❌ 三个 illustration 全部跑通就 3 个全列（应该按优先级排序 + 简评）
- ❌ illustration 失败就跳过不说（应该写明失败原因 + 建议）

### 2.5 块 5：复现总体评价（`overall_assessment` 字段）

**写什么**：

- `summary`：一段话总结复现情况
- `verdict`：`全部复现成功` / `主要复现成功` / `部分复现成功` / `未实际复现` / `用户跳过`
- `limitations`：局限性列表（每条完整句子）
- `improvements_suggested`：改进建议列表

**反例**：
- ❌ verdict 与 summary 矛盾（summary 说"主要复现成功"，verdict 标"全部复现成功"）
- ❌ limitations 只写"时间不够"（应说明具体哪些部分没跑、为什么）

### 2.6 块 6（决策 10 块 5）：证明讲解链接

不写证明讲解，直接链到阅读笔记附录：

```markdown
## 附：数理证明讲解

**本报告不重复证明讲解**，请回到阅读笔记的证明附录：

→ [[fu2026_方法论阅读笔记#证明附录]]
```

## 3. 决策 11：三模式（full / partial / docs-only）

### 3.1 模式的判断

由 `scan_replication.py both` 模式做硬规则评估（包大小、代码/数据完整性、不可复现依赖检测），
再由 LLM 做软判断（README 质量、代码可读性等），输出最终 mode。

**判断准则**：

| 条件 | mode |
|---|---|
| 有代码 + 有数据 + 包 < 100 MB + 无外部不可复现依赖 | `full` |
| 包 100-500 MB | `partial`（建议关注空间） |
| 包 > 500 MB | `partial`（建议只下载核心 + 关键数据） |
| 检测到 LLM API 关键词 | `partial`（LLM 部分自动 skipped） |
| 检测到 HPC / 云算依赖 | `partial`（依赖部分 skipped） |
| 代码有但数据缺失 | `partial`（仅生成代码清单） |
| 数据有但代码缺失 | `partial`（仅生成数据描述） |
| 仅有 README / Codebook | `docs-only` |
| 用户主动说"这次不跑" | `skip` |

### 3.2 模式对模板的影响

模板按 mode 切换可见性：
- `full`：所有块齐全
- `partial`：overview + environment + 部分 simulation/illustration（其他标 skipped）+ assessment
- `docs-only`：仅 overview + assessment，其他块"本次复现未实际执行"
- `skip`：仅 overview + assessment

### 3.3 mode 对 status 的影响（决策 §7.4 + U13）

- `full` 完成 → 阅读笔记 status = "已复现"
- `partial` / `docs-only` 完成 → 阅读笔记 status = "已读"
- `skip` → 阅读笔记 status 保持不变

## 4. 巨型包处理（决策 11 + 风险 8）

**示例**：Bicalho et al. 2026 复现包 = 893 MB，含 907 MB 仿真数据。

**警告流程**（§6.3 工作流 B 第 1c 步）：

1. skill 检索到包 → **第 2 步前先展示包大小**（`package_size_mb: 893`）
2. **警告用户**（print + 用户确认 prompt）：
   > ⚠️ 该复现包 893 MB，远超 100 MB 阈值，建议只下载核心 + 关键数据（< 50 MB）。
   > 是否继续？[Y/n]
3. 用户确认 → 完整下载
4. 用户取消 → mode = "skip" 或 "docs-only"

**可选优化**（U11）：
- 只下载 `README.md` + `code/` 目录 + 必要的小数据文件
- 大数据文件软链接到外部存储

## 5. LLM 不可复现处理（决策 11 + 风险 9）

**示例**：Benoit et al. 2026 复现包只有 LLM 输出 `.rds` 数据，无 LLM API 调用代码（因为商用 LLM 不可复现）。

**处理流程**：

1. `assess_replicability()` 检测到 LLM API 关键词 → mode 候选 = "partial"
2. LLM 软判断后确认 → mode = "partial"
3. 复现报告块 3（simulation）—— 标"无 simulation 步骤"（因为没有仿真代码可跑）
4. 复现报告块 4（illustration）—— 跑 .rds 数据对照，标"LLM 调用本身不可跑，只对照 LLM 输出与原文"
5. 评估块：verdict = "部分复现成功"（"仅 LLM 输出对照成功，原始 LLM 调用不可复现"）

**反例**：
- ❌ 因为 LLM 部分跑不了就放弃整篇复现报告
- ❌ 用 LLM 自己重新跑 LLM 调用去"复现"（违反原始 LLM 不可复现的事实）

## 6. 多 illustration 优先级（决策 §6.5）

**优先级排序规则**：

1. **primary**（最优先）：
   - 作者在主论文某节明确呈现（"Section 4"、"Table 1"、"Figure 2"）
   - 展示新方法的核心应用
2. **secondary**（次要）：
   - 作者在 supplementary material 中呈现
   - 展示新方法的扩展应用
3. **skipped**（跳过）：
   - 数据不可得（用户没附，扫描没找到）
   - 跑不通（重试 2 次仍失败）
   - 用户手动跳过

**用户手动调整**：在第 2 步（assess 之后）可手动改 priority，比如：
> "我希望优先看 police stops 那个 illustration，跳过 Liberia 和 Broockman-Kalla。"

skill 接受这个调整后，更新 illustration_results 数组的 priority 字段。

## 7. 跨笔记互链（决策 §6.3 工作流 B 第 9 步）

**复现报告头部**（3 条）：

```markdown
# 方法复现报告：<title>

> **对应阅读笔记**：[[<citekey>_方法论阅读笔记]]
> **数理证明讲解**：[[<citekey>_方法论阅读笔记#证明附录]]
> **复现模式**：`<mode>` — <mode_rationale>
```

**阅读笔记 frontmatter 更新**：

```yaml
replication_link: "[[<citekey>_方法复现报告]]"
status: "已复现"  # 或 "已读"（partial / docs-only）
```

**Obsidian wikilink 跳转**：
- 阅读笔记 ↔ 复现报告 双向链接
- 复现报告的"#证明附录"锚点 → 阅读笔记附录的 `<a name="...">` 标签

## 8. 常见误区

1. **不画 directory tree**。症状：让用户自己 cd 进去看。
   修正：Mermaid 树形图或 text tree 必做。
2. **不写 random_seed**。症状：结果不可复现。
   修正：每次跑都记下来。
3. **不写 comparison.diff_reason**。症状：标"部分一致"但没说为什么。
   修正：每次不一致都分析原因（包版本、平台、随机种子、参数）。
4. **把"未跑通"说成"理论上应该跑通"**。症状：欺骗用户。
   修正：诚实记录失败原因 + 建议后续重试路径。
5. **mode 标注与实际不符**。症状：partial mode 但所有 simulation 都 success。
   修正：mode 必须如实反映跑通/没跑通的部分。
6. **proof 在复现报告里重写**。症状：与阅读笔记重复，篇幅失控。
   修正：proof 链接到阅读笔记附录。
7. **巨型包直接下载不警告**。症状：用户磁盘被占满。
   修正：第 1c 步先警告。
8. **LLM 不可复现还强行跑**。症状：用 LLM 自己重新生成答案来"复现"。
   修正：诚实地标"LLM 调用本身不可复现"，只对照 LLM 输出。
9. **只报成败不展示图表**。症状：报告全文没有一个 `![[…]]` 嵌入，用户无法核验复现产物。
   修正：每条结果登记 `figures[]`（file/caption/source），模板自动嵌入并标图源。
10. **虚构输出路径或环境**。症状：报告里的输出路径磁盘上不存在、环境块是模板填充、
    扫描数字照抄复现包 README。
    修正：一切以磁盘证据为准（`ls` 核验、实测版本与时长）；没跑就如实标
    skipped/docs-only 并写明原因。
