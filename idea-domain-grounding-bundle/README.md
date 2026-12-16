# idea-domain-grounding 归档包使用说明

> **安装警示**：导入运行态技能库时**仅导入 [`runtime/`](runtime/) 目录**（含 `SKILL.md`、`references/templates.md`、`references/deepening-guide.md` 与零依赖 `scripts/validate_grounding.py`，复制到 AI 工具 `skills/` 后建议重命名为 `idea-domain-grounding/`）；切勿将 `dev-context/` 混入运行态技能库。**欢迎直接使用 `dev-context/` 中的基座文件接续开发与二次定制。**

## 目录分工

- [`runtime/`](runtime/)：运行态技能目录（安装与分发唯一入口），采用一层直链渐进披露：
  - `runtime/SKILL.md`：主技能入口（双层三态 `*-truth.md` + `*-route.md`、领域全景交叉、方案综合 4 锚点与按势三选一首步、按可逆性分层的人机决策权限、可选极薄 `AGENTS.md` 常驻壳、两阶段取证与单装降级底线）。
  - `runtime/references/templates.md`：双文件三态模板（`Hard Non-Goals` / `Deferred` 附重访条件 / 条件 `NR-xx`）、可选 ≤25 行 `AGENTS.md` 常驻壳、留任黑盒裁判换轨概览与旧单文件兼容口径，按需加载。
  - `runtime/references/deepening-guide.md`：深化期治理细则、L0/L1 模板（过三闸自主收编早期双文件防双写，换轨一键退回双文件）与脚本+四维独立核验规范，按需加载。
  - `runtime/scripts/validate_grounding.py`：零第三方依赖 Python 静态校验脚本（支持早期双文件、深化期 L0/L1、`--skill-root`、`--suite-root` 五件套全量及可选 `--agents-md` 常驻壳预算、`--handoff-md` 运行态一致性与 `.git` 基线校验；无 Python 自动回退纯 Markdown 自检）。
- `dev-context/`：开发态基座（L0 路由地图 + 3 份 L1 领域子文档 + 证据账本 `idea-domain-grounding-evidence.md` + 决策挂起账本 `idea-domain-grounding-decisions.md`），用于本技能迭代维护、接续开发与独立回归核验，按单切片隔离原则按需挂载。
