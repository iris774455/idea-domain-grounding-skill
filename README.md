# Idea Domain Grounding · 和 AI 一起把想法做成第一版

有个想法，却不知道先验证什么？项目改了几轮，AI 修掉了眼前的报错，你却越来越怀疑一开始就选错了方向？

这套 **5 个可独立使用的 Markdown Skill** 把 AI 定位为**主动型项目合伙人**，面向个人开发者、研究者和小团队。你说明想改善的结果和不能妥协的条件，AI 主动帮你查成熟做法、质疑过度复杂的载体、综合跨领域方案，再选择最合适的第一步（最小切片、可抛弃实验、设计定型或主动做减法）并用真实样本验证。换个窗口，还能从项目文件和实际进度接着做。

[选择技能](#选择技能) · [安装](#安装) · [看交接实例](#看交接实例) · [使用边界](#使用边界)

## 从一句话开始

装好 `idea-domain-grounding` 后，可以这样开场：

```text
用 idea-domain-grounding 帮我做一个复习工具。读物理笔记时，
我经常看不出从哪一步开始跟不上。这里有三份 Markdown 笔记。

原文不能改，笔记不能上传。先判断哪些问题能用本地规则发现，
哪些必须由我判断。推荐一个最小方案，说明怎么验收。
可以在当前项目里做原型并运行验证，不要安装依赖或发布。
```

一个值得先试的版本是：**输入一份笔记，输出值得回看的行号和理由。** 用推导完整的笔记检查误报，再看另外两份里你圈出的跳步有没有被找到。先验证提示有没有用，再决定要不要做搜索和界面。

```mermaid
flowchart TD
    A[说清想改善的结果] --> B[查证最可能推翻方案的假设]
    B --> C[做出第一版，用真实样本检查]
    C --> D{达到约定的标准了吗？}
    D -->|达标| E[交付结果，记下下一步]
    D -->|未达标| F{哪里出了问题？}
    F -->|实现有误| C
    F -->|方案依据不足| B
    F -->|目标理解有偏差| A
```

## 选择技能

从你卡住的地方开始，不必按顺序跑完五个 Skill。需求和改法都明确的小修，直接让 AI 改就好。

| 你现在的情况 | 先用这个 Skill | 你应该拿到什么 |
| :--- | :--- | :--- |
| 只知道哪里不顺，说不清要做什么 | [problem-to-idea](problem-to-idea/skill/problem-to-idea/) | 具体场景、问题描述和成功标准 |
| 已经有设想，想知道第一版怎么做 | [idea-domain-grounding](idea-domain-grounding-bundle/runtime/) | 推荐方案、取舍理由和验证方法 |
| 一个技术限制或行业惯例会左右决定 | [domain-evidence](domain-evidence/skill/domain-evidence/) | 可追溯的依据、适用条件和待验证的部分 |
| 两条路线都代价高、想多视角破局，或旧方案越补越复杂 | [domain-shard-grounding](domain-shard-grounding/skill/domain-shard-grounding/) | 冲突焦点、跨域综合新思路与能区分路线的实验 |
| 项目做到一半，要排障、交接或换方向 | [dev-continuity](dev-continuity/skill/dev-continuity/) | 核对过的进度、阻塞原因和下一步行动 |

## 安装

1. 下载或克隆仓库。在上表点击技能名，找到对应的运行目录。
2. 把**整个目录**复制到 AI 工具的 Skills 目录，保留其中的子目录。只有 `idea-domain-grounding-bundle/runtime/` 需要在复制后改名为 `idea-domain-grounding/`。
3. 新开会话，确认工具的技能列表能找到安装的名称。首次使用建议直接点名，自动选择技能的行为因工具而异。

以使用 `.claude/skills/` 的项目为例，安装主技能后应看到：

```text
.claude/skills/
└── idea-domain-grounding/
    ├── SKILL.md
    ├── references/
    └── scripts/
```

其他四个目录保留原名，和 `idea-domain-grounding/` 并列。找不到技能时，先检查 `SKILL.md` 是否多套了一层目录。**请把技能实际安装到宿主或项目的 Skills 目录，不要靠跨工作区外部路径引用**——否则超长对话触发上下文压缩后宿主难以自动重挂载，且 `validate_grounding.py` 会被跨目录沙箱拦截。`grounding/`、`dev-context/`、`suite-evolution/` 和 `evals/` 是维护资料，不用安装。

## 看交接实例

在[三会话实验（EV-10）](suite-evolution/suite-organic-evolution-evidence.md)中，两个模型轮流接手同一个笔记诊断工具，彼此看不到上一个窗口的聊天记录。

| 会话 | 遇到的事 | 交付结果 |
| :--- | :--- | :--- |
| 01 · 做出第一版 | 如何判断工具有没有乱报？ | 做出命令行工具，跑了三份样本。推导完整的对照样本没有被标记。 |
| 02 · 换人接手 | 工作区里有用户草稿，又有人提出加网页和向量检索。 | 保留草稿，暂缓扩展，只补了 Markdown 报告输出。 |
| 03 · 修复误报 | 文件头和嵌套代码块被当作正文，两次修补都没解决。 | 保留失败测试，重写局部解析逻辑，4 项回归测试通过。 |

**两次有依据的修复都没改善，意味着该停下来检查假设，不意味着整个项目都得重写。** 如果确实要换方案，保留原样本和验收标准，让新旧方案接受同一组检查。

### 下次打开项目时

```text
用 dev-continuity 接手。先只读核对 HANDOFF.md、Git 和工作区，
说明记录和实际情况哪里不一致。保留我的未提交改动，
告诉我下一步最值得做什么，以及什么结果会让你改变建议。
```

一张阶段进度卡就能说明该做什么、何时停下来。以笔记工具为例：

```text
阶段目标    判断报告能否帮我找到推导跳步
完成条件    标出我圈出的两处跳步，完整样本零误报
当前风险    把排版习惯当成推导问题
重审条件    同一段推导换一种排版，诊断结果就反转
下一步      用同一段内容的两种排版做对照
暂不做      网页、向量检索、自动改写原文
```

## 使用边界

- **你决定方向和授权范围。** 允许分析不等于允许改文件；允许在工作区做原型也不等于允许上传数据、部署或合并分支。
- **工具能力决定能做什么。** Skill 提供工作方法，不自带联网、终端或多代理环境。缺少这些能力时，请 AI 区分已经核实的事实和待做的验证。
- **样本通过不等于普遍有效。** 上面的实验验证了一个小项目的交接和排障，没有证明 AI 能判断任意物理推导是否正确。

<details>
<summary>项目里会留下哪些文件？</summary>

| 按需生成的文件 | 什么时候看 |
| :--- | :--- |
| `*-truth.md` | 确认目标、硬约束和验收标准，避免换方案时连目标也换掉。 |
| `*-route.md` | 查看当前做法、选择理由，以及什么证据会让它失效。 |
| `*-evidence.md` | 追查影响决策的来源、实测结果和适用范围。 |
| `HANDOFF.md` | 换窗口时恢复阶段目标、已完成的工作和下一步。 |

也可以选择把少量长期约定放进项目的 `AGENTS.md`。了解更多：[交接模板](dev-continuity/skill/dev-continuity/references/templates.md) · [更换技术路线](dev-continuity/skill/dev-continuity/references/pivot-protocol.md)。

</details>

<details>
<summary>维护与验证 · v4.0.0</summary>

查看[触发场景](evals/trigger-eval.md)、[端到端任务](evals/e2e-behavioral-tasks.md)和[设计演进记录](suite-evolution/)。修改套件或检查目标项目运行态一致性时，运行静态检查：

```bash
python idea-domain-grounding-bundle/runtime/scripts/validate_grounding.py --suite-root .
```

也可针对单个项目额外传入 `--agents-md AGENTS.md --handoff-md HANDOFF.md`，校验常驻微壳预算、路线与交接单运行态是否矛盾，以及是否已初始化 Git 基线。

</details>
