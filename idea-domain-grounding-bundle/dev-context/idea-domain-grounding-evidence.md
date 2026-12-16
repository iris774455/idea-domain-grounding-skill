# idea-domain-grounding - 领域证据账本

> **AI 使用声明**: 与 `idea-domain-grounding` 开发态 L0/L1 基座同目录存放。先扫顶部 6 列索引表复用有效卡并续编最大 `EV-xx`；判定列保持纯净三态（`证实`/`证伪`/`存疑`），状态列区分 `有效·待吸纳` 与 `有效·已吸纳`（基座阶段二落地后回标，禁改写 `锚点/反例` 原文）；仅 `L1` 可支撑外部客观规律型 `INV-xx`（标 `(依据 EV-xx)`），工程约定型标 `(参考 EV-xx, L2)`；同命题补证升格原地更新原号；结论反转或失效新建 `EV-yy` 并将旧卡压为 1 行墓碑。

## 证据总览索引

| ID | 关联基座项 | 判定 | 等级 | 状态 | 极简结论（≤25字） |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `EV-01` | `INV-04` / `ACT-02` | 证伪 | **L1**（本地实测） | 有效·已吸纳 | 纯行数上限诱发中文单行压缩，已改双维预算 |
| `EV-02` | `IF-04` / `INV-07` / `IF-05` | 证实 | **L1**（一手规范） | 有效·已吸纳 | 官方限 500 行且 <5000 tokens，禁跨 skill 父路径 |
| `EV-03` | `INV-04` / `INV-06` / `ACT-01` | 证实 | **L1**（一手摘要） | 有效·已吸纳 | 静态综述上下文增成本 >20%；仅留非标准硬约束 |
| `EV-04` | `INV-05` / `ACT-03` / `T-10` / `IF-05` | 证伪 | **L1**（本地实测） | 有效·已吸纳 | 只读块未联动致腐化，局部 diff 缺全文存盲区 |
| `EV-05` | `ACT-01` / `ACT-02` / `SPEC-xx` / `DEC-xx` | 证实 | **L1**（一手指南+论文） | 有效·已吸纳 | 轻量指针与笔记有效，但禁无用途“盲引用” |
| `EV-06` | `T-09` / `SPEC-xx` / `DEC-xx` / `ACT-01` | 证实 | **L1**（一手论文） | 有效·已吸纳 | 过期文档90.1%压倒代码，需冲突防盲从护栏 |
| `EV-07` | `INV-02` / `INV-03` / `ACT-REQ-02` / `ACT-REQ-04` | 证伪 | **L1**（本地实测） | 有效·已吸纳 | 抽象选项与过早硬阈值致体验类项目三轮大返工 |
| `EV-08` | `INV-04` / `INV-05` / `ACT-02` / `ACT-03` | 证伪 | **L1**（本地实测） | 有效·已吸纳 | 纯格式核验与3500硬切致跨轮母体审美静默回归 |
| `EV-09` | `W` / `IF-03` / `IF-04` / `IF-05` / `INV-05` / `ACT-03` / `ACT-04` / `ACT-REQ-03` / `ACT-SKL-01` / `ACT-SKL-03` | 证伪 | **L1**（本地实测） | 有效·已吸纳 | 漏传参数、占位标签与主控拟题审查致跨模型契约漏检 |
| `EV-10` | `IF-05` / `INV-04` / `ACT-REQ-01` | 证伪 | **L1**（真实实测） | 有效·已吸纳 | 探索期早升L0/L1且裸跑合成实验致交付形态脱节与升维受限 |
| `EV-11` | `INV-01` / `INV-02` / `ACT-REQ-04` | 证伪 | **L1**（本地实测） | 有效·已吸纳 | 对话直抛黑话致猜题盖章，已立人机双语隔离 |
| `EV-12` | `IF-05` / `INV-04` / `INV-07` / `ACT-REQ-01` / `ACT-REQ-04` / `ACT-SKL-01` | 证伪 | **L1**（本地实测） | 有效·已吸纳 | 单层锁死致中途换轨难且主文件超预算，升级双层与全套瘦身 |
| `EV-13` | `IF-05` / `INV-01` / `INV-02` / `INV-04` / `INV-07` / `ACT-REQ-01` / `ACT-REQ-04` / `ACT-SKL-01` | 证伪 | **L1**（本地实测） | 有效·已吸纳 | 96处主文件禁令+6份换轨+余353字+执行真空，改减法下沉+常驻壳+去配额 |
| `EV-14` | `IF-05` / `INV-02` / `INV-04` / `INV-07` / `ACT-REQ-01` / `ACT-REQ-04` / `ACT-SKL-01` / `ACT-SKL-03` | 证伪 | **L1**（本地长程实战） | 有效·已吸纳 | 长对话Compaction+探索暂定悬空+全绿叠加诱发JSON双写缝合怪 |
| `EV-15` | `IF-05` / `INV-02` / `INV-04` / `ACT-REQ-01` / `ACT-REQ-04` | 证伪 | **L1**（本地换轨体检） | 有效·已吸纳 | EV与交付混同、缺@sha、L1硬切与生造词传染 |
| `EV-16` | `IF-05` / `INV-02` / `INV-03` / `INV-04` / `ACT-REQ-01` / `ACT-REQ-02` / `ACT-REQ-04` | 证伪 | **L1**（本地源码与实战复盘） | 有效·已吸纳 | 先定切片倒推砍域致早锚，须宽识别交叉再按势择步 |

## 证据卡片记录

#### `EV-01` | 证伪 | **L1**（本地实测） | 有效·已吸纳 | 2026-11-29 | 关联：`INV-04`, `ACT-02`
- **锚点**：`SKILL.md` 148 行达 8,360 字（单行最长 483 字）、`context-contract` L1 70 行达 5,294 字（单行最长 455 字）、下游 `cognitive-english-study-map.md` 46 行达 7,127 字节 @ `idea-domain-grounding-bundle/` 及工作区实测（语境：高密度中文 Markdown 基座）
- **反例/边界**：纯行数上限能挡住多级子节堆砌，但对“单行塞 400+ 字”完全失明，触发古德哈特效应并损害扫描可读性。
- **基座建议**：升级为行数 + 字数双维预算（L0 ≤100 行且 ≤3,500 字；L1 ≤80 行且 ≤3,500 字；单条/单元格避免 >150 字）。（已落地：L0 `INV-04`、`context-contract` L1、`deepening-guide.md`）

#### `EV-02` | 证实 | **L1**（一手规范） | 有效·已吸纳 | 2026-11-29 | 关联：`IF-04`, `INV-07`, `IF-05`
- **锚点**：`"Instructions (< 5000 tokens recommended)"` / `"Keep your main SKILL.md under 500 lines"` / `"Keep file references one level deep from SKILL.md"` / `"scripts/ Contains executable code that agents can run. Scripts should: Be self-contained or clearly document dependencies / Include helpful error messages / Handle edge cases gracefully"` @ `https://agentskills.io/specification`（语境：LF Projects Agent Skills Specification，2026-08-04 修订，2026-12-13 复核）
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

#### `EV-05` | 证实 | **L1**（一手指南+实证论文） | 有效·已吸纳 | 2026-11-30 | 关联：`ACT-01`, `ACT-02`, `SPEC-xx`, `DEC-xx`
- **锚点**：`"agents built with the 'just in time' approach maintain lightweight identifiers (file paths, stored queries, web links, etc.) and use these references to dynamically load data into context at runtime"` 及 `"Structured note-taking... allows the agent to track progress across complex tasks"` @ `https://www.anthropic.com/research/effective-context-engineering-for-ai-agents`（语境：Anthropic Engineering，2025-09-29 发布/2026-10-18 修订）；并证 `"Blind Reference... occurs when an AGENTS.md file contains references to external documents, files, or directories without explaining their purpose or scope"`（100 仓库确认 14 例，精确率 87%；`Context Bloat` ≥200 行占 42%；`Conflicting Instructions` 确认 16 例且常与 `Context Bloat` 共现） @ `https://arxiv.org/html/2606.15828v5`（语境：SCAM 2026，dos Santos et al.，2026-07-30 v5）
- **反例/边界**：Anthropic 警示动态探索慢于预加载，缺导航启发式会浪费上下文走死胡同；SCAM 2026 显示无用途/范围说明的外部指针（Blind Reference）会诱发误加载大文档或忽略关键引用（注：该论文检测基于单模型 `gemini-3.1-flash-lite` 且 `Conflicting Instructions` 精确率仅 57%）。
- **基座建议**：`[契合三检：语境符W（通用大模型长会话开发） / 代价不撞Non-Goals与底线 / 粒度直接遵循]` -> 证实 L2 轻量索引 + `decisions.md` 方向正确；建议在模板 B-3 `specs/_index.md` 及 L1 外置指针强制补 1 栏/1 句极简「用途与加载时机（≤15字）」，彻底杜绝 Blind Reference。（已落地：`context-contract` L1、`deepening-guide.md`）

#### `EV-06` | 证实 | **L1**（一手实证论文） | 有效·已吸纳 | 2026-11-30 | 关联：`T-09`, `SPEC-xx`, `DEC-xx`, `ACT-01`
- **锚点**：`"Without the sentence, 90.1% of the agents' choices followed the stale file. Claude Code pointed out the conflict in 79 of 80 runs and still followed the file. Codex CLI rewrote the existing code to match the file in 20 of 80 runs, and the project's own tests then failed in 17 of them."` 机理：`"the instruction file reaches the model as an instruction and the code as tool output, which models are trained to rank lower."` @ `https://arxiv.org/abs/2610.30571` 及 `https://arxiv.org/html/2610.30571v1`（语境：Xu & Wu，2026-10-22 v1，40 个 Python 项目 × Claude Code/Codex CLI 单次无人值守任务实测）
- **反例/边界**：论文的纠偏单句（冲突时遵循现有代码并上报）使遵循代码率从 4.2% 升至 91.4%、测试通过率从 89.4% 升至 100%，但仅适用“文档已过时、现有代码为准”单向场景；若团队有意用新规范覆盖旧代码则语义相反，且即使加该句仍有 ~8.6% 残留盲从。
- **基座建议**：`[契合三检：语境符W（代码仓与 Spec/DEC 并存） / 代价不撞Non-Goals（纯 Markdown 1 句话护栏） / 粒度直接遵循]` -> 建议在 `deepening-guide.md` 的 L2 `SPEC-xx`/`specs/_index.md` 与 `decisions.md` 头部增补**冲突防盲从护栏**（实现路径/代码细节以现行仓库核实，冲突时严禁盲按过期 Spec/DEC 强改回旧代码，须停手上报由用户裁决；同时与上位领域 `INV` 红线区隔），并将“对应源码路径”降级为**模块/目录级锚点**以减少重构漂移。（已落地：`context-contract` L1、`deepening-guide.md`）

#### `EV-07` | 证伪 | **L1**（本地实测） | 有效·已吸纳 | 2026-12-04 | 关联：`INV-02`, `INV-03`, `ACT-REQ-02`, `ACT-REQ-04`
- **锚点**：`visual-readme-skill` 实战（会话 `6c9cc533`，499 步完整日志）中，阶段一在纯抽象选项下获用户连续 `A A A A` / `A A` / `A A A` 盖章，但因放行“有外壳无质量内核”的伪清晰设想、漏掉写作语篇与拓扑含金量域，且将经验数字（`≤7 节点` / `≤1 色` → `8–16 节点`）拍成无条件 `INV`，导致 v1→v2→v3→v4 三轮大返工 @ `brain/6c9cc533-fa39-4758-a0f3-d84a9d151b6b/.system_generated/logs/transcript.jsonl`（语境：2026-12-04 高主观审美/表达型工具本地实战）
- **反例/边界**：仅针对“视觉/写作/信息密度/交互体验”等隐性知识密集型项目显著；对纯协议/算法类客观硬规格项目，抽象架构选项仍可直接收敛，不应强行插做样板制造流程税。
- **基座建议**：`[契合三检：语境符W（通用大模型对齐隐性需求） / 代价不撞Non-Goals（仅阶段一轻量微标本与可选分流） / 粒度直接遵循]` -> 修订 L0 `INV-02`/`INV-03` 与 `requirements-cia` L1：增补伪清晰设想拦截、价值维度反查、体验题 3–5 行微标本与纯品味去 `(推荐)`、Spike-First 可选分流及反经验魔法数字红线。（落地锚点：L0 `INV-02`/`INV-03`、`requirements-cia` L1）

#### `EV-08` | 证伪 | **L1**（本地实测） | 有效·已吸纳 | 2026-12-04 | 关联：`INV-04`, `INV-05`, `ACT-02`, `ACT-03`
- **锚点**：同会话 `6c9cc533` v3 升格 L0/L1 时（第 338–352 步），独立只读核验首轮因 L0 达 3,549 字（仅超 3,500 硬限 49 字）判 `FAIL`，二次压缩后 6/6 `PASS`；但 L1 禁实现细节叠加有损压缩且核验仅查静态格式，致此前已确认的暖纸编辑部母体、陶土/鼠尾草大地色与首屏 Hero 在落地时被亮色 Tailwind 截图静默覆盖 @ `brain/6c9cc533-fa39-4758-a0f3-d84a9d151b6b/.system_generated/logs/transcript.jsonl`（语境：2026-12-04 深化期 L0/L1 升格与跨轮迭代实测）
- **反例/边界**：放松字数若不设硬上限会重新滑向 `EV-01` 单行膨胀与 `EV-03` 上下文退化；须保留硬上限（4,000 字）与单条 ≤150 字可读性红线，并将防回归锚定在只读 `GC` 高层母体特征而非把色号/代码塞回 L1。
- **基座建议**：`[契合三检：语境符W（深化期多轮修订防漂移） / 代价不撞Non-Goals（纯 Markdown 核验口径升级） / 粒度直接遵循]` -> 修订 L0 `INV-04`/`INV-05` 与 `context-contract` L1：L0/L1 改为 3,500 软提醒 / 4,000 硬拦截；已确认母体不可退让特征入只读 `GC`；独立只读核验首列 **P0 跨轮非回归语义审**。（落地锚点：L0 `INV-04`/`INV-05`、`context-contract` L1）

#### `EV-09` | 证伪 | **L1**（本地实测） | 有效·已吸纳 | 2026-12-13 | 关联：`W`, `IF-03`, `IF-04`, `IF-05`, `INV-05`, `ACT-03`, `ACT-04`, `ACT-REQ-03`, `ACT-SKL-01`, `ACT-SKL-03`
- **锚点**：`collaborative-thinking` 深化期实测（`thread 0bba1731`）暴露 4 处失效：① `context-contract` L1 定 `3–5 条 GC` 但 `deepening-guide.md:71` 漏传数量约束；② `domain-evidence/SKILL.md:48` 固定三检标签被原样照抄 6 次且 `IF` 写成业务路由；③ `INV-04` 在 L1 无任何 `ACT` 承接、`EV-06` 索引漏标 L0 `W`；④ 主代理自拟审查提纲致 3 轮只读审查继承盲区并将局部通过报为全面通过 @ `idea-domain-grounding-bundle/runtime/references/deepening-guide.md:71`、`domain-evidence/skill/domain-evidence/SKILL.md:48` 与 `thread 0bba1731`（语境：2026-12-12 跨模型 GPT 消费本套件深化期规范实测）
- **反例/边界**：纯 Markdown 硬化无法像静态脚本那样 100% 杜绝机械项漏检，但贸然引入校验脚本与多份平行参考文件会突破 `Non-Goals`/`INV-06` 并制造双真相源漂移（见 `EV-02`/`EV-03`）；需先以四维独立核验与模板防照抄闭环验证，留待后续再评脚本。
- **基座建议**：`[契合三检：语境=跨模型消费纯 Markdown 规范易生占位照抄与审查共谋，符W / 代价=零新增脚本与平行参考文件，不撞Non-Goals与底线 / 粒度=直接将四维独立、覆盖链与防照抄槽位写入现有基座与模板]` -> 升级 `INV-05`/`ACT-03` 为四维独立核验（增“验收范围独立”直读规范基线 + 分维验收单含 `UNVERIFIED`）；补 `INV→ACT/待承接→GC` 与 `EV` 双向覆盖链；`ACT-SKL-03` 增 `dev→runtime` 硬参数回对；改模板占位符为 `<具体判断>` 防照抄。（已落地：L0 `W`/`IF-03`/`IF-04`/`INV-05`、3 份 L1、`deepening-guide.md`、`SKILL.md`、`domain-evidence/SKILL.md` 及依 `DEC-04` 落地 `runtime/scripts/validate_grounding.py`）

#### `EV-10` | 证伪 | **L1**（真实实测） | 有效·已吸纳 | 2026-12-13 | 关联：`IF-05`, `INV-04`, `ACT-REQ-01`
- **锚点**：`collaborative-thinking` 实战（线程 `9e258cf2`）在交付载体（纯 Skill 对话流 vs 独立 UI）未定、关键宿主假设（`PEND-03` 跨提供方隔离）未实测前即升格 3 份 L1，且 4 轮深化实验均围绕 160 字 `x²=x` 合成微实验、对同类开源项目搜索 0 次，导致交互 L1 写出纯 Skill 无法承载的 Web 控件且防回归治理压制跨领域升维 @ `collaborative-thinking/grounding/` 及 `thread 9e258cf2`（语境：2026-12-12 GPT 消费本套件探索期设想升格深化期实测）
- **反例/边界**：对交付载体清晰、核心机制成熟的工程工具项目，`TRG-01..03` 正常触发升格仍有效；问题在于将探索期未定载体/未过真实 Spike 的设想过早锁入 L0/L1 防回归治理，并允许裸跑合成微实验替代同类项目先验扫描。
- **基座建议**：`[契合三检：语境=前沿/创意探索期设想易被深化期防回归治理早锁且滑向合成玩具实验，符W / 代价=仅增升格前置闸门与取证双轨约束，零新增文件不撞Non-Goals / 粒度=直接合入L0 INV-04、requirements-cia L1与运行态SKILL/deepening-guide]` -> 为 L0/L1 升格补入前置闸门（先对齐交付载体并过关键宿主/机制最小真实 Spike，探索期优先 `Spike-First`）；同步 `IF-05` 双轨取证（② `W→S` 先外后内项目+研究双源，禁合成微实验充通用 `L1 证实`）。（已落地：L0 `INV-04`、`requirements-cia` L1、`runtime/SKILL.md`、`runtime/references/deepening-guide.md`）

#### `EV-11` | 证伪 | **L1**（本地实测） | 有效·已吸纳 | 2026-12-13 | 关联：`INV-01`, `INV-02`, `ACT-REQ-04`
- **锚点**：`domain-shard-grounding` 开发与收编实战（线程 `d5edc506`，33 条消息）中，聊天框内的提问、改前 `T-09` 门控与交付战报直接堆砌 AI 内部术语编号（`IF-05`/`GC-REQ-05`/`ACT-REQ-04`/`5槽直吸`），致用户看不懂只能揣测意图做单字回复（`确认`/`A`/`B`/`1`），并在多选（M1/M2）仅回 `确认` 时被模型默认代选闭环，直至完工后用户反馈“不知如何协作与产出何物”；切回大白话+具体场景后用户当即理解并抓出核心架构重叠问题 @ `thread d5edc506`（语境：会话内一次性本地记录、不可跨机自动复核；2026-12-13 本套件自举演化与人类用户对话门控实测）
- **反例/边界**：本证伪仅针对**面向人类的聊天对话层**（提问、草案、改前确认与完工交付）；落盘 `.md` 基座与证据账本仍须维持高压缩 AI 优先编号结构，绝不可把受管文档写成大白话长文（否则回归 `EV-01`/`EV-03` 上下文膨胀）。
- **基座建议**：`[契合三检：语境=通用大模型在人类门控节点易泄漏内部规范黑话致守门失真，符W / 代价=仅加对话层双语隔离、模糊答复拦截与首段白话验货单，零新增文件不撞Non-Goals / 粒度=直接合入L0 INV-01/INV-02、requirements-cia L1及运行态SKILL/deepening-guide并联动domain-shard-grounding]` -> 建立「人机双语隔离」硬规：对话层说人话（编号仅括号索引）、多选遇模糊答复禁代拍板、自动闭环交付首段先给 3–5 句纯白话验货单。（已落地：L0 `INV-01`/`INV-02`、`requirements-cia` L1、`runtime/SKILL.md`、`runtime/references/deepening-guide.md`）

#### `EV-12` | 证伪 | **L1**（本地实测） | 有效·已吸纳 | 2026-12-14 | 关联：`IF-05`, `INV-04`, `INV-07`, `ACT-REQ-01`, `ACT-REQ-04`, `ACT-SKL-01`
- **锚点**：2026-12-14 在分支 `feat/dual-layer-organic-evolution` 对五件套全仓检索与脚本实测证实：① `problem-to-idea`/`domain-evidence`/`dev-continuity` 与拓扑图对 `domain-shard-grounding` 零提及（单向孤岛），且全套缺正式换轨清场通道；② 按 `validate_grounding.py` 全字符尺，原 `idea-domain-grounding/SKILL.md` 5,966 字（余34字）、`deepening-guide.md` 5,975 字（余25字）、`domain-evidence/SKILL.md` 7,256 字、`dev-continuity/SKILL.md` 9,995 字已逼近或超出 6,000 硬限 @ `suite-evolution/suite-organic-evolution-evidence.md`（语境：2026-12-14 `main` @ `cfd426a` 全仓实测）
- **反例/边界**：全套下沉长模板至 `references/templates.md` 会在原单文件 Skill 增加 1 份一层直链参考文件，纯手贴聊天窗宿主须按需附模板；换轨新分支清场需守短周期垂直切片合并防长寿分支。
- **基座建议**：`[契合三检：语境=直击五件套探索早锁、换轨缝合怪与主文件超限痛点，符W / 代价=全套统一双文件与模板下沉一层直链，守单装独立与零三方依赖不撞Non-Goals / 粒度=同步升级 L0 IF-05/INV-04/INV-07、3份 L1、5个运行态 Skill 与 validate_grounding.py --suite-root]` -> 按 `DEC-07` 落地全套 v2.0 升级并经静态脚本+独立语义核验。（已落地：L0、3 份 L1、5 模块运行态与 `validate_grounding.py`）

#### `EV-13` | 证伪 | **L1**（本地实测） | 有效·已吸纳 | 2026-12-14 | 关联：`IF-05`, `INV-01`, `INV-02`, `INV-04`, `INV-07`, `ACT-REQ-01`, `ACT-REQ-04`, `ACT-SKL-01`
- **锚点**：2026-12-14 对 `main` @ `f276f5c` 全套 10 份运行态实测证伪“补齐防守红线+换轨即成主动专业合作者”假设：① 5 份主文件含 96 处常见负向禁令词、全套 6 份重复换轨拷贝，致 `dev-continuity/SKILL.md` 5,647 字（仅余 353 字）、`domain-evidence/SKILL.md` 最长单行 532 字；② 5 份 `description` 全排日常编码形成 80% 施工期无 Skill 驻留真空；③ `problem-to-idea/SKILL.md:53` 将全部放弃方向硬映射进 `*-truth.md Non-Goals` 混同永久底线与阶段暂不做 @ `suite-evolution/suite-organic-evolution-evidence.md`（`EV-07`；语境：2026-12-14 `main` @ `f276f5c` 本地实测）
- **反例/边界**：废除机械提问配额与内政请示绝不可松动 `EV-07`/`EV-11` 的价值/品味微标本与模糊“确认”禁代拍红线；新增可选 `AGENTS.md` 常驻壳须严控 ≤25 行/800 字防撞 `EV-03`。
- **基座建议**：`[契合三检：语境=直击主文件预算紧绷、审批疲劳与执行期真空，符W / 代价=低频换轨与双分区下沉一层直链 references/ 并增可选 ≤25 行常驻壳，不增第 6 Skill 不撞 Non-Goals / 粒度=按 DEC-08 升级 L0/L1、5 模块运行态、脚本与开发态 evals]` -> 按 `DEC-08` 落地 v3.0 升级并过静态脚本+独立 P0 非回归+真实宿主 E2E 盲测。（已落地：L0、L1、5 模块运行态）

#### `EV-14` | 证伪 | **L1**（本地长程实战） | 有效·已吸纳 | 2026-12-15 | 关联：`IF-05`, `INV-02`, `INV-04`, `INV-07`, `ACT-REQ-01`, `ACT-REQ-04`, `ACT-SKL-01`, `ACT-SKL-03`
- **锚点**：`dev-board` 单线程长程实战（线程 `98bb78f9`，15 轮 / 265 活动项）证伪“仅靠 2 败报错复盘 + 8 行常驻壳 + `[探索暂定]` 无期限免税即可防长对话漂移”：① Run 5→7 触发 Compaction 丢失上游 5 个 `SKILL.md` 且跨目录调用 `validate_grounding.py` 两次 `Permission denied`；② `dev-board-route.md` 长期悬空 `[探索暂定]` 而 `HANDOFF.md` 自标 `[稳态演进]`，连改 4 轮架构未 `git init` 且绕过 L0/L1 与 `EVOLUTION`；③ Run 7–13 每轮 E2E 全绿却把 5 份基座双写进 320+ 行 `BOARD.json`，Run 12 面对架构级批评仍把“保旧加第 5 页签”标推荐 @ `suite-evolution/suite-organic-evolution-evidence.md`（`EV-11`；语境：2026-12-15 超长对话 Compaction 与渐进式功能叠加实测）
- **反例/边界**：补丁须严守 `AGENTS.md ≤25 行/800 字` 与主文件预算，绝不可因防漂移恢复机械提问配额或早锁探索期。
- **基座建议**：`[契合三检：语境=直击超长对话 Compaction、探索暂定悬空与全绿叠加漂移，符W / 代价=仅在常驻壳、探索暂定 2 轮结算闸、反保旧累加诱导、单源禁双写与脚本 --handoff-md 做微创加固，不增 Skill 不撞 Non-Goals / 粒度=按 DEC-09 同步 L0/L1、运行态、脚本与 Task 5]` -> 按 `DEC-09` 落地 v3.0.2 加固并过静态脚本+四维独立核验+Task 5 盲测。（已落地：L0/L1、运行态与脚本）

#### `EV-15` | 证伪 | **L1**（本地换轨体检） | 有效·已吸纳 | 2026-12-16 | 关联：`IF-05`, `INV-02`, `INV-04`, `ACT-REQ-01`, `ACT-REQ-04`
- **锚点**：`dev-board` 换轨体检（线程 `57f12b5e`）暴露 4 项语义空窗：① 领域调研证据 `EV-xx` 被直接映射为首页“项目已证明能力”，混同技术前提与交付验收；② `HANDOFF.md` 单行验证栏缺 `@ <short_sha>` 提交新鲜度锚点，诱发另造套件外状态文件；③ 外部/旧窗生造词（“已证明能力”）未经转译直接跨窗写进 `truth.md` 致用户困惑；④ 深化期 L1 按前后端技术层硬切致核心状态模型悬空 @ `suite-evolution/suite-organic-evolution-evidence.md`（`EV-12`；语境：会话内一次性本地记录、不可跨机自动复核；2026-12-16 真实项目换轨差距分析复盘）
- **反例/边界**：禁借补全交付验收新增 `STATUS.md`/`CAP-xx` 等常驻文件或新编号，须严守 `HANDOFF.md ≤80 行` 与主文件预算红线。
- **基座建议**：`[契合三检：语境=直击两类证据混同、新鲜度缺口、L1技术硬切与生造词传染，符W / 代价=零新增文件，仅在现有文件精准落点并等量置换，不撞 Non-Goals / 粒度=按 DEC-10 同步 L0/L1、domain-evidence、dev-continuity、deepening-guide 与 SKILL.md]` -> 按 `DEC-10` 落地 v3.0.3 微修并过脚本+四维独立核验。（已落地：L0/L1、运行态与 evals）

#### `EV-16` | 证伪 | **L1**（本地源码与实战复盘） | 有效·已吸纳 | 2026-12-16 | 关联：`IF-05`, `INV-02`, `INV-03`, `INV-04`, `ACT-REQ-01`, `ACT-REQ-02`, `ACT-REQ-04`
- **锚点**：复核本仓 `v3.0.3`（`fee4c5a`）运行态源码并结合 `EV-14`/`EV-15` 实战架构复盘核实：① `SKILL.md:34-35,51` 把“首期最简切片”排在“候选领域”之前且早期笼统写“核心依赖默认 1–2 个”，未分离“领域全景识别宽度”与“本轮深入/实施宽度”；② `SKILL.md:47` 强推“首切片直推+达标即停”，未隔离可抛弃探针实验与正式架构、未明示设计结论可作合法首步且缺切片回流整体检查 @ `suite-evolution/suite-organic-evolution-evidence.md`（`EV-13`，`@ fee4c5a`；语境：2026-12-16 本仓源码直读 + 跨线程架构复盘）
- **反例/边界**：源码结构与规则缺口为本地 `L1` 直核；多域起盘早锚因果机制属架构复盘推演，待 `Task 6`/`R-08` 跨模型实测补验。绝不可彻底取消最小切片或退回全领域深度建模后再动工的瀑布模式（`EV-07`/`EV-10` 已证伪）；小工具与成熟模型局部修改仍直推最小切片。
- **基座建议**：`[契合三检：语境=直击多域项目早期设计锚定根因，符W / 代价=零新增文件，经阶段一顺序重排与等量置换守预算不撞 Non-Goals / 粒度=按 DEC-11 同步 L0/L1、运行态、常驻壳与双向评测 Task 6/R-08]` -> 按 `DEC-11` 落地 v3.1 并过脚本与四维独立核验。（已落地：L0/L1、运行态与 evals）

> **底线重申**: 禁止以搜索综述冒充 `L1`、禁止将循环转述算独立印证、禁止把不可达误判为 `证伪`、禁止保留已失效旧卡正文造成模型串扰（推翻必压为 1 行墓碑），禁止越界修改基座正文。
