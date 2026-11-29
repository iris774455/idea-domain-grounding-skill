# idea-domain-grounding 归档包使用说明

> **安装警示**：导入运行态技能库时**仅导入 `runtime/` 目录**（含 `SKILL.md` 与 `references/deepening-guide.md`）；**严禁**将本归档整包或 `dev-context/` 导入技能库。

## 目录结构

- `runtime/`：运行态技能目录（安装与分发唯一入口），采用一层直链渐进披露：
  - `runtime/SKILL.md`：主技能入口（早期单文件主流程、核心判断、两阶段取证与独立安装降级底线）。
  - `runtime/references/deepening-guide.md`：深化期治理细则与 L0/L1 模板，仅在命中 `TRG-01..03` 升级或修订既有 L0/L1 时按需加载。
- `dev-context/`：开发态基座（L0 路由地图 + 3 份 L1 领域子文档 + 证据账本 `idea-domain-grounding-evidence.md`），仅用于本技能迭代维护与独立回归核验，按单切片隔离原则按需挂载。
