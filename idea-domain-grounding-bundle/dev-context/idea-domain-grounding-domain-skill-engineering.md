# Agent Skill 工程与评估 - L1 领域深化子文档

> **挂载与门控**: 仅在编写、瘦身重构或评审 `idea-domain-grounding` 技能本体（`SKILL.md`、`references/templates.md` 与 `references/deepening-guide.md`）、触发 `description` 与评估集时与 L0 同挂。改前无豁免输 `T-09`；改后由独立只读核验方（直读 `dev-context` + 改后运行态 + `diff`）逐条核验。

## 1. 关联锁定契约

- **引用并锁定**：`IF-04`、`IF-05`、`INV-01`–`INV-07` 及 L0 恒定 `R`（瘦身或拆分不得弱化两阶段门控、多方案取舍、早期零流程税、双维预算、只读块、同套件协作或四维写/查分离）。
- **外部证据与边界**：见 [idea-domain-grounding-evidence.md](./idea-domain-grounding-evidence.md)（`EV-02` 官方预算与相对路径、`EV-03` 低常驻密度、`EV-09` 参数漏传与防照抄、`EV-12`–`EV-14` 预算实测、低频下沉、常驻壳加固与 `--handoff-md` 校验）。本 L1 仅约束本技能维护，禁混入用户项目模板。

## 2. 采用的专业机制与落地判据

| 专业机制（归属领域） | 对抗的失效模式 | 本项目落地形态与判定标准 |
| :--- | :--- | :--- |
| **双维上下文经济学与删除测试**（Agent Skill 工程；`EV-02`/`EV-03`） | 跨节重复、单行长墙与常驻规则过密引发衰减 | `SKILL.md` 严守 ≤500 行且 <5,000 tokens（中文 ≤6,000 字），`deepening-guide.md` 守软预算（≤160 行且 ≤6,000 字符、单条尽量 ≤180 字）；每条规则权威节写全一次，自检压 1 行，关键红线附因果说明 |
| **三档自由度与防照抄模板**（Agent Skill 工程；`EV-09`） | 轻量模型误松红线、强模型受束缚，或把固定模板标签原样照抄 | 显式标低/中/高三档自由度；所有可变填槽必须用 `<具体内容>` 尖括号并附 1 句防照抄底线，严禁用看似完整的字面标签充当填槽示例 |
| **双向触发与同套件互斥**（Agent Skill 工程；`EV-02`） | 口语漏触发、近似负例误触发与同套件抢触发 | 保留 `name`；`description`（≤1,024 字符、第三人称）兼顾口语正向与近似负例排除（排除纯痛点/伪清晰→`problem-to-idea`、纯编码风格规范/全仓 `AGENTS.md` 综述、定稿整理） |
| **一层直链渐进披露与低频下沉**（`EV-02`/`EV-12`/`EV-13`） | 长模板与低频流程撑爆主文件或单行长墙 | 五件套主 `SKILL.md` 常驻核心规则与态势自检（≤6,000 字，消除超长单行墙）；长模板、低频换轨协议（`pivot-protocol.md`）与深化细则外置各自一层直链 `references/`（≤160 行/6,000 字），确定性校验外置零依赖 `validate_grounding.py`；跨技能按名软引；`dev-context/` 不入运行态 |
| **全套脚本预检 + 语义与 E2E 评估**（`EV-09`/`EV-12`–`EV-14`） | 盲目瘦身回归、状态矛盾或只测格式 | 重构后跑 `validate_grounding.py --suite-root`（及可选 `--agents-md`/`--handoff-md`）查预算/单行墙/互斥/状态一致，再交独立只读审 P0 非回归，并跑 `evals/` 触发与行为对照 |

## 3. 精简动作契约

- **`ACT-SKL-01` 双维瘦身、低频下沉与防照抄（承接 `INV-07`；依据 `EV-12`–`EV-14`）**：前置 `已输 T-09（含只读块同步检查）且未越界`
  - 后置：`主 SKILL.md ≤500 行/≤6,000 字（无长墙），references/ 一层直链 ≤160 行/≤6,000 字，模板常驻壳 ≤25 行/≤800 字，validate_grounding.py 零依赖支 --suite-root/--handoff-md；跨技能软引具单装降级；可变槽用 <填槽>，契约零丢失`。
  - 禁令：`禁删模板声明、禁引入脚本三方依赖、禁多层嵌套或 ../ 父路径、禁固定字面标签充填槽、禁开发态与 evals/ 混入 runtime/`。
- **`ACT-SKL-02` 触发描述双向校准**：前置 `调整 description 或新增触发边界`
  - 后置：`保留 name 不变，≤1,024 字符，覆盖口语正向并排除近似负例与同套件互斥边界` | 禁令：`禁改 name、禁用明显无关简单负例替代近似负例`。
- **`ACT-SKL-03` 脚本预检与语义独立评估（依据 `EV-09`, `EV-14`）**：前置 `修改轮完；先跑 validate_grounding.py --skill-root/--suite-root（含 --agents-md/--handoff-md），再交独立只读方直读 dev-context + 运行态 + diff`
  - 后置：`输出脚本硬参数回对与行数/字数报告、≥2–3 正向（含口语/对抗）与 ≥2 近似负例 PASS/FAIL 及语义非回归结论（未测标 UNVERIFIED）`。
  - 禁令：`禁同轮自判、禁仅凭脚本 PASS 省略语义审、禁无基线对照或漏回对 dev-context 硬参数即宣称无损`。

## 4. 只读契约与边界正反例

```yaml
# [READ-ONLY CONTRACT BLOCK] 常规优化禁止擅自删改本区块，变更须经显式 diff 门控确认
slice_meta:
  active_core_domains: ["Agent Skill 工程"]
  locked_refs: ["IF-04", "IF-05", "INV-01", "INV-02", "INV-03", "INV-04", "INV-05", "INV-06", "INV-07"]
golden_cases:
  - id: GC-SKL-01
    input: "重构 SKILL.md 与 deepening-guide.md 模板并做瘦身"
    expected: "先输 T-09，主文件与 references/ 守双维预算且一层直链，保留全部下游模板声明与单装取证降级底线，可变槽用 <填槽> 防照抄，dev-context 硬参数（含 GC 3–5 条）无损传入运行态"
    forbidden: "借瘦身删模板声明或漏传硬参数、用固定字面标签充填槽诱发照抄、建多层引用或硬编码 ../ 父路径导致单装断链"
  - id: GC-SKL-02
    input: "优化五件套 description 提升触发精度"
    expected: "保留 name 不变、≤1,024 字符，涵盖口语正向并明示五件套互斥负边界（排除模糊痛点/伪清晰→problem-to-idea、未拍板缝合怪破锚/多域冲撞→domain-shard-grounding、一手查证→domain-evidence、Git 演进清场→dev-continuity 与纯编码风格规范/全仓 AGENTS.md 综述）"
    forbidden: "修改 name、在 ≥3 份 description 塞泛化态势词引发抢触发，或仅用无关简单负例测试"
  - id: GC-SKL-03
    input: "完成 SKILL.md 与 references/ 修订后准备验收发布"
    expected: "交独立只读核验方（直读 dev-context 与改后运行态，剥离历史）跑通口语正向、对抗越界与 ≥2 条近似负例，附行数/字数对照与 dev→runtime 硬参数逐项回对结果"
    forbidden: "同轮自判无损通过、跳过近似负例与字数校验，或未对照 dev-context 回对硬参数即放行"
  - id: GC-SKL-04
    input: "沉淀 Skill 工程标准或打包分发 runtime/"
    expected: "仅写入本 L1 不污染用户项目模板；runtime/ 含 SKILL.md、references/templates.md、references/deepening-guide.md 与零依赖 scripts/validate_grounding.py，README 警示禁导入 dev-context/"
    forbidden: "将 Skill 规范塞进用户基座模板、遗漏 templates.md、给脚本加第三方依赖，或把 dev-context/ L0/L1 混入运行态"
```
