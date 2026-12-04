# idea-domain-grounding 开发态基座归档说明

> **安装警示**：本目录仅保留套件自身迭代用的开发态基座 `dev-context/`；**运行态分发唯一入口已统一收口至仓库根目录 [`../skills/idea-domain-grounding/`](../skills/idea-domain-grounding/)**，切勿将 `dev-context/` 导入 AI 技能库。

## 目录分工

- [`../skills/idea-domain-grounding/`](../skills/idea-domain-grounding/)：运行态技能目录（唯一真相源，兼容 `npx skills add` 与插件直装）：
  - `SKILL.md`：主技能入口（早期单文件主流程、伪清晰拦截与微标本/Spike-First、两阶段取证与独立安装降级底线）。
  - `references/deepening-guide.md`：深化期治理细则、L0/L1 模板与 P0 非回归独立核验规范，仅命中 `TRG-01..03` 升级或修订既有 L0/L1 时按需加载。
- `dev-context/`：开发态基座（L0 路由地图 + 3 份 L1 领域子文档 + 证据账本 `idea-domain-grounding-evidence.md` + 决策挂起账本 `idea-domain-grounding-decisions.md`），仅用于本技能迭代维护与独立回归核验。
