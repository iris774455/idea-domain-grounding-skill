# idea-domain-grounding - 工程决策与跨切片挂起账本

> **AI 使用声明**: 同目录按需维护，不入运行态。`DEC`/`PEND` 永不复用；`DEC` 仅记内部权衡，推翻压 `[Superseded by DEC-yy]` 墓碑；与现行代码冲突禁盲按过期决策强改代码，须停手上报；单切片改完可顺手追加/核销 `PEND-xx`，切目标切片由 `T-09` 认领。

## 1. 工程权衡决策（DEC-xx）

| ID | 选定方案 | 明确否决方案 | 核心原因 | 重审条件 / 状态 |
| :--- | :--- | :--- | :--- | :--- |
| `DEC-01` | L0/L1 字数预算改为 **3,500 软提醒 / 4,000 硬拦截**，独立只读核验增设 **P0 跨轮非回归语义审**，已确认母体特征入只读 `GC` | 继续死守 3,500 硬截断或彻底取消字数上限 | 避免为抠几十个字强行有损压缩并放行静默审美回归（`EV-08`），同时以 4,000 硬上限守住 `EV-01`/`EV-03` 注意力纪律 | 若后续 L0/L1 频繁逼近 4,000 字且发生漏读时重审 / 有效 |
| `DEC-02` | 阶段一增设伪清晰拦截、价值维度反查、体验题 3–5 行微标本、纯品味去 `(推荐)`、Spike-First 可选分流与反经验魔法数字红线 | 保持纯抽象选项 + 全题标 `(推荐)`，或强制所有项目一律先做原型 | 解决高主观体验/表达类项目“文档盖章、成品退货”痛点（`EV-07`），同时保持客观协议/算法类项目零额外流程税 | 若微标本导致阶段一普遍超两屏造成阅读疲劳时重审 / 有效 |
| `DEC-03` | `[Superseded by DEC-04]` 原定纯 Markdown 兜底全部核验，实测大模型肉眼查字数/索引耗时且易漏，改为“零依赖单脚本 + 只读模型语义审” | — | — | `[Superseded by DEC-04]` |
| `DEC-04` | 确定性机械检查交单文件零依赖 Python 脚本 `runtime/scripts/validate_grounding.py`（兼支 `--skill-root`）；独立只读模型仅专攻 P0 跨轮非回归与语义质量审；无 Python 自动降级纯 Markdown | 全交大模型肉眼核查机械项，或引入重型 CI / PyYAML / 多份平行 `references/` 与回归测试框架 | 砍掉 ~70% 模型机械审查负担并达确定性 0 漏检，同时符合 `EV-02` 官方 `scripts/` 规范且保持零外部依赖与单装可用 | 若脚本维护成本超过收益或与规范频繁脱节时重审 / 有效 |
| `DEC-05` | 复杂 ≥3 异质硬域设想按名外挂同套件 `domain-shard-grounding` 执行 1-Hop 只读并行冲撞，阶段一直吸 5 槽拍板结果禁重问（支持单装降级回退单代理） | 放开早期无约束多角色辩论，或将其做成与阶段一重复盘问的串行必经关 | 经自举与非软件实战验证按域隔离冲撞可补足单窗多域盲区，同时按名外挂与 5 槽直吸守住主套件早期零流程税与单装可用性 | 若外挂触发率过低或引发误触增税时重审 / 有效 |
| `DEC-06` | 推行「人机双语隔离」：落盘 `.md` 保 AI 优先压缩编号；聊天层提问/改前确认/交付首段说人话（编号仅括号索引）、多选模糊答复禁代拍板、完工首段先给 3–5 句白话验货单 | 把落盘 `.md` 也写成大白话长文，或放任聊天层直抛内部编号黑话 | 解决 `EV-11` 暴露的“人类看不懂只能猜题盖章、闭环后不踏实”痛点，同时守住 `EV-01`/`EV-03` 落盘高信噪比预算 | 若白话验货单致对话明显冗长影响专家效率时重审 / 有效 |
| `DEC-07` | v2.0 有机生长升级（`1B+2A+3B+4B` + 收口 B + 重生与退场闭环）：早期拆 `*-truth.md`+二态 `*-route.md`，深化期自动收编入 L0/L1 防双写；换轨一键退轻态+抽黑盒标尺+新分支清场+重搜续编 `EV`+跑切片过同尺裁决（不如旧方案走三因退场：补边界/弃分支记 `NR-xx` 回主干/局部嫁接 L2），再中 `TRG` 才重长 L1/L2；三档非对称冲撞；5 主 `SKILL.md` 全瘦身 ≤6,000 字外置 `references/templates.md` 与 `--suite-root` 校验 | 深化期留存 `*-route.md` 双写、换轨当下硬写新 L1/L2、沉没成本强合较差新分支、新建重型总参谋层或工作区新旧代码双区共存 | 根治探索早锁、换轨缝合怪与“新方案不如磨稳旧方案”的经典重写陷阱，同时消除深化期双写并将全部主文件压回 6,000 字内（`EV-12`） | 若早期双文件升格/回退映射增加认知成本或新分支周期过长时重审 / 有效 |
| `DEC-08` | v3.0.1 主动合作者升级（`1A+2A+3A`）：保持五件套不增新 Skill；低频换轨拆入 `dev-continuity/references/pivot-protocol.md`、专业定制入 `templates.md` 腾出预算并消除 >240 字正文长行墙；建基/初始化可选注入带起止标记的 ≤25 行/800 字项目 `AGENTS.md` 常驻壳破执行真空；废固定提问配额按三层授权（分析/工作区/外部影响）分权；真值三态解耦（`Hard Non-Goals` / `Deferred` 附重访条件 / 条件 `NR-xx`）；换轨留任特征测试与黄金样本作裁判配 3 条合回门；补探索/故障调研、方案综合 4 锚点、首切片直推、≤8 行目标推进卡（含止损触发）、2 败护脏分层复盘阶梯及开发态 `evals/` 行为对照 | 增设第 6 个通用执行 Skill（触发跳过+抢触发）、继续保留固定提问配额与 6 份重复换轨拷贝、换轨物理全删测试集 | 补齐从“防守型顾问”到“结果负责合作者”的断层，消除审批疲劳与 80% 施工期真空，同时 5 主文件再瘦 16.5%、主文件常见禁令词减 37.5%（`EV-13`） | 若常驻壳遵循率低或跨模型触发冲突时重审 / 有效 |
| `DEC-09` | v3.0.2 抗长程漂移加固（选 `B`）：增 `[探索暂定]` 满 2 轮实质迭代强制结算闸并与 `HANDOFF.md` 运行态对齐；复盘阶梯补第 ③ 信号（测试全绿但连叠模块/字段或主线受疑）；方案对比禁默认把“保旧累加”标推荐；常驻壳 `AGENTS.md`（严控 ≤25 行/≤800 字）补单源禁双写、L1/L2 先基座 diff、结算闸与首轮缺 Git 提醒；`validate_grounding.py` 增可选 `--handoff-md` 状态一致性与 `.git` 检查；`evals/` 增 Task 5 回归盲测 | 维持 `[探索暂定]` 无限期免税、仅靠报错触发复盘，或把常驻壳撑破 800 字硬限 | 根治 `EV-14` 暴露的超长对话 Compaction 规则失忆、全绿渐进缝合怪与业务 JSON 双写架空基座问题，同时严守零三方依赖与篇幅红线 | 若 2 轮结算闸在纯原型探索期触发过早摩擦时重审 / 有效 |
| `DEC-10` | v3.0.3 证据排歧与验收新鲜度微修：硬排歧 `EV-xx`（领域前提）≠ 项目交付验收；`HANDOFF.md` 验证栏约定每条附可观察现象与 `@ <short_sha>`（兼容单行与 2–5 条紧凑清单），入站比对 `sha..HEAD` 标 `[已验]`/`[待复验]`/`[未验]`；深化期 L1 明令按核心问题域/机制切分禁纯技术层硬切；跨窗/外部建议非套件新词须先转译白话或映回原生栏位，禁直接固化进真值基座（本次新增 3 项回归验证由 `evals/e2e-behavioral-tasks.md` 承接，保持 L1 只读 `GC` 块暂不扩容守预算） | 新增 `STATUS.md` / `CAPABILITIES.md` 官方文件或发明 `CAP-xx` 新编号体系 | 根治 `EV-15` 暴露的两类证据本体混同、验证过期盲区与生造黑话传染，同时坚持零新增文件税并守 `HANDOFF ≤80 行` 与主文件 `≤5,000` 字目标线 | 若多阶段大项目在 80 行 `HANDOFF` 内普遍无法容纳 2–5 条核心验收项时重审 / 有效 |

## 2. 跨切片挂起队列（PEND-xx）

| ID | 触发来源 | 待改目标 (L1 / SPEC) | 具体待同步事项 | 状态 |
| :--- | :--- | :--- | :--- | :--- |
| `PEND-01` | `DEC-02` 修订 `requirements-cia` L1 | `runtime/SKILL.md`（经 `skill-engineering` L1） | 以等量瘦身置换同步 P0+P1 新规（伪清晰拦截、价值维反查、微标本/去推荐、Spike-First、反魔法数字），严守 ≤6,000 字 | 已完成 (2026-12-04) |
| `PEND-02` | `DEC-01` 修订 `context-contract` L1 | `runtime/references/deepening-guide.md`（经 `skill-engineering` L1） | 以等量瘦身置换同步 P2 新规（3,500 软/4,000 硬双线、母体特征入 `GC`、P0 跨轮非回归语义审），守 ≤6,000 字软预算 | 已完成 (2026-12-04) |
| `PEND-03` | `DEC-02` 上下游入口联动 | `problem-to-idea/skill/problem-to-idea/SKILL.md` | 入口分流补 1 句：仅有产物外壳 + 高主观体验词而无反例/样板时不算已清晰，留 `problem-to-idea` 做 1 轮反例锚定 | 已完成 (2026-12-04) |
| `PEND-04` | `DEC-03` / `EV-09` | `idea-domain-grounding-domain-context-contract.md` | 升级 `ACT-03` 为四维独立核验（增验收范围独立直读规范基线）与分维验收单（含 `UNVERIFIED`），同步 `GC-CC-03` | 已完成 (2026-12-13) |
| `PEND-05` | `DEC-03` / `EV-09` | `idea-domain-grounding-domain-requirements-cia.md` | 增补 `INV→ACT/待承接→GC` 跨层覆盖链与 `EV` 索引双向覆全检查，同步 `GC-REQ-04` | 已完成 (2026-12-13) |
| `PEND-06` | `DEC-03` / `EV-09` | `idea-domain-grounding-domain-skill-engineering.md`、`runtime/SKILL.md` 及 `runtime/references/deepening-guide.md` | `ACT-SKL-01/03` 增 `dev→runtime` 硬参数回对与 `<填槽>` 防照抄；等量瘦身同步 `SKILL.md`（禁照抄三检）与 `deepening-guide.md`（补 `GC 3–5 条`、`T` 排歧/`IF` 映射槽、覆盖链、四维核验与分维验收单） | 已完成 (2026-12-13) |
| `PEND-07` | `DEC-03` / `EV-09` 跨技能联动 | `domain-evidence/skill/domain-evidence/SKILL.md`（及 `domain-evidence-domain-context.md`） | 修订第 48 行三检模板为显式 `<具体判断>` 填槽并明令禁照抄占位标签 | 已完成 (2026-12-13) |
| `PEND-08` | `DEC-04` 机械/语义核验解耦 | L0、`context-contract`、`skill-engineering`、`deepening-guide.md` 及 `runtime/scripts/validate_grounding.py` | 收窄 `Non-Goals` 允零依赖可选单脚本，落地双模式校验脚本并在文档同步先脚本后语义审与无 Python 降级口径 | 已完成 (2026-12-13) |
| `PEND-09` | `DEC-05` / L0 `IF-05` 扩展 | `idea-domain-grounding-domain-requirements-cia.md` | 等量瘦身同步 `domain-shard-grounding` 按名外挂 1-Hop 冲撞、5 槽直吸与单装降级至机制表、`ACT-REQ-04` 与只读 `GC-REQ-05` | 已完成 (2026-12-13) |
| `PEND-10` | `DEC-05` 同步运行态 | `runtime/SKILL.md` | 等量瘦身同步 `domain-shard-grounding` 按名外挂、`<project-slug>-shard-brief.md` / 同会话 5 槽直吸与单装降级，严守 ≤6,000 字 | 已完成 (2026-12-13) |
| `PEND-11` | `DEC-06` / `EV-11` | `requirements-cia` L1、`runtime/SKILL.md` 及 `runtime/references/deepening-guide.md` | 无损等量瘦身同步人机双语隔离（对话说人话/编号仅括号索引）、多选模糊答复禁代拍与交付首段 3–5 句白话验货单，严守 L1 ≤4,000 / 运行态 ≤6,000 字 | 已完成 (2026-12-13) |
| `PEND-12` | `DEC-06` / `EV-11` 跨技能联动 | `domain-shard-grounding` 基座、证据账本（`EV-07`）与运行态 `SKILL.md` | 同步人机双语隔离、防猜题门控与模板 B 顶部 3–5 句「白话速览」验货块，并对齐 `INV-05` | 已完成 (2026-12-13) |
| `PEND-13` | `DEC-07` / `EV-12` v2.0 全套件升级 | 全部 5 模块运行态/基座、`validate_grounding.py`、`README.md` 与 `plugin.json` | 落地 `1B+2A+3B+4B` 双文件、三档冲撞、新分支换轨与五件套瘦身，全量跑通 `--suite-root`、破旧锚真实宿主 Spike 与独立只读核验 | 已完成 (2026-12-14) |
| `PEND-14` | `DEC-08` / `EV-13` v3.0.1 主动合作者升级 | 全部 5 模块运行态/基座、`pivot-protocol.md`、`validate_grounding.py`、`evals/`、`README.md` 与 `plugin.json` | 落地 `1A+2A+3A` 及 v3.0.1 三项边界精修（三层授权 / 2 败护脏复盘 / 止损触发），过静态全检、独立只读 P0 非回归、20/20 触发回归、双模型盲测（`EV-09`）与双模型 3 会话真实项目长程实测（`EV-10`） | 已完成 (2026-12-14) |
| `PEND-15` | `DEC-09` / `EV-14` v3.0.2 抗长程漂移加固 | `idea-domain-grounding`、`dev-continuity`、`domain-shard-grounding`、`validate_grounding.py`、`evals/`、`README.md` 与 `plugin.json` | 落地探索暂定 2 轮结算闸、全绿叠加/主线受疑复盘、反保旧累加诱导、单源禁双写常驻壳、`--handoff-md` 校验与 Task 5 单模型成对盲测，过脚本全检与独立只读复审 | 已完成 (2026-12-15) |
| `PEND-16` | `DEC-10` / `EV-15` v3.0.3 证据排歧与验收新鲜度微修 | `domain-evidence`、`dev-continuity`、`idea-domain-grounding`、`evals/`、`README.md` 与 `plugin.json` | 落地 `EV≠交付验收` 硬排歧（含主 `SKILL.md` 与常驻壳）、`HANDOFF` 验收带 `@<short_sha>` 判新鲜度、L1 按问题域切分与跨窗术语收敛，过 `--suite-root` 全检与独立只读复审 | 已完成 (2026-12-16) |
