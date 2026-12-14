<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
    <img alt="AI Engineering Skill Suite editorial hero banner" src="./assets/hero-light.svg" width="880">
  </picture>
</p>

将 AI 辅助研发最易失控的五个断档——**问题不清、方案早锁/落地断层、跨界/破锚盲区、轻信二手/不主动探路、换窗失忆/补丁死循环**——拆为五个可单用、可双向协同的轻量纯 Markdown Skill（v3.0.1 先做减法下沉低频协议至一层直链 `references/`，5 份主 `SKILL.md` 合计较 v2.0 再瘦 **16.5%**、全部压至 **3,003–4,816 字**、常见负向禁令词减少 **37.5%**）。v3.0 在 v2.0 双层基座（`*-truth.md` + `*-route.md`）与三档非对称冲撞基础上，进一步补齐**极薄项目常驻壳（可选 ≤25 行/800 字 `AGENTS.md` 受管块，破解 80% 日常施工期无 Skill 载入真空）**、**三层授权与按可逆性分层的人机决策边界（分析/工作区/外部影响分权，废除机械提问配额与内政审批）**、**探索+方案+验证+故障四类调研**、**方案综合 4 锚点与最小切片达标即停**、**2 败硬信号触发护脏分层复盘阶梯**、**≤8 行目标推进卡（含止损触发）**以及**留任测试样本作黑盒裁判的换轨 3 守门协议**，把套件从“防守型顾问”升级为“以交付可用成果为导向的主动专业伙伴”。需求极明确的一次性小脚本、已知单行小修或重型企业 PLM 审批**无需使用**。

---

## 受管项目的文件与 Git 实态治理拓扑

> 下图展示工程经本套件治理后的**单一项目本体平面**（所有节点均为该项目的受管文件或代码/硬件真值，箭头语义统一为真实读写与约束依赖；v2.0 在早期阶段将基座切分为稳固真值 `*-truth.md` + 可整块替换的二态路线卡 `*-route.md`，升格深化期自动收编进 `L0/L1` 消除双写，换轨时一键退回双文件轻态走新分支受控实验与同尺裁决，并全周期按需挂载 `domain-shard-grounding` 三档冲撞）。

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/suite-topology-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/suite-topology-light.svg">
    <img alt="Governed project single-plane file and Git dependency topology" src="./assets/suite-topology-light.svg" width="960">
  </picture>
</p>

<details>

<summary><strong>按场景查看预高亮子视角（GitHub 页内原生展开）</strong></summary>

#### 1. 构思与领域建基（`problem-brief` → `*-truth`/`*-route` 或 `L0`/`L1` → `specs`）

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/suite-topology-ideation-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/suite-topology-ideation-light.svg">
    <img alt="Ideation and domain grounding highlighted sub-view" src="./assets/suite-topology-ideation-light.svg" width="920">
  </picture>
</p>

#### 2. L1 取证与反转熔断（`*-evidence.md` → `*-truth`/`L0` / `specs` / `decisions`）

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/suite-topology-evidence-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/suite-topology-evidence-light.svg">
    <img alt="L1 evidence verification and circuit-breaker highlighted sub-view" src="./assets/suite-topology-evidence-light.svg" width="920">
  </picture>
</p>

#### 3. 换窗冷启动与 L0–L4 演进（`L0`/`L1`/`*-route` → `连续性三账本` → `Git HEAD` / 换轨新分支）

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/suite-topology-iteration-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/suite-topology-iteration-light.svg">
    <img alt="Cold start and L0-L4 evolution highlighted sub-view" src="./assets/suite-topology-iteration-light.svg" width="920">
  </picture>
</p>

</details>

---

## 核心机制与实证基线（v3.0 主动合作者升级）

**1. 双层三态基座、方案综合与决策权限分层（`idea-domain-grounding` × `problem-to-idea`）**——用反事实试金石彻底解耦永久真值与阶段路线，并用**可逆性分层**消除审批疲劳：
- **三态轻解耦（AI 自主维护）**：`*-truth.md` 仅留恒定目标 `R`、规律 `W`、永久底线（`Hard Non-Goals`）、排歧词与带失效条件的 `Conditional NR-xx`；`*-route.md` 载**方案综合 4 锚点**（成果形态与用法 / 核心工作原理 / 首期最简切片与最大风险 / 真实样本验收条件）、二态标签（`探索暂定` / `已锁定`）及**本阶段暂不做（`Deferred` 附重访条件）**——不再把暂时放弃的方向锁死成永久红线。过三闸升格深化期自动收编入 `L0/L1` 消除双写。
- **三层授权与人机决策边界（废除固定提问配额）**：区分**分析授权**（仅调研设计不改码）、**工作区授权**（已授权实施后，改本地代码/跑验证/过三闸收编/低后果局部阈值 `L2` 止损自主推进，交付首段白话告知）与**外部影响/高摩擦人审**（装依赖、删大块代码、改对外契约、合并部署，及永久底线、交付载体、大方向或体验微标本须单独请批，模糊“确认”禁代拍）；高摩擦项清晰时允 **0 提问**直推。
- **可选极薄项目常驻壳（`≤25 行 / ≤800 字`）**：持续开发项目经确认可在项目根 `AGENTS.md` 注入带起止标记的微契约（5 条高杠杆微契约，严禁目录树与编程常识；无 `AGENTS.md` 宿主自动退化为 `*-route.md` 顶置 5 行），填平日常写代码/排障时无 Skill 载入的执行真空。

**2. 四类主动调研与全周期三档非对称冲撞（`domain-evidence` × `domain-shard-grounding`）**：
- **四类调研入口（`domain-evidence`）**：除严谨一手核验（验证性 `W` 必冲 `L1`）与方案桥接（先外后内双源 `W→S`）外，新增**探索性调研**（新域建基前主动扫成熟范式/竞品/行业判准/死胡同，防重造轮子）与**故障性调研**（2 败排障不收敛时定向查根因，对话态速出）。
- **三档非对称冲撞（`domain-shard-grounding`）**：1-Hop 只读隔离、禁横向互聊与自动投票——**招式 A**（跨 ≥3 异质硬域并行排雷）、**招式 B**（1–2 域不可逆高返工 2 路互斥或异构推演）、**招式 C**（连修缝合怪或日常排障 2 败升阶时**仅派 1 个洁净室代理**，剥离旧路线与补丁史，与修补方案中性并置交人终裁）。

**3. 落地切片推进、零摩擦排障阶梯与留任裁判换轨（`dev-continuity`）**：
- **目标驱动轻量推进 + 达标即停**：`HANDOFF.md`（≤80 行）内嵌 **≤8 行阶段目标推进卡**（当前阶段目标 / 完成条件 / 最大风险 & 止损重审触发 / 下一步 P0 最小切片 / 本阶段暂不处理）；工作区授权内先打通最小垂直切片，用真实样本验证**达标即停**（防终止滞后过度重构）。
- **零摩擦排障分层复盘阶梯**：首错 0 表单直修并取运行态证据；**仅由硬信号触发停手复盘——同一问题连 2 次有证据独立修复无改善，或出现改弱测试/跨模块扩散/假设动摇** → 强制停手、先摘记报错与负结果并**仅回滚本轮可明确归属的失败改动（护原有脏文件）** → 经分层复盘定夺继续局部修/查根因/局部重构，或升阶唤起 `domain-shard-grounding` 招式 C / 换轨 / 退回 `problem-to-idea`。
- **L0 换轨（退旧留裁 + 3 条合回守门，详单外置 `dev-continuity/references/pivot-protocol.md`）**：认知去锚 ≠ 物理全删——原干零改动打 `git tag` 切新分支后，物理退场旧核心实现与旧 `*-route`/`L0/L1/L2`，但**跨轨留任特征测试、黄金数据样本与验证脚手架作黑盒裁判**；新分支跑通最小切片后，须过 **3 条合回硬门**（裁判零非预期漂移 / 非快乐路径边界补齐 / 回归通过且旧路退场 + 获合并授权）才合回，不如旧方案按三因退场（补边界 / 弃分支回无损原干记条件 `NR-xx` / 回主干 L2 局部嫁接）。
- **L1–L4 常规归位与多学科双分区**：L1 触真值红线熔断回流；L2 方案/契约级更快照+`EVOLUTION.md`；L3 纯实现/高代价坑按需记 `RUNBOOK.md`；L4 日常微调零文档税。专业项目非 Git 受控项定制（3–6 项冻结入 `RUNBOOK.md` 第 0 节）下沉至 `references/templates.md`，纯软件零展开。

**实测数据（见 `dev-continuity/grounding/dev-continuity-evidence.md`）**：
- 真实跨端项目改造后 `HANDOFF.md` 由 **13.8 KB → 3.8 KB（-71.9%）**；
- `EV-03`（320 次对照运行）：稳态受管文档顶置“代码优先”护栏并配只读 `git` 核对，冲突时遵循代码率由 **4.2% → 91.4%**，测试通过率 **89.4% → 100%**；
- `EV-02`（ETH Zurich）：泛泛的全仓目录概览徒增 **20%+** 推理成本，本套件明令禁止。

**用 `L1` 真实反例驱动自身演进（Dogfooding Evidence）**：本套件自身的每一次规则升级均由实战翻车日志证伪旧约定并沉淀为可溯源 `EV-xx` 证据卡（完整账本见 [`idea-domain-grounding-evidence.md`](idea-domain-grounding-bundle/dev-context/idea-domain-grounding-evidence.md) 与 [`suite-organic-evolution-evidence.md`](suite-evolution/suite-organic-evolution-evidence.md)），而非拍脑袋堆砌提示词。

<details>

<summary><strong>查看 6 次关键真实反例与机制演进（<code>EV-01</code> / <code>EV-04</code> / <code>EV-07</code> / <code>EV-08</code> / <code>EV-12</code> / <code>EV-13</code>）</strong></summary>

| 证据卡 | 实战暴露的失效现象（证伪旧规则） | 催生的硬化机制 |
| :--- | :--- | :--- |
| `EV-01` | 仅限行数上限诱发中文单行硬塞 483 字长墙（古德哈特效应） | 升级为「行数 + 字数」双维注意力预算与单条 `≤150` 字红线 |
| `EV-04` | 新增 `IF-05` 后 3 份 L1 只读块全漏同步，且局部 diff 核验漏检全文退化 | `T-09` 新增只读块同步检查，独立核验改喂 `L0 + 完整 L1 + diff` |
| `EV-07` | 创意/审美类任务在抽象推荐选项下连续盖章，却因漏写作域与硬拍 `≤7 节点` 引发三轮大返工 | 新增伪清晰拦截、感知价值维反查、3–5 行微标本、纯品味去推荐、Spike-First 与反魔法数字红线 |
| `EV-08` | 深化期升格因超 49 字触发有损压缩，纯格式核验全 `PASS` 却静默丢弃既有视觉母体与 Hero | 字数改 `3,500` 软提醒 / `4,000` 硬拦截，母体特征入只读 `GC`，核验首列 **P0 跨轮非回归语义审** |
| `EV-12` | 单层锁死致探索/换轨逼出“缝合怪”，冲撞成孤岛且 2 个主文件超 6,000 字符上限 | 拆 `*-truth.md`+二态 `*-route.md`、三档非对称冲撞、`L0` 新分支清场、五件套主文件全瘦身 ≤6,000 字与 `--suite-root` 全量校验 |
| `EV-13` | 负向禁令高密、6 份重复换轨致 `dev-continuity` 仅余 353 字，且 5 份 `description` 全排日常编码造 80% 施工真空与审批疲劳 | 下沉换轨协议至 `pivot-protocol.md` 再瘦 16.5%、三层授权去配额、可选 ≤25 行 `AGENTS.md` 常驻壳、真值三态、2 败护脏分层复盘阶梯、裁判留任换轨与开发态 `evals/` 行为对照 |

</details>

---

## 最小真实产出示例

上游 `problem-to-idea` 输出 4 槽交接卡后，下游 `idea-domain-grounding` 自动将底线写入 `*-truth.md`、选定方案写入 `*-route.md`，命中平台边界时调用 `domain-evidence` 产出 4 行可溯源证据卡：

```markdown
#### `EV-01` | 证实 | L1 | 有效·已吸纳 | 关联：`INV-01`
- **锚点**："父仓 .gitignore 写入 app/ 并带 -c core.quotePath=false 后双仓隔离洁净" @ 本地实测 (git 2.53.0)
- **反例/边界**：git commit --amend / rebase 会令文档中记录的旧短 SHA 失效，锚点须附轻量 tag
- **基座建议**：[契合三检：语境=本地双仓工作流符W / 代价=零额外工具不撞Non-Goals / 粒度=直接固化为硬红线] -> 转正外部规律型 INV-01 (依据 EV-01)
```

---

## 30 秒安装与运行/开发态隔离

每个技能模块均采用**运行态与开发态同目录隔离**结构，主 `SKILL.md` 全部严控 `≤6,000` 字符、长模板按需外置一层直链 `references/`；安装时按需将下方左侧的运行态目录复制到 AI 工具 Skills 目录（如 `~/.gemini/skills/` 或 `.claude/skills/`；其中 `idea-domain-grounding-bundle/runtime/` 复制后重命名为 `idea-domain-grounding/`，根目录亦提供 [`plugin.json`](plugin.json) 供插件封装参考）。

**使用提示**：部署安装时**切勿**将下方开发态基座混入运行态 `skills/`；**同时欢迎直接使用各模块下的开发态基座文件与 [`suite-evolution/`](suite-evolution/) 接续开发与二次定制**，并可随时运行 `python idea-domain-grounding-bundle/runtime/scripts/validate_grounding.py --suite-root .` 做全套静态预检：

```text
运行态目录（仅导入这些）                                   开发态基座（勿导入运行态，欢迎接续开发）
├── problem-to-idea/skill/problem-to-idea/               ├── problem-to-idea/grounding/
├── domain-shard-grounding/skill/domain-shard-grounding/ ├── domain-shard-grounding/grounding/
│   ├── SKILL.md + references/templates.md               │   └── *-domain-context.md / *-evidence.md
├── idea-domain-grounding-bundle/runtime/                ├── idea-domain-grounding-bundle/dev-context/
│   ├── SKILL.md                                         │   ├── *-map.md / *-domain-*.md
│   ├── references/templates.md & deepening-guide.md     │   └── *-evidence.md / *-decisions.md
│   └── scripts/validate_grounding.py                    ├── suite-evolution/（v3.0 套件级双层基座与证据）
├── domain-evidence/skill/domain-evidence/               ├── domain-evidence/grounding/
│   └── SKILL.md + references/templates.md               │
└── dev-continuity/skill/dev-continuity/                 └── dev-continuity/grounding/
    ├── SKILL.md                                           ├── *-domain-context.md / *-evidence.md
    └── references/templates.md & pivot-protocol.md    └── evals/（开发态触发回归与 E2E 行为对照，勿导入运行态）
```

<details>

<summary><strong>按现状速查：单点切入话术表</strong></summary>

| 现状 | 调用 Skill | 直接复制话术 |
| :--- | :--- | :--- |
| 痛点模糊，或中途撞碎需重寻真问题 | `problem-to-idea` | `XX 流程很别扭但没思路，用 problem-to-idea 陪我挖清真问题。` |
| 跨 ≥3 硬域、1–2 域路线大分裂，或中途修成缝合怪想破旧锚 | `domain-shard-grounding` | `这块越改越像缝合怪（或有两条大路线拿不准），用 domain-shard-grounding 做隔离冲撞/洁净室破旧锚把代价撞出来。` |
| 已有跨界设想准备建双层基座，或需整块换轨重写路线 | `idea-domain-grounding` | `我要做 XX，用 idea-domain-grounding 识别领域、做减法并建 truth + route 双层基座。` |
| 拿不准工具限制、冲撞生死点需升 `L1`，或换轨分拣旧证据 | `domain-evidence` | `用 domain-evidence 核实当前基座/冲撞简报里的生死卡点，出 L1 EV 卡。` |
| 迭代演化、跨窗口交接，或拍板换轨切新分支整块清场 | `dev-continuity` | `按 dev-continuity 只读核对 Git 仓库，更新快照/EVOLUTION、生成 HANDOFF 或执行换轨新分支清场。` |

</details>
