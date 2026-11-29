# idea-domain-grounding（跨学科构思与领域建基三件套）

**一句话介绍**：帮你完成“**从模糊痛点聊出大致设想 → 理清跨学科领域、做减法降维与术语对齐 → 定向核实客观依据并沉淀防跑偏 AI 背景底座**”的轻量三件套 Skill 套件。

---

## 三件套怎么配合？（全景分工）

三个 Skill 既可按链路接力使用，也可按需单独触发：

| 阶段 | Skill | 什么时候用 | 核心产出 |
| :--- | :--- | :--- | :--- |
| **1. 上游探索** | `problem-to-idea` | 只觉得生活/学习/工作中有哪里别扭、想改进，但还没想清到底做什么 | 经“照镜子 + 抛锚点”收敛出的 **1 个大致设想 + 4 槽位交接卡**（默认对话输出，按需落盘 `<topic-slug>-problem-brief.md`） |
| **2. 核心建基** | `idea-domain-grounding` | 已有跨领域小工具或新点子的大致设想，想在动工前砍需求、对术语、建 AI 防跑偏底座 | **早期单文件基座**（`<project-slug>-domain-context.md`）；变复杂命中 `TRG-01..03` 且确认后按需升级为 **L0 路由地图 + L1 子文档** |
| **3. 旁路取证** | `domain-evidence` | 建基过程中需要核实客观规律、官方标准、黑盒替代工具真实限制或待验证假设（可由 `idea-domain-grounding` 自动触发，也可手动调用） | **4 行紧凑 `EV-xx` 证据卡**与按需落盘的项目级证据账本（`<project-slug>-evidence.md`） |

> **独立可用与无损交接**：
> - 从痛点起步时，`problem-to-idea` 收尾产出的交接卡可直接喂给 `idea-domain-grounding`：价值底线直接映射为约定型 `INV`（免联网取证），放弃方向写入 `Non-Goals`，待验证盲区转入待验证假设或阶段一快筛候选。
> - `idea-domain-grounding` 即使单独安装（未装 `domain-evidence`），也会自动按内建的 3 条取证底线降级运行。

---

## 各自解决什么问题？

### 1. `problem-to-idea`：先看清真问题，再聊出大致设想
- **不急着给“N 条泛泛建议”**：在没还原具体发生场景和核心张力前，禁止滑向工具或代码实现细节。
- **单轮低负担共创**：每轮先“照镜子”（重述提炼或点出隐性假设），再抛 **≤2 个**高杠杆聚焦问题，由你按自身价值底线拍板，收敛出习惯、流程、方法或工具雏形。

### 2. `idea-domain-grounding`：理清领域、主动降维、固化 AI 防跑偏底座
- **两阶段门控（先对齐、再落盘）**：阶段一先给单屏草案和 **2–4 个带“得/失”说明的选择题**；你点头确认后再落盘精简 Markdown。
- **主动做减法、严防伪降维**：按共享现象边界区分 `核心依赖`、`接口级引用`、`黑盒降维` 与 `边界裁剪 (Non-Goals)`，用稳定编号（`T-xx` / `IF-xx` / `INV-xx`）防止长对话 AI 失忆或串词。
- **渐进深化不背重税**：早期只产 **1 份**单文件；仅在出现上下文摩擦、局部深化或回归失稳（`TRG-01..03`）且经你确认后，才加载 `references/deepening-guide.md` 拆为 **L0 路由地图 + 单挂 1 份主 L1 子文档**（支持写/查分离核验、外置 Spec 懒剥离与回退合并）。

### 3. `domain-evidence`：分清事实与推论，防止被搜索摘要带偏
- **两阶段取证节奏**：草案确认前默认轻量 `L2` 联网快筛，避免深查将被砍掉的方案；确认保留后、落盘前，针对外部客观规律型 `INV-xx` 与核心黑盒工具定点核实一手原文升级 `L1`（若 `L1` 推翻已确认方案，立即熔断退回阶段一重选）。
- **严格循证底线**：禁止搜索综述冒充一手 `L1`、禁止同源转载循环印证、每次至少查 1 个反例边界、不可达/付费墙绝不误判为 `证伪`，推翻旧结论时压为 1 行墓碑防旧文本干扰模型注意力。

---

## 什么时候不需要用它们？

- **需求已经很清晰的小任务**（如“写个脚本批量重命名”“修已知 Bug”）：直接让 AI 动手即可。
- **纯软件编码规范文档**（如 `AGENTS.md`）或**纯单一学科常规问答**。
- **重型正式商业立项、合规审计**，或**纯情绪疏解 / 无边际清谈**。

---

## 安装与使用方式

> **安装警示**：导入 AI 工具的运行态 Skills 目录时，**仅导入各目录下的运行态 Skill 文件夹**；**严禁**将 `dev-context/` 或 `grounding/` 开发态文档导入运行态技能库。

将以下三个运行态目录放入你所用 AI 工具的 Skills 目录中（例如 `~/.gemini/skills/` 或对应插件的 `skills/` 目录）：

1. **`problem-to-idea`** ← 复制 [`problem-to-idea/skill/problem-to-idea/`](problem-to-idea/skill/problem-to-idea/)
2. **`idea-domain-grounding`** ← 复制 [`idea-domain-grounding-bundle/runtime/`](idea-domain-grounding-bundle/runtime/) 并重命名为 `idea-domain-grounding/`（内含 `SKILL.md` 与 `references/deepening-guide.md`）
3. **`domain-evidence`** ← 复制 [`domain-evidence/skill/domain-evidence/`](domain-evidence/skill/domain-evidence/)

---

## 仓库目录结构

```text
.
├── README.md
├── problem-to-idea/                                      # 上游：问题建构与设想成形
│   ├── skill/problem-to-idea/
│   │   └── SKILL.md                                      # 运行态 Skill 本体
│   └── grounding/
│       └── problem-to-idea-domain-context.md             # 开发态领域基座（日常运行不加载）
├── idea-domain-grounding-bundle/                         # 核心：跨学科领域建基与深化治理
│   ├── README.md                                         # 归档包安装与结构说明
│   ├── runtime/                                          # 运行态 Skill 本体（导入时仅取此目录）
│   │   ├── SKILL.md
│   │   └── references/
│   │       └── deepening-guide.md                        # 深化期 L0/L1 治理细则（按需加载）
│   └── dev-context/                                      # 开发态基座（L0 + 3 份 L1 + 证据账本，日常运行不加载）
│       ├── idea-domain-grounding-map.md
│       ├── idea-domain-grounding-domain-context-contract.md
│       ├── idea-domain-grounding-domain-requirements-cia.md
│       ├── idea-domain-grounding-domain-skill-engineering.md
│       └── idea-domain-grounding-evidence.md
└── domain-evidence/                                      # 旁路：定向查证与结构化证据记录
    ├── skill/domain-evidence/
    │   └── SKILL.md                                      # 运行态 Skill 本体
    └── grounding/                                        # 开发态领域基座与证据账本（日常运行不加载）
        ├── domain-evidence-domain-context.md
        └── domain-evidence-evidence.md
```
