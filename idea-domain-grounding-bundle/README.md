# idea-domain-grounding 归档包使用说明

> **安装警示**：导入运行态技能库时**仅导入 [`runtime/`](runtime/) 目录**（含 `SKILL.md` 与 `references/deepening-guide.md`，复制到 AI 工具 `skills/` 后建议重命名为 `idea-domain-grounding/`）；切勿将 `dev-context/` 混入运行态技能库。**欢迎直接使用 `dev-context/` 中的基座文件接续开发与二次定制。**

## 目录分工

- [`runtime/`](runtime/)：运行态技能目录（安装与分发唯一入口），采用一层直链渐进披露：
  - `runtime/SKILL.md`：主技能入口（早期单文件主流程、伪清晰拦截与微标本/Spike-First、两阶段取证与独立安装降级底线）。
  - `runtime/references/deepening-guide.md`：深化期治理细则、L0/L1 模板与 P0 非回归独立核验规范，仅命中 `TRG-01..03` 升级或修订既有 L0/L1 时按需加载。
- `dev-context/`：开发态基座（L0 路由地图 + 3 份 L1 领域子文档 + 证据账本 `idea-domain-grounding-evidence.md` + 决策挂起账本 `idea-domain-grounding-decisions.md`），用于本技能迭代维护、接续开发与独立回归核验，按单切片隔离原则按需挂载。
