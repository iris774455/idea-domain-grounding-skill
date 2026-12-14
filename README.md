<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
    <img alt="AI Engineering Skill Suite editorial hero banner" src="./assets/hero-light.svg" width="880">
  </picture>
</p>

将 AI 辅助研发最易失控的五个断档——**问题不清、路线早锁/换轨缝合怪、跨界/破锚盲区、轻信二手、换窗失忆**——拆为五个可单用、可双向协同的轻量纯 Markdown Skill（主 `SKILL.md` 统一严控 `≤6,000` 字，长模板外置一层直链 `references/`）。v2.0 引入**早期双文件基座（`*-truth.md` 稳固真值 + 二态 `*-route.md` 现行路线；升格深化期自动收编入 `L0/L1` 消除双写）**、**全周期三档非对称冲撞引擎（`domain-shard-grounding` 招式 A/B/C）**与**换轨重生 5 步闭环（含黑盒同尺裁决与三因退场）**，引导大模型像资深专业人员一样随态势择法、让项目自然生长。需求极明确的一次性小脚本、已知小 bug 修复或重型企业 PLM 审批**无需使用**。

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

## 核心机制与实证基线（v2.0 有机生长升级）

**1. 早期双文件基座与深化期收编（`idea-domain-grounding`）**——用一句反事实试金石（*“推翻整套方案后它还成立吗？”*）彻底解耦“不能忘的记忆”与“随时可扔的方案”：
- **稳固真值基座（`<slug>-truth.md`）**：恒定目标 `R`、已核实外部规律 `W`、用户底线与 `Non-Goals`、核心排歧词、已踩坑负结果（`NR-xx`）及换轨时抽出的跨路线**黑盒对比标尺**——换轨时**无损继承**；
- **现行路线卡（`<slug>-route.md`）**：当前系统方案、领域依赖与黑盒降维、接口与假设，顶置二态标签 **`探索暂定`**（摸索期允许整块替换、免防回归税）或 **`已锁定`**（顺风项目首建直入，进改前 diff 门控）；过三闸升格深化期后自动收编入 `L0/L1` 并清理早期双文件（消除双写），换轨时一键抽出真值退回双文件轻态，同时兼容读取老项目 `*-domain-context.md`。

**2. 全周期三档非对称冲撞引擎（`domain-shard-grounding`）**——1-Hop 只读隔离、禁横向互聊与自动投票，严守结构性非对称硬闸防同源坍缩：
- **招式 A（跨 ≥3 异质硬域排雷）**：3–4 个互斥领域并行侦察，暴露跨界死穴与漏域；
- **招式 B（1–2 域不可逆高返工路线冲撞）**：限 **2 路**强制分配互斥架构前提或异构模型推演得失；
- **招式 C（中途卡死洁净室破旧锚）**：连修呈“缝合怪”时**仅派 1 个洁净室只读子代理**（开销 ~1–2×），只喂 `*-truth.md`（或深化期 `L0` 真值与黑盒标尺）+ 失败症状 + 最小硬接口与运行栈基线（彻底剥离旧路线/旧 `L1/L2` 与补丁史），与主控修补方案中性并置交人终裁；生死卡点直交 `domain-evidence` 冲 `L1`。

**3. 改动五档归位与换轨重生/退场闭环（`dev-continuity` × `idea-domain-grounding` × `domain-evidence`）**——以“是否改外部行为、契约、受控外部态或整体换轨”为试金石：
- **L0 整块换轨（有退路的受控实验，重生 5 步闭环）** → ① **先打标切分支再清场退轻态**：对话内抽出旧 `GC`/实测的 3–5 条跨路线**黑盒对比标尺**与踩坑 `NR-xx`（不动原主干），核干净态在原主干打轻量 `git tag` 切新分支后再退回 `*-truth.md`、清旧代码/`L0/L1/L2`、压旧选型 `EV` 墓碑并首条提交记 `EVOLUTION.md`（`HANDOFF.md` 标 `换轨新分支清场中`，绝不当场硬写新 L1/L2） → ② **新分支重搜排雷与续编 `EV-xx`**：重走阶段一拆新域/降维，`domain-evidence` 复用有效旧 `W` 卡并续编新 `EV-xx` 冲 `L1` → ③ **落 `[探索暂定]` 新路线 + 跑最小切片**：在新分支跑通 1 个最小垂直切片 → ④ **新旧同尺裁决门**：拿旧黑盒标尺背靠背实测新分支 vs 原 `tag`——**胜出**则转 `已锁定` 合回主干恢复稳态；**若不如旧方案禁硬合**，按三因退场（补旧边界再测 / 切回无损原主干弃新分支并向 `*-truth` 或深化期 `L0` 补记 `NR-xx` / 回主干常规 L2 局部嫁接精华） → ⑤ **按需再生**：合回稳态后仅再次命中 `TRG-01..03` 才自然重长新 `L0/L1/L2`；
- **L1 触及目标/真值红线** → 熔断回流 `idea-domain-grounding` 走确认门控；
- **L2 方案级/专业契约级变更** → `specs/` 删旧留新 + 追加 `EVOLUTION.md`（凭 `git show` 零损耗考古）；
- **L3 纯实现调整 / 高代价专业踩坑** → 仅高代价踩坑、标定与负结果记 `RUNBOOK.md`；
- **L4 小修 bug / 调样式** → **零文档更新**，直接 `git commit`。
- **多学科双分区扩展**：四载体分为「通用核心区 + 可选专业扩展区」（纯软件零展开）；专业工程项目初始化或生命周期跃迁时，可按需调用 `domain-evidence` 裁剪 3–6 个非 Git 受控项冻结锁入 `RUNBOOK.md` 第 0 节（支持无 `domain-evidence` 单装降级）。

**实测数据（见 `dev-continuity/grounding/dev-continuity-evidence.md`）**：
- 真实跨端项目改造后 `HANDOFF.md` 由 **13.8 KB → 3.8 KB（-71.9%）**；
- `EV-03`（320 次对照运行）：稳态受管文档顶置“代码优先”护栏并配只读 `git` 核对，冲突时遵循代码率由 **4.2% → 91.4%**，测试通过率 **89.4% → 100%**；
- `EV-02`（ETH Zurich）：泛泛的全仓目录概览徒增 **20%+** 推理成本，本套件明令禁止。

**用 `L1` 真实反例驱动自身演进（Dogfooding Evidence）**：本套件自身的每一次规则升级均由实战翻车日志证伪旧约定并沉淀为可溯源 `EV-xx` 证据卡（完整账本见 [`idea-domain-grounding-evidence.md`](idea-domain-grounding-bundle/dev-context/idea-domain-grounding-evidence.md) 与 [`suite-organic-evolution-evidence.md`](suite-evolution/suite-organic-evolution-evidence.md)），而非拍脑袋堆砌提示词。

<details>

<summary><strong>查看 5 次关键真实反例与机制演进（<code>EV-01</code> / <code>EV-04</code> / <code>EV-07</code> / <code>EV-08</code> / <code>EV-12</code>）</strong></summary>

| 证据卡 | 实战暴露的失效现象（证伪旧规则） | 催生的硬化机制 |
| :--- | :--- | :--- |
| `EV-01` | 仅限行数上限诱发中文单行硬塞 483 字长墙（古德哈特效应） | 升级为「行数 + 字数」双维注意力预算与单条 `≤150` 字红线 |
| `EV-04` | 新增 `IF-05` 后 3 份 L1 只读块全漏同步，且局部 diff 核验漏检全文退化 | `T-09` 新增只读块同步检查，独立核验改喂 `L0 + 完整 L1 + diff` |
| `EV-07` | 创意/审美类任务在抽象推荐选项下连续盖章，却因漏写作域与硬拍 `≤7 节点` 引发三轮大返工 | 新增伪清晰拦截、感知价值维反查、3–5 行微标本、纯品味去推荐、Spike-First 与反魔法数字红线 |
| `EV-08` | 深化期升格因超 49 字触发有损压缩，纯格式核验全 `PASS` 却静默丢弃既有视觉母体与 Hero | 字数改 `3,500` 软提醒 / `4,000` 硬拦截，母体特征入只读 `GC`，核验首列 **P0 跨轮非回归语义审** |
| `EV-12` | 单层锁死致探索/换轨逼出“缝合怪”，冲撞成孤岛且 2 个主文件超 6,000 字符上限 | 拆 `*-truth.md`+二态 `*-route.md`、三档非对称冲撞、`L0` 新分支清场、五件套主文件全瘦身 ≤6,000 字与 `--suite-root` 全量校验 |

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
│   └── scripts/validate_grounding.py                    ├── suite-evolution/（v2.0 套件级双层基座与证据）
├── domain-evidence/skill/domain-evidence/               ├── domain-evidence/grounding/
│   └── SKILL.md + references/templates.md               │
└── dev-continuity/skill/dev-continuity/                 └── dev-continuity/grounding/
    └── SKILL.md + references/templates.md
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
