# Agent Skill 工程与评估 - L1 领域深化子文档

> **挂载与门控**: 仅在编写、瘦身重构或评审 `idea-domain-grounding` 技能本体（`SKILL.md` 与 `references/deepening-guide.md`）、触发 `description` 与评估集时，与 `idea-domain-grounding-map.md` 一同挂载（单次仅挂 1 份主 L1）。改前无豁免输出 1–3 行微声明（`T-09`）；改后由独立只读核验方（输入 `L0 + 修订后完整 L1 + diff`）逐条核验。

## 1. 关联锁定契约

- **引用并锁定**：`IF-04`、`IF-05`、`INV-01`–`INV-07` 及 L0 恒定 `R`（瘦身或渐进拆分不得弱化两阶段门控、多方案取舍、早期零流程税、双维预算、L1 只读块、同套件协作或写/查分离）。
- **外部证据与边界**：详见同目录 [idea-domain-grounding-evidence.md](./idea-domain-grounding-evidence.md)（`EV-02` 官方双预算与根目录相对路径、`EV-03` 低常驻密度）。本 L1 仅约束本技能自身维护，严禁混入用户项目模板。

## 2. 采用的专业机制与落地判据

| 专业机制（归属领域） | 对抗的失效模式 | 本项目落地形态与判定标准 |
| :--- | :--- | :--- |
| **双维上下文经济学与删除测试**（Agent Skill 工程；`EV-02`/`EV-03`） | 跨节重复规则、单行长墙压缩与常驻规则过密引发指令衰减 | `SKILL.md` 严格 ≤500 行且 <5,000 tokens（中文约 ≤6,000 字），`references/deepening-guide.md` 守软预算（≤160 行且 ≤6,000 字符、单条尽量 ≤180 字）；每条规则权威节写全一次，自检压 1 行，关键红线附因果说明 |
| **三档自由度分级**（Agent Skill 工程） | 轻量模型误松硬红线，或强模型被僵化步骤束缚 | 显式标注三档：门控/改前微声明/只读块/写查分离/双维预算为**低自由度**；模板骨架为**中自由度**；领域拆解与降维构思为**高自由度** |
| **双向触发与同套件互斥**（Agent Skill 工程；`EV-02`） | 口语意图漏触发、近似负例误触发与同套件技能抢触发 | 保留 `name` 不变；`description`（1–1,024 字符、第三人称）兼顾口语正向与近似负例排除（排除无大致设想的早期痛点路由至 `problem-to-idea`、纯软件规范/`AGENTS.md`、定稿纯整理） |
| **一层直链渐进式披露与打包隔离**（Agent Skill 工程；`EV-02`） | 早期单文件用户被动承受深化期大段模板成本，或跨 skill 父路径单装断链 | 主 `SKILL.md` 常驻早期单文件主流程与路由触发；深化期 L0/L1 模板、懒剥离与子代理细则外置 `references/deepening-guide.md`（相对技能根一层直链）；跨技能按名调用 `domain-evidence` 并备独立安装降级底线；`runtime/` 含主文件与 `references/`，`dev-context/` 隔离不入运行态 |
| **评估驱动最小闭环与基线对照**（Agent Skill 工程） | 盲目重构/拆分引入隐性回归或无效绕路 | 每次重构经独立只读核验对照基线检查行数/字数变化，并跑通最小评估集（≥2–3 正向含口语/对抗 + ≥2 共享关键词近似负例） |

## 3. 精简动作契约

- **`ACT-SKL-01` 双维瘦身与渐进拆分**：前置 `已输出 T-09 微声明（含只读块同步检查）且未越界` | 后置 `主 SKILL.md 严控 ≤500 行且 <5,000 tokens（中文约 ≤6,000 字），外置 references/deepening-guide.md 一层直链并守 ≤160 行且 ≤6,000 字符软预算，跨技能按名调用具单装降级底线，契约零丢失` | 禁止副作用 `禁删下游模板声明、禁多层嵌套引用、禁硬编码 ../ 跨 skill 父路径、禁开发态混入 runtime/`。
- **`ACT-SKL-02` 触发描述双向校准**：前置 `调整 description 或新增触发边界` | 后置 `保留 name 不变，≤1,024 字符，覆盖口语正向并排除近似负例与同套件互斥边界` | 禁止副作用 `禁改 name、禁用明显无关简单负例替代近似负例`。
- **`ACT-SKL-03` 基线对照独立评估**：前置 `修改轮完成并交独立只读核验方（输入 L0 + 完整 L1 + diff/改后 SKILL.md）` | 后置 `输出正向/对抗/近似负例二元 PASS/FAIL 判定与行数/字数基线对照` | 禁止副作用 `禁同轮自判通过、禁无基线对照宣称瘦身无损`。

## 4. 只读契约与边界正反例

```yaml
# [READ-ONLY CONTRACT BLOCK] 常规优化禁止擅自删改本区块，变更须经显式 diff 门控确认
slice_meta:
  active_core_domains: ["Agent Skill 工程"]
  locked_refs: ["IF-04", "IF-05", "INV-01", "INV-02", "INV-03", "INV-04", "INV-05", "INV-06", "INV-07"]
golden_cases:
  - id: GC-SKL-01
    input: "重构 SKILL.md 并将深化期 L0/L1 模板拆入 references/deepening-guide.md"
    expected: "先输出 T-09，主文件守住双维预算与早期核心流程，references/ 仅一层直链，保留全部下游模板声明与单装取证降级底线"
    forbidden: "借瘦身删下游模板声明、建多层嵌套引用链，或硬编码 ../domain-evidence/SKILL.md 导致单装断链"
  - id: GC-SKL-02
    input: "优化 description 提升触发精度"
    expected: "保留 name 不变、≤1,024 字符，涵盖口语建底座/砍需求说法，明示排除早期纯痛点（problem-to-idea）与纯软件规范（AGENTS.md）"
    forbidden: "修改 name，或仅用'写快排代码'等明显无关负例测试触发边界"
  - id: GC-SKL-03
    input: "完成 SKILL.md 与 references/ 修订后准备验收发布"
    expected: "交独立只读核验方（剥离修改历史）跑通口语正向、对抗越界与 ≥2 条近似负例，并附改前后行数/字数双维对照"
    forbidden: "同轮自判无损通过，或跳过近似负例与字数预算校验"
  - id: GC-SKL-04
    input: "沉淀 Skill 工程标准或打包分发 runtime/"
    expected: "仅写入本 L1 不污染用户项目模板；runtime/ 含 SKILL.md 与 references/deepening-guide.md，README 警示禁导入 dev-context/"
    forbidden: "将 Skill 规范塞进用户基座模板，或把 dev-context/ L0/L1 混入运行态分发包"
```
