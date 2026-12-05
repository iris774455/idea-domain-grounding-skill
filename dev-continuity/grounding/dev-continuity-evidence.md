# 开发连续性与演化管理 (dev-continuity) - 领域证据账本

> **AI 使用声明**: 与 `dev-continuity` 基座同目录存放。先扫顶部 6 列索引表复用有效卡并续编最大 `EV-xx`；判定列按类型硬绑定（硬事实 `W` 锁死纯净三态 `证实`/`证伪`/`存疑`，桥接 `W→S` 权衡可用 `边界/权衡` 且严禁支撑外部规律型 `INV-xx`）；状态列区分 `有效·待吸纳` 与 `有效·已吸纳`（基座阶段二落地后仅回标状态与落地注记，禁改 `锚点/反例` 原文）；仅 `L1` 纯净三态可支撑外部客观规律型 `INV-xx`（标 `(依据 EV-xx)`），工程约定型可选 `(参考 EV-xx, L2)`；同命题补证升格原地更新原号；结论反转或失效新建 `EV-yy` 并将旧卡压为 1 行墓碑。

## 证据总览索引

| ID | 关联基座项 | 判定 | 等级 | 状态 | 极简结论（≤25字） |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `EV-01` | `INV-01` / Git 黑盒 | 证实 | L1 | 有效·已吸纳 | 双仓须先ignore子仓；Win需禁转义且amend改SHA |
| `EV-02` | `INV-02` / 上下文工程 | 证实 | L1 | 有效·已吸纳 | 泛泛上下文文件不提成功率且增20%+推理成本 |
| `EV-03` | `INV-03` / 防过期覆盖 | 证实 | L1 | 有效·已吸纳 | 过期文档90.1%覆盖代码；单句代码优先可逆转 |
| `EV-04` | `INV-04` / 跨会话接力 | 证实 | L2 | 有效·已吸纳 | 外部进度+Git锚点抗失忆，裸git log缺意图 |
| `EV-05` | `T-10` / 硬件与嵌入式叠加 | 证实 | L2 | `[Outdated / Retracted]` | 原静态硬件叠加层已废弃，由T-13/T-14取代 |
| `EV-06` | `INV-01` / 二进制EDA与Git | 证实 | L2 | 有效·已吸纳 | 二进制EDA禁3-way合并，LFS漏锁与元数据噪音易踩坑 |
| `EV-07` | `T-13` / `T-14` / `INV-07` | 边界/权衡 | L2 | `[Superseded by EV-08, EV-09]` | 原D1–D5经验5维已被L1配置裁剪+PROV三视角取代 |
| `EV-08` | `T-14` / `IF-05` / `INV-07` | 证实 | L1 | 有效·已吸纳 | SEBoK五因素CM裁剪与NASA CSA临时偏差非基线原则 |
| `EV-09` | `T-14` / `IF-05` | 证实 | L1 | 有效·已吸纳 | W3C PROV-DM三元定义；Agent/Entity非互斥且无hardware |

## 证据卡片记录

#### `EV-01` | 证实 | L1 | 有效·已吸纳 | 2026-12-03 | 关联：`INV-01` / `IF-01` / `T-06`
- **锚点**: "父目录 `git init` 后直接 `git add .` 输出 `warning: adding embedded git repository: app` 且默认 `status --porcelain` 将中文路径转义为 `\"\350\256\276...\"`；加 `-c core.quotePath=false` 与父仓 `.gitignore` 写入 `app/` 后双仓隔离洁净；`git show HEAD~1:.\设计文档.md` 报错而 `HEAD~1:设计文档.md` 成功；`git commit --amend` 后旧 SHA `0e833c8` 的 `merge-base --is-ancestor` 退出码 `1`" @ `本地实测 ($env:TEMP/dev_cont_ev01_test & dev_cont_ev01_amend)`（语境：`git version 2.53.0.windows.2`, Windows PowerShell）
- **反例/边界**: 历史改写（`amend` / `rebase` / squash merge）会令记录在文档中的旧短 SHA 失效不可达；且若父仓已误暂存子仓，简单 `git rm --cached app` 会因索引与工作区差异被拒，须 `-f` 强制移除。
- **基座建议**: `[契合三检：语境符W / 代价不撞Non-Goals与底线 / 粒度直接遵循或降维]` -> 可转正外部约束型 `INV-01` 轻引 `(依据 EV-01)`，强制要求 3A 双仓先 `.gitignore` 排除子仓、Windows 查询固定带 `-c core.quotePath=false` 与正斜杠对象路径，并约定 `EVOLUTION` 锚点附提交主题/里程碑轻量 tag。（已落地 `INV-01` / `IF-01` / `T-06`）

#### `EV-02` | 证实 | L1 | 有效·已吸纳 | 2026-12-03 | 关联：`INV-02` / `Non-Goals`
- **锚点**: "Surprisingly, we find that providing context files does not generally improve task success rates, while increasing inference cost by over 20% on average." 且摘要明确指出 "repository overviews, although popular and recommended by model providers, are not helpful"，仅对 "specifying non-standard coding practices" 有效 @ `https://arxiv.org/abs/2602.11988`（语境：Gloaguen et al., ETH Zurich, arXiv:2602.11988v3, 2026-09-29，针对编码 Agent 仓库级上下文文件评测）
- **反例/边界**: 并非所有上下文文件均有害——当文档精准约束非标准工程规则（如本项目特定构建参数、非标准约束）时具备正向价值；负面效应主要来自冗长、泛泛的仓库目录概览与重复常识。
- **基座建议**: `[契合三检：语境符W / 代价不撞Non-Goals与底线 / 粒度直接遵循或降维]` -> 可转正外部规律型 `INV-02` 轻引 `(依据 EV-02)`，据此派生工程裁剪规则：禁止在 `HANDOFF`/`RUNBOOK`/现行设计中生成泛泛全仓概览或囤积废弃旧方案。（已落地 `INV-02` / `Non-Goals`）

#### `EV-03` | 证实 | L1 | 有效·已吸纳 | 2026-12-03 | 关联：`INV-03` / `T-05` / `T-08`
- **锚点**: "Without the sentence, 90.1% of the agents' choices followed the stale file." 与 "The sentence raised the share of choices that follow the code from 4.2% to 91.4%, stopped the rewrites and raised the test pass rate from 89.4% to 100%." @ `https://arxiv.org/abs/2610.30571`（语境：Xu & Wu, arXiv:2610.30571v1, 2026-10-22，40 个 Python 项目、Claude Code 与 Codex CLI 共 320 次运行）
- **反例/边界**: 实证评测范围限定于 40 个 Python 项目及两款特定 Agent CLI，且仅靠单句声明无法替代对分支/脏文件状态的客观检查，仍需搭配只读 `git` 冷启动核对共同闭环。
- **基座建议**: `[契合三检：语境符W / 代价不撞Non-Goals与底线 / 粒度直接遵循或降维]` -> 可转正外部规律型 `INV-03` 轻引 `(依据 EV-03)`，据此派生工程约定：所有受管文档顶部强制内置“代码与 Git 状态优先于过期文档、冲突停手上报”护栏并配入站 `T-05` 核对。（已落地 `INV-03` / `T-05` / `T-08`）

#### `EV-04` | 证实 | L2 | 有效·已吸纳 | 2026-12-03 | 关联：`INV-04` / `T-03` / `T-04`
- **锚点**: Anthropic 工程文章 *Effective harnesses for long-running agents* 指出跨会话编码代理需结合外部进度文件（如 `claude-progress.txt`）、`git log` 核查、单任务增量提交与开工前基线环境核验对抗跨窗口失忆与过早宣称完成 @ `检索综述级 (anthropic.com engineering blog 二次检索汇总)`（语境：仅检索综述级 `L2`，面向多会话自主编码代理工作流）
- **反例/边界**: 裸 `git log` 缺乏变更动机、阻塞原因与失败尝试记录，会导致跨窗口重复踩坑；反之若缺乏单步验证基线约束，代理仍易把局部桩代码误判为已完成；仅作 `L2` 工程实践参考，不冒充 `L1` 外部定律。
- **基座建议**: `[契合三检：语境符W / 代价不撞Non-Goals与底线 / 粒度直接遵循或降维]` -> 归为工程约定型 `INV-04` 标 `(参考 EV-04, L2)`，支撑 `T-03`/`T-04` 保留阻塞与踩坑路径并强制如实记录验证命令结果。（已落地 `INV-04` / `T-03` / `T-04`）

#### `EV-05` | [Outdated / Retracted] | 2026-12-05 | 原静态 `T-10` 硬件叠加层已废弃，升级为 `T-13`/`T-14` 双分区与动态专业记录契约体系，不再内建静态硬件字段

#### `EV-06` | 证实 | L2 | 有效·已吸纳 | 2026-12-03 | 关联：`INV-01` / `T-13`
- **锚点**: 硬件 Git 版本控制实践汇总指出，Altium 等二进制 EDA 文件在 Git 中为不透明 blob，无法执行 3-way 自动合并且频繁提交会迅速膨胀 `.git`；Git LFS 若缺文件锁（`git lfs lock`）易静默覆写、漏 `lfs pull` 会导致构建读到指针失败；部分 EDA 仅打开保存即改写时间戳/UUID 制造假 diff @ `检索综述级 (AllSpice / Hardware Git & LFS 工程实践二次汇总)`（语境：仅检索综述级 `L2`，面向 Altium/KiCad 等 ECAD 与 Git 协作场景）
- **反例/边界**: KiCad 等文本型 S-expression EDA 支持行级版本追踪，但大面积布局布线坐标变更仍难以语义阅读，仍需辅以人工变更摘要与 BOM/ERC·DRC 文本导出件。
- **基座建议**: `[契合三检：语境符W / 代价不撞Non-Goals与底线 / 粒度直接遵循或降维]` -> 归为工程约定参考 `(参考 EV-06, L2)`，支撑二进制设计源文件禁并发 3-way 合并与大体积二进制产物走 `.gitignore`/LFS 护栏。（已落地 `INV-01` / 领域降维地图）

#### `EV-07` | [Superseded by EV-08, EV-09] | 2026-12-05 | 原 `D1–D5` 经验 5 维清单混杂对象/状态/风险属性且缺准入判据，已被 L1 一手实证的 SEBoK/NASA 关键度裁剪+CSA 偏差核算与 PROV 启发三视角取代

#### `EV-08` | 证实 | L1 | 有效·已吸纳 | 2026-12-05 | 关联：`T-14` / `IF-05` / `INV-07`
- **锚点**: SEBoK 配置管理（整合 `ISO/IEC/IEEE 15288:2023` 与 `SAE EIA-649C`）定义裁剪判据："CM activities need to be adjusted to the type of system (hardware, software, service or combination of the above), the system life cycle, and to the system complexity, as well to the type of configuration information to be managed and to their criticality." @ `https://sebokwiki.org/wiki/Configuration_Management`（语境：SEBoK `oldid=79533`，最后编辑 2026-12-04）；NASA 6.5 定义配置状态核算（CSA）追踪 "Status of proposed changes, deviations, and waivers from initiation to implementation" 且明确 "Authorized waivers do not constitute a change to a baseline." @ `https://www.nasa.gov/reference/6-5-configuration-management/`（语境：NASA SE Handbook Sec. 6.5，更新于 2023-07-26）
- **反例/边界**: SEBoK Table 1 显式警示 **Poor Tailoring**（未按项目规模裁剪）与 **Shallow Visibility**（变更控制漏掉受影响学科）；NASA 6.5 网页原文未出现 `"as-built"`/`"as-designed"` 字样（使用 `Product` vs `As-Deployed Baseline` 及 `deviations/waivers`），且 SAE EIA-649 全文为付费标准，本卡严格以 SEBoK 与 NASA 6.5 一手原文为界。
- **基座建议**: `[契合三检：语境符W / 代价不撞Non-Goals与底线 / 粒度直接遵循或降维]` -> 可转正外部标准原则 `(依据 EV-08)`，支撑 `T-14` 关键度五因素裁剪（3–6 个非 Git 受控配置项）、`[偏差待回流]` 非基线核销闭环及按生命周期/关键度动态晋升受控项。（已落地 `T-14` / `IF-05` / `INV-07`）

#### `EV-09` | 证实 | L1 | 有效·已吸纳 | 2026-12-05 | 关联：`T-14` / `IF-05` / `INV-07`
- **锚点**: W3C PROV-DM 原文定义 `Entity`（"a physical, digital, conceptual, or other kind of thing with some fixed aspects"，含 `Plan`）、`Activity`（"something that occurs over a period of time and acts upon or with entities"）与 `Agent`（"something that bears some form of responsibility..."，其子类 `SoftwareAgent` = "running software"），且明文指出 "An agent may be a particular type of entity or activity." @ `https://www.w3.org/TR/prov-dm/`（语境：W3C Recommendation 2013-04-30，Sec. 2.1 / 2.2 / 5.1 / 5.3）
- **反例/边界**: PROV-DM 正文并未定义 `"hardware"` 或 `"tool"` 专类，且 `Agent` 与 `Entity` 并非严格互斥，严禁将硬件/运行载体曲解为 PROV-DM 官方互斥 `Agent` 类。
- **基座建议**: `[契合三检：语境符W / 代价不撞Non-Goals与底线 / 粒度直接遵循或降维]` -> 可轻引 `(依据 EV-09)` 并在基座中诚实界定为受 W3C PROV-DM 启发的工程防漏三视角检视镜（外部产物与计划 / 运行载体与软件工具 / 执行条件与实证含负结果，不强凑满三类）。（已落地 `T-14` / `IF-05` / `INV-07`）

> **底线重申**: 禁止搜索综述冒充 `L1`、禁止硬事实向下滑坡逃避 `L1`、禁止 `边界/权衡` 越级支撑外部规律型 `INV`、禁止循环转述算独立印证、禁止不可达误判 `证伪`、禁止留失效旧卡正文串扰注意力、禁止越界改基座正文。
