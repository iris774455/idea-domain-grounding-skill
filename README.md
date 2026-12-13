<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
    <img alt="AI Engineering Skill Suite editorial hero banner" src="./assets/hero-light.svg" width="880">
  </picture>
</p>

将 AI 辅助研发最易失控的四个断档——**问题不清、跨界失控、轻信二手、换窗失忆**——拆为四个可单用、可接力的轻量 Markdown Skill，并针对 **≥3 个异质硬专业域**的高复杂度设想配套可选按需外挂 **`domain-shard-grounding`**（1-Hop 按域只读冲撞与反平滑冲突汇总，拍板后由 `idea-domain-grounding` 直吸 5 槽建基，常规 1–2 域设想零加载）。需求已极明确的一次性小脚本、已知小 bug 修复或重型企业 PLM 审批**无需使用**。

---

## 受管项目的文件与 Git 实态治理拓扑

> 下图展示一个工程经四件套治理后的**单一项目本体平面**（所有节点均为该项目的受管文件或代码/硬件真值，箭头语义统一为真实读写与约束依赖）。

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/suite-topology-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/suite-topology-light.svg">
    <img alt="Governed project single-plane file and Git dependency topology" src="./assets/suite-topology-light.svg" width="960">
  </picture>
</p>

<details>

<summary><strong>按场景查看预高亮子视角（GitHub 页内原生展开）</strong></summary>

#### 1. 构思与领域建基（`problem-brief` → `L0` → `L1` / `decisions` → `specs`）

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/suite-topology-ideation-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/suite-topology-ideation-light.svg">
    <img alt="Ideation and domain grounding highlighted sub-view" src="./assets/suite-topology-ideation-light.svg" width="920">
  </picture>
</p>

#### 2. L1 取证与反转熔断（`*-evidence.md` → `L0` / `specs` / `decisions`）

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/suite-topology-evidence-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/suite-topology-evidence-light.svg">
    <img alt="L1 evidence verification and circuit-breaker highlighted sub-view" src="./assets/suite-topology-evidence-light.svg" width="920">
  </picture>
</p>

#### 3. 换窗冷启动与 L1–L4 演进（`L1`/`specs` → `连续性三账本` → `Git HEAD` / 硬件版次）

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/suite-topology-iteration-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/suite-topology-iteration-light.svg">
    <img alt="Cold start and L1-L4 evolution highlighted sub-view" src="./assets/suite-topology-iteration-light.svg" width="920">
  </picture>
</p>

</details>

---

## 核心机制与实证基线

**改动四级归位（`dev-continuity`）**——以“外部行为、接口契约或受控非 Git 外部态是否变更”为试金石：
- **L1 触及目标/上位红线** → 熔断回流 `idea-domain-grounding` 走 diff 门控；
- **L2 方案级/专业契约级变更** → `specs/` 删旧留新 + 追加 `EVOLUTION.md`（凭 `git show` 零损耗考古）；
- **L3 纯实现调整 / 高代价专业踩坑** → 仅高代价踩坑、标定与负结果记 `RUNBOOK.md`；
- **L4 小修 bug / 调样式** → **零文档更新**，直接 `git commit`。
- **多学科双分区扩展**：四载体分为「通用核心区 + 可选专业扩展区」（纯软件零展开）；专业工程项目（嵌入式硬件、机器学习实验、机械 CAD/仿真等）首次初始化或生命周期跃迁时，可按需调用 `domain-evidence` 裁剪 3–6 个非 Git 受控项冻结锁入 `RUNBOOK.md` 第 0 节（支持无 `domain-evidence` 单装降级）。

**实测数据（见 `dev-continuity/grounding/dev-continuity-evidence.md`）**：
- 真实跨端项目改造后 `HANDOFF.md` 由 **13.8 KB → 3.8 KB（-71.9%）**；
- `EV-03`（320 次对照运行）：受管文档顶置“代码优先”护栏并配只读 `git` 核对，冲突时遵循代码率由 **4.2% → 91.4%**，测试通过率 **89.4% → 100%**；
- `EV-02`（ETH Zurich）：泛泛的全仓目录概览徒增 **20%+** 推理成本，本套件明令禁止。

**用 `L1` 真实反例驱动自身演进（Dogfooding Evidence）**：本套件自身的每一次规则升级均由实战翻车日志证伪旧约定并沉淀为可溯源 `EV-xx` 证据卡（完整账本见 [`idea-domain-grounding-evidence.md`](idea-domain-grounding-bundle/dev-context/idea-domain-grounding-evidence.md)），而非拍脑袋堆砌提示词。

<details>

<summary><strong>查看 4 次关键真实反例与机制演进（<code>EV-01</code> / <code>EV-04</code> / <code>EV-07</code> / <code>EV-08</code>）</strong></summary>

| 证据卡 | 实战暴露的失效现象（证伪旧规则） | 催生的硬化机制 |
| :--- | :--- | :--- |
| `EV-01` | 仅限行数上限诱发中文单行硬塞 483 字长墙（古德哈特效应） | 升级为「行数 + 字数」双维注意力预算与单条 `≤150` 字红线 |
| `EV-04` | 新增 `IF-05` 后 3 份 L1 只读块全漏同步，且局部 diff 核验漏检全文退化 | `T-09` 新增只读块同步检查，独立核验改喂 `L0 + 完整 L1 + diff` |
| `EV-07` | 创意/审美类任务在抽象推荐选项下连续盖章，却因漏写作域与硬拍 `≤7 节点` 引发三轮大返工 | 新增伪清晰拦截、感知价值维反查、3–5 行微标本、纯品味去推荐、Spike-First 与反魔法数字红线 |
| `EV-08` | 深化期升格因超 49 字触发有损压缩，纯格式核验全 `PASS` 却静默丢弃既有视觉母体与 Hero | 字数改 `3,500` 软提醒 / `4,000` 硬拦截，母体特征入只读 `GC`，核验首列 **P0 跨轮非回归语义审** |

</details>

---

## 最小真实产出示例

上游 `problem-to-idea` 输出 4 槽交接卡后，下游 `idea-domain-grounding` 自动吸收底线与裁剪，命中平台边界时调用 `domain-evidence` 产出 4 行可溯源证据卡：

```markdown
#### `EV-01` | 证实 | L1 | 有效·已吸纳 | 关联：`INV-01`
- **锚点**："父仓 .gitignore 写入 app/ 并带 -c core.quotePath=false 后双仓隔离洁净" @ 本地实测 (git 2.53.0)
- **反例/边界**：git commit --amend / rebase 会令文档中记录的旧短 SHA 失效，锚点须附轻量 tag
- **基座建议**：[契合三检通过] -> 转正外部规律型 INV-01 (依据 EV-01)
```

---

## 30 秒安装与运行/开发态隔离

每个技能模块均采用**运行态与开发态同目录隔离**结构，方便大模型在迭代与二次开发时就近挂载对应基座；安装时按需将下方左侧的运行态目录复制到 AI 工具 Skills 目录（如 `~/.gemini/skills/` 或 `.claude/skills/`；其中 `idea-domain-grounding-bundle/runtime/` 复制后重命名为 `idea-domain-grounding/`，根目录亦提供 [`plugin.json`](plugin.json) 供插件封装参考）。

**使用提示**：部署安装时**切勿**将下方开发态基座混入运行态 `skills/`；**同时欢迎直接使用各模块下的开发态基座文件（`grounding/` / `dev-context/`）接续开发与二次定制**：

```text
运行态目录（仅导入这些）                                   开发态基座（勿导入运行态，欢迎使用基座文件接续开发）
├── problem-to-idea/skill/problem-to-idea/               ├── problem-to-idea/grounding/
├── domain-shard-grounding/skill/domain-shard-grounding/ ├── domain-shard-grounding/grounding/
├── idea-domain-grounding-bundle/runtime/                ├── idea-domain-grounding-bundle/dev-context/
│   ├── SKILL.md                                         │   ├── *-map.md / *-domain-*.md
│   ├── references/deepening-guide.md                    │   └── *-evidence.md / *-decisions.md
│   └── scripts/validate_grounding.py
├── domain-evidence/skill/domain-evidence/               ├── domain-evidence/grounding/
└── dev-continuity/skill/dev-continuity/                 └── dev-continuity/grounding/
```

<details>

<summary><strong>按现状速查：单点切入话术表</strong></summary>

| 现状 | 调用 Skill | 直接复制话术 |
| :--- | :--- | :--- |
| 痛点模糊，未想清做什么 | `problem-to-idea` | `XX 流程很别扭但没思路，用 problem-to-idea 陪我挖清真问题。` |
| 跨 ≥3 个硬专业，怕单模型看漏/打架 | `domain-shard-grounding` | `我这个设想跨好几个硬专业水太深，先用 domain-shard-grounding 分域摸底把冲突和死穴撞出来。` |
| 已有跨界设想，准备设计 | `idea-domain-grounding` | `我要做 XX，用 idea-domain-grounding 识别领域、做减法并建基座。` |
| 拿不准工具限制或客观规律 | `domain-evidence` | `用 domain-evidence 核实当前基座的黑盒限制与待验证假设，出 EV 卡。` |
| 迭代演化或跨窗口交接 | `dev-continuity` | `按 dev-continuity 只读核对 Git 仓库，更新快照/EVOLUTION 或生成 HANDOFF。` |

</details>
