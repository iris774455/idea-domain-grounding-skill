# idea-domain-grounding 归档包使用说明

> **安装警示**：导入运行态技能库时**仅导入 [`runtime/`](runtime/) 目录**（含 `SKILL.md`、`references/templates.md`、`references/deepening-guide.md` 与零依赖 `scripts/validate_grounding.py`，复制到 AI 工具 `skills/` 后建议重命名为 `idea-domain-grounding/`）；切勿将 `dev-context/` 混入运行态技能库。**欢迎直接使用 `dev-context/` 中的基座文件接续开发与二次定制。**

## 目录分工

- [`runtime/`](runtime/)：运行态技能目录（安装与分发唯一入口），采用一层直链渐进披露：
  - `runtime/SKILL.md`：主技能入口（双文件判层 `*-truth.md` + 二态 `*-route.md`、常驻轻量态势自检、显式换轨清场、微标本/Spike-First、两阶段取证与独立安装降级底线）。
  - `runtime/references/templates.md`：早期双文件模板（含黑盒对比标尺）、显式换轨重生 5 步闭环（含新旧同尺裁决与三因退场）及旧单文件兼容口径，按需加载。
  - `runtime/references/deepening-guide.md`：深化期治理细则、L0/L1 模板（升格自动收编早期双文件防双写，换轨一键退回双文件重生）与脚本+四维独立核验规范，仅命中 `TRG-01..03` 且过升格三闸时按需加载。
  - `runtime/scripts/validate_grounding.py`：零第三方依赖 Python 静态校验脚本（支持早期双文件、深化期 L0/L1、`--skill-root` 单技能与 `--suite-root` 全五件套校验；无 Python 时自动回退纯 Markdown 自检）。
- `dev-context/`：开发态基座（L0 路由地图 + 3 份 L1 领域子文档 + 证据账本 `idea-domain-grounding-evidence.md` + 决策挂起账本 `idea-domain-grounding-decisions.md`），用于本技能迭代维护、接续开发与独立回归核验，按单切片隔离原则按需挂载。
