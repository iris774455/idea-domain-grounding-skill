# 领域建基定向查证与证据记录 (domain-evidence) - 领域证据账本

> **AI 使用声明**: 与 `domain-evidence` 基座同目录存放。先扫顶部 6 列索引表复用有效卡并续编最大 `EV-xx`；判定列保持纯净三态（`证实`/`证伪`/`存疑`），状态列区分 `有效·待吸纳` 与 `有效·已吸纳`（基座阶段二落地后回标，禁改写 `锚点/反例` 原文）；仅直接核实正文或实测的 `L1` 可支撑外部客观规律型 `INV-xx`（标 `(依据 EV-xx)`），自定工程约定型可选 `(参考 EV-xx, L2)`；同命题补证升格原地更新原号；结论反转或失效新建 `EV-yy` 并将旧卡压为 1 行墓碑。

## 证据总览索引

| ID | 关联基座项 | 判定 | 等级 | 状态 | 极简结论（≤25字） |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `EV-01` | `T-02` / `INV-01` / `INV-03` | 证实 | L2（检索综述级） | 有效·已吸纳 | 情报标准分离来源与内容；须防循环转述伪印证 |
| `EV-02` | `T-04` / `INV-02` / `INV-04` | 证实 | **L1** | 有效·已吸纳 | 一手核实 Nanopub 四图与 W3C PROV-DM 溯源分离 |
| `EV-03` | `INV-07` | 证伪 | L2（检索综述级） | 有效·已吸纳 | 纯固定次数止损盲目；应改为满意早停+硬上限 |
| `EV-04` | `T-02` / `IF-01` / `INV-01` | 证伪 | **L1**（真实实测） | 有效·已吸纳 | 本地实测排前诱发跳过同类项目、合成微实验充通用L1 |

## 证据卡片记录

#### `EV-01` | 证实 | L2（检索综述级） | 有效·已吸纳 | 2026-11-29 | 关联：`T-02`, `INV-01`, `INV-03`
- **锚点**：NATO STANAG 2511 / AJP-2.1 独立评定来源可靠性（A–F）与信息可信度（1–6），ICD 203 分离概率与分析置信度 @ `search_web 综述 (archive.org / researchgate.net / blockint.nl)`（语境：情报与 OSINT 评估规范，待核 STANAG 2511 / ICD 203 原文）
- **反例/边界**：实证研究（Baker et al., 1968）指出高达 87% 人工评分坍缩到对角线，且 OSINT 高发**循环转述（Circular Reporting）**，同源转载易被误判为多源独立印证；Admiralty Code 缺少时效衰减维度。
- **基座建议**：维持 3 档降维并在 `INV-01` 补入禁循环转述伪印证；如需转正为强规范依据，后续可开浏览器核实 ODNI ICD 203 官方原文。（已落地：`T-02`、`INV-01` 标 `(参考 EV-01, L2)`）

#### `EV-02` | 证实 | **L1** | 有效·已吸纳 | 2026-11-29（核原文由 L2 升 L1） | 关联：`T-04`, `INV-02`, `INV-04`
- **锚点**：Nanopublication："A nanopublication consists of an assertion, the provenance of the assertion (simply called 'provenance'), and the provenance of the whole nanopublication (called 'publication info')" 并由 `:Head` 关联三图 @ `https://nanopub.net/guidelines/working_draft/`（语境：Working Draft 2026-11-24）；W3C PROV-DM："Provenance is information about entities, activities, and people involved in producing a piece of data or thing, which can be used to form assessments about its quality, reliability or trustworthiness" @ `https://www.w3.org/TR/prov-dm/`（语境：W3C Recommendation 2013-04-30）
- **反例/边界**：直接核查 `nanopub.net/guidelines/working_draft/` 全文与源码证实，core Guidelines 正文**并未包含** `npx:supersedes` / `npx:retracts`（二者属独立 `npx:` 扩展词表，非核心指南强制项）；完整 RDF/PROV-O 落地仍需极简配置降维。
- **基座建议**：核心“断言–溯源–语境元数据分离”已获 **`L1` 一手规范实证**，可直接支撑 `T-04` 与 `INV-02` 并轻引 `(依据 EV-02)`；`T-08` 的 `[Superseded]` / `[Outdated / Retracted]` 属于我方参考 `npx:` 扩展与工程实践的降维设计，不冒充 core Guidelines 强制条款。（已落地：`T-04`/`INV-02` 标 `(依据 EV-02)`，`T-08`/`INV-04` 标 `(参考 EV-02 扩展降维)`）

#### `EV-03` | 证伪 | L2（检索综述级） | 有效·已吸纳 | 2026-11-29 | 关联：`INV-07`
- **锚点**：信息觅食理论（Pirolli & Card MVT）与满意原则（Simon）表明最优停止取决于边际收益递减与满意阈值，纯固定次数预算对信息质量盲目 @ `search_web 综述 (peterpirolli.com / researchgate.net / columbia.edu)`（语境：认知搜索与 IR 停止规则，待核原论文全文）
- **反例/边界**：无硬上限的纯动态满意阈值易退化为无限深挖，故实务采用“软/硬上限 + 满意与收益递减早停”混合策略。
- **基座建议**：将 `INV-07` 修正为混合止损（满意早停 + 边际收益归零早停 + 2–3 次硬上限兜底）。（已落地：`INV-07` 已改混合止损并标 `(参考 EV-03, L2)`）

#### `EV-04` | 证伪 | **L1**（真实实测） | 有效·已吸纳 | 2026-12-13 | 关联：`T-02`, `IF-01`, `INV-01`
- **锚点**：`collaborative-thinking` 实战（线程 `9e258cf2`）中，6 张证据卡 5 张为本地测试/160 字合成微实验或 390px 静态假页（`EV-03`–`EV-06` 均标 `证实 | L1`），全线程 11 次联网搜索清一色为学术论文，对真实开源项目/成熟多模型产品搜索 0 次 @ `collaborative-thinking/grounding/collaborative-thinking-evidence.md` 及 `thread 9e258cf2`（语境：2026-12-12 GPT 消费 `domain-evidence` 建基与深化实测）
- **反例/边界**：对宿主工具能力边界（如 `EV-01` 实测 `orchestrator_capabilities`），本地真实环境实测仍不可替代；问题不在禁用本地实验，而在单链优先级将“本地实测”置于“联网调研”之上且未区分真实实测与 N=1 合成微实验，诱发模型避开外部项目调研走阻力最小捷径。
- **基座建议**：`[契合三检：语境=跨模型消费检索源排序易走本地玩具捷径且漏工程先验，符W / 代价=仅重构检索轨道与L1实验分级，不增文件税不撞Non-Goals / 粒度=直接落入T-02、IF-01与INV-01]` -> 改检索源为按命题分流（轨道 A 宿主能力本地实测；轨道 B 机制/范式 `W→S` 强制先外后内 + 真实项目与研究双源配比），细分 `L1-真实环境实测` 与 `L1-合成微实验`（后者禁单独判通用 `证实`）。（已落地：`domain-evidence` 基座 `T-02`/`IF-01`/`INV-01` 与运行态 `SKILL.md`）

> **底线重申**: 禁止以搜索综述冒充 `L1`、禁止将循环转述算独立印证、禁止把不可达误判为 `证伪`、禁止保留已失效旧卡正文造成模型串扰（推翻必压为 1 行墓碑），禁止越界修改基座正文。
