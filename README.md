<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
    <img alt="AI Engineering Skill Suite editorial hero banner" src="./assets/hero-light.svg" width="880">
  </picture>
</p>

将 AI 辅助研发最易失控的四个断档——**问题不清、跨界失控、轻信二手、换窗失忆**——拆为四个可单用、可接力的轻量 Markdown Skill。需求已极明确的一次性小脚本、已知小 bug 修复或重型企业 PLM 审批**无需使用**。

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

> **交互式拓扑图**：克隆仓库后本地浏览器双击 `docs/suite-topology-interactive.html`（公开仓开启 GitHub Pages 后可直接在线打开），支持顶部按钮按场景筛选、悬停/点击任意节点高亮上下游连线；单源清单位于 `docs/suite-topology-graph.json`。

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

**改动四级归位（`dev-continuity`）**——以“外部行为、接口契约或硬件接口是否变更”为试金石：
- **L1 触及目标/上位红线** → 熔断回流 `idea-domain-grounding` 走 diff 门控；
- **L2 方案级设计变更** → `specs/` 删旧留新 + 追加 `EVOLUTION.md`（凭 `git show` 零损耗考古）；
- **L3 纯实现调整** → 仅高代价踩坑记 `RUNBOOK.md`；
- **L4 小修 bug / 调样式** → **零文档更新**，直接 `git commit`。

**实测数据（见 `dev-continuity/grounding/dev-continuity-evidence.md`）**：
- 真实跨端项目改造后 `HANDOFF.md` 由 **13.8 KB → 3.8 KB（-71.9%）**；
- `EV-03`（320 次对照运行）：受管文档顶置“代码优先”护栏并配只读 `git` 核对，冲突时遵循代码率由 **4.2% → 91.4%**，测试通过率 **89.4% → 100%**；
- `EV-02`（ETH Zurich）：泛泛的全仓目录概览徒增 **20%+** 推理成本，本套件明令禁止。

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

仅将下方 **4 个运行态目录** 复制至 AI 工具 Skills 目录（如 `~/.gemini/skills/` 或插件 `skills/`），**切勿导入**套件作者迭代用的 `grounding/` 与 `dev-context/`：

```text
运行态目录（导入 AI Skills）                        开发态基座（仅作参考，勿导入）
├── problem-to-idea/skill/problem-to-idea/         ├── problem-to-idea/grounding/
├── idea-domain-grounding-bundle/runtime/          ├── idea-domain-grounding-bundle/dev-context/
│   └─ 导入后重命名为 idea-domain-grounding/       │
├── domain-evidence/skill/domain-evidence/         ├── domain-evidence/grounding/
└── dev-continuity/skill/dev-continuity/           └── dev-continuity/grounding/
```

<details>

<summary><strong>按现状速查：单点切入话术表</strong></summary>

| 现状 | 调用 Skill | 直接复制话术 |
| :--- | :--- | :--- |
| 痛点模糊，未想清做什么 | `problem-to-idea` | `XX 流程很别扭但没思路，用 problem-to-idea 陪我挖清真问题。` |
| 已有跨界设想，准备设计 | `idea-domain-grounding` | `我要做 XX，用 idea-domain-grounding 识别领域、做减法并建基座。` |
| 拿不准工具限制或客观规律 | `domain-evidence` | `用 domain-evidence 核实当前基座的黑盒限制与待验证假设，出 EV 卡。` |
| 迭代演化或跨窗口交接 | `dev-continuity` | `按 dev-continuity 只读核对 Git 仓库，更新快照/EVOLUTION 或生成 HANDOFF。` |

</details>
