# idea-domain-grounding - 领域证据账本

> **AI 使用声明**: 与 `idea-domain-grounding` 开发态 L0/L1 基座同目录存放。先扫顶部 6 列索引表复用有效卡并续编最大 `EV-xx`；判定列保持纯净三态（`证实`/`证伪`/`存疑`），状态列区分 `有效·待吸纳` 与 `有效·已吸纳`（基座阶段二落地后回标，禁改写 `锚点/反例` 原文）；仅 `L1` 可支撑外部客观规律型 `INV-xx`（标 `(依据 EV-xx)`），工程约定型标 `(参考 EV-xx, L2)`；同命题补证升格原地更新原号；结论反转或失效新建 `EV-yy` 并将旧卡压为 1 行墓碑。

## 证据总览索引

| ID | 关联基座项 | 判定 | 等级 | 状态 | 极简结论（≤25字） |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `EV-01` | `INV-04` / `ACT-02` | 证伪 | **L1**（本地实测） | 有效·已吸纳 | 纯行数上限诱发中文单行压缩，已改双维预算 |
| `EV-02` | `IF-04` / `INV-07` / `IF-05` | 证实 | **L1**（一手规范） | 有效·已吸纳 | 官方限 500 行且 <5000 tokens，禁跨 skill 父路径 |
| `EV-03` | `INV-04` / `INV-06` / `ACT-01` | 证实 | **L1**（一手摘要） | 有效·已吸纳 | 静态综述上下文增成本 >20%；仅留非标准硬约束 |
| `EV-04` | `INV-05` / `ACT-03` / `T-10` | 证伪 | **L1**（本地实测） | 有效·已吸纳 | 只读块未联动致腐化，局部 diff 缺全文存盲区 |

## 证据卡片记录

#### `EV-01` | 证伪 | **L1**（本地实测） | 有效·已吸纳 | 2026-11-29 | 关联：`INV-04`, `ACT-02`
- **锚点**：`SKILL.md` 148 行达 8,360 字（单行最长 483 字）、`context-contract` L1 70 行达 5,294 字（单行最长 455 字）、下游 `cognitive-english-study-map.md` 46 行达 7,127 字节 @ `idea-domain-grounding-bundle/` 及工作区实测（语境：高密度中文 Markdown 基座）
- **反例/边界**：纯行数上限能挡住多级子节堆砌，但对“单行塞 400+ 字”完全失明，触发古德哈特效应并损害扫描可读性。
- **基座建议**：升级为行数 + 字数双维预算（L0 ≤100 行且 ≤3,500 字；L1 ≤80 行且 ≤3,500 字；单条/单元格避免 >150 字）。（已落地：L0 `INV-04`、`context-contract` L1、`deepening-guide.md`）

#### `EV-02` | 证实 | **L1**（一手规范） | 有效·已吸纳 | 2026-11-29 | 关联：`IF-04`, `INV-07`, `IF-05`
- **锚点**：`"Instructions (< 5000 tokens recommended)"` / `"Keep your main SKILL.md under 500 lines"` / `"When referencing other files in your skill, use relative paths from the skill root"` / `"Keep file references one level deep from SKILL.md"` @ `https://agentskills.io/specification`（语境：LF Projects Agent Skills Specification，页面未标版本，2026-11-29 实核）
- **反例/边界**：中文 8,360 字已逼近 5,000 tokens 推荐上限；硬写跨目录 `../domain-evidence/SKILL.md` 违背 skill 根目录相对路径口径，单装时直接断链。
- **基座建议**：在 `INV-07` 补齐 token/字数预算并将深化期模板拆入 `references/deepening-guide.md`；跨技能改按名称调用并提供独立安装降级底线。（已落地：L0 `INV-07`、`skill-engineering` L1、`runtime/SKILL.md` 与 `references/deepening-guide.md`）

#### `EV-03` | 证实 | **L1**（一手摘要） | 有效·已吸纳 | 2026-11-29 | 关联：`INV-04`, `INV-06`, `ACT-01`
- **锚点**：`"providing context files does not generally improve task success rates, while increasing inference cost by over 20% on average... repository overviews, although popular and recommended by model providers, are not helpful. We conclude that while context files are useful for specifying non-standard coding practices, any attempts to improve performance should be rigorously evaluated before deployment."` @ `https://arxiv.org/abs/2602.11988`（语境：Gloaguen et al., arXiv:2602.11988v3 [cs.SE]，2026-09-29；核实摘要页，SWE-bench 及开源仓库编码场景）
- **反例/边界**：验证了“仅固化非标准约束、禁常识综述、按需加载”的正确性，但也警示常驻规则过密会触发过度验证与指令衰减（另据 L2 综述 *IFScale* / *HANDBOOK.md* [arXiv:2607.25398] 提示高密度常驻规则存在阈值衰减与合理化覆盖）。
- **基座建议**：对 `SKILL.md` 与 L0/L1 常驻规则密度做减法，不靠堆叠流程说教追求稳定。（已落地：L0 `INV-06`、`context-contract` L1、`runtime/SKILL.md` 瘦身 -42%）

#### `EV-04` | 证伪 | **L1**（本地实测） | 有效·已吸纳 | 2026-11-29 | 关联：`INV-05`, `ACT-03`, `T-10`, `IF-05`
- **锚点**：全部 3 份 L1 在引入 `IF-05` 后正文已锁定 `IF-05` 并增 `ACT-04`/`ACT-REQ-04`，但文末只读 YAML 的 `locked_refs` 全漏 `IF-05` 且 `golden_cases` 零覆盖 `IF-05` 与外置 Spec 懒剥离 @ `idea-domain-grounding-bundle/dev-context/*-domain-*.md`（语境：2026-11-29 本项目自身实测；佐证 L2 综述 2024–2026 LLM-as-a-Judge 局部 diff 缺全文盲区）
- **反例/边界**：只读块保护挡住了顺手删改，却因缺同步触发机制导致契约腐化；`ACT-03` 仅喂 `L0 + 只读块 + diff` 致核验方看不到完整 L1，无法校验篇幅与 `ACT-xx` 完整性。
- **基座建议**：`ACT-03` 改为输入 `L0 + 修订后完整目标 L1 + diff`（仍剥离修改历史与写权限）；`T-09` 新增“只读块同步检查”；补齐 3 份 L1 缺失 `IF-05` 与 `GC`。（已落地：L0 `INV-05`、3 份 L1 全部同步、`deepening-guide.md`）

> **底线重申**: 禁止以搜索综述冒充 `L1`、禁止将循环转述算独立印证、禁止把不可达误判为 `证伪`、禁止保留已失效旧卡正文造成模型串扰（推翻必压为 1 行墓碑），禁止越界修改基座正文。
