#!/usr/bin/env python3
"""Deterministic static validator for idea-domain-grounding artifacts and skill bundles.

Zero third-party dependencies (Python 3.9+ stdlib only). Non-interactive, UTF-8 safe.
Automates mechanical checks (budgets, structure, read-only YAML block, ID/EV bidirectional
references, anti-boilerplate checks, and skill dev->runtime sync) so independent read-only
LLM reviewers can focus solely on P0 semantic non-regression and contract quality.
"""

from __future__ import annotations

import argparse
import io
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

# Ensure UTF-8 stdout/stderr on Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


@dataclass
class Issue:
    dimension: str
    severity: str  # FAIL | WARN
    file: str
    line: Optional[int]
    message: str


@dataclass
class Report:
    target: str
    dimensions: Dict[str, str] = field(default_factory=dict)  # PASS | FAIL | WARN | UNVERIFIED
    issues: List[Issue] = field(default_factory=list)
    metrics: Dict[str, Dict[str, int]] = field(default_factory=dict)

    def add(self, dimension: str, severity: str, file: str, line: Optional[int], message: str) -> None:
        self.issues.append(Issue(dimension, severity, file, line, message))

    def finalize_dimensions(self, ordered_dims: List[str]) -> None:
        ordered: Dict[str, str] = {}
        for d in ordered_dims:
            if d in self.dimensions:
                ordered[d] = self.dimensions[d]
                continue
            dim_issues = [i for i in self.issues if i.dimension == d]
            if any(i.severity == "FAIL" for i in dim_issues):
                ordered[d] = "FAIL"
            elif any(i.severity == "WARN" for i in dim_issues):
                ordered[d] = "WARN"
            else:
                ordered[d] = "PASS"
        self.dimensions = ordered

    @property
    def has_fail(self) -> bool:
        return any(v == "FAIL" for v in self.dimensions.values())


def read_text(path: Path) -> Tuple[str, List[str]]:
    raw = path.read_text(encoding="utf-8-sig")
    lines = raw.splitlines()
    normalized = "\n".join(lines)
    return normalized, lines


def expand_id_ranges(text: str) -> Set[str]:
    """Extract IDs like IF-01, INV-03 and expand ranges like `INV-03`–`INV-06` or INV-01..04."""
    clean = strip_md(text)
    found: Set[str] = set()
    # Range patterns: PREFIX-01–PREFIX-04 / PREFIX-01..04 / PREFIX-01-04
    range_pat = re.compile(
        r"\b(T|IF|INV|ACT(?:-[A-Z]+)?|GC(?:-[A-Z]+)?|EV|DEC|PEND|SPEC|TRG|NR)-(\d{2})"
        r"(?:\s*(?:–|—|-|\.\.|至|到)\s*(?:\1-)?(\d{2}))\b"
    )
    for m in range_pat.finditer(clean):
        prefix, start_s, end_s = m.group(1), m.group(2), m.group(3)
        start, end = int(start_s), int(end_s)
        if 0 <= start <= end <= 99:
            for n in range(start, end + 1):
                found.add(f"{prefix}-{n:02d}")
    # Single IDs
    single_pat = re.compile(
        r"\b(T|IF|INV|ACT(?:-[A-Z]+)?|GC(?:-[A-Z]+)?|EV|DEC|PEND|SPEC|TRG|NR)-(\d{2})\b"
    )
    for m in single_pat.finditer(clean):
        found.add(f"{m.group(1)}-{m.group(2)}")
    return found


def strip_md(s: str) -> str:
    return re.sub(r"[`*_~]", "", s).strip()


def find_section_range(lines: List[str], heading_prefix: str) -> Optional[Tuple[int, int]]:
    start = None
    for idx, line in enumerate(lines):
        if re.match(rf"^##\s+{re.escape(heading_prefix)}", line.strip()):
            start = idx
            break
    if start is None:
        return None
    end = len(lines)
    for idx in range(start + 1, len(lines)):
        if re.match(r"^##\s+", lines[idx].strip()):
            end = idx
            break
    return start, end


def parse_readonly_yaml(lines: List[str]) -> Tuple[Optional[int], Optional[int], Dict[str, object]]:
    """Locate the read-only YAML block and parse slice_meta + golden_cases without PyYAML."""
    block_start = None
    block_end = None
    for i, line in enumerate(lines):
        if re.match(r"^```ya?ml\s*$", line.strip(), re.IGNORECASE):
            for j in range(i + 1, len(lines)):
                if lines[j].strip() == "```":
                    segment = "\n".join(lines[i + 1 : j])
                    if "READ-ONLY CONTRACT BLOCK" in segment or "golden_cases" in segment:
                        block_start, block_end = i, j
                    break
    if block_start is None or block_end is None:
        return None, None, {}

    body = lines[block_start + 1 : block_end]
    data: Dict[str, object] = {
        "has_marker": any("READ-ONLY CONTRACT BLOCK" in l for l in body),
        "active_core_domains": [],
        "locked_refs": [],
        "golden_cases": [],
    }
    cases: List[Dict[str, str]] = []
    cur_case: Optional[Dict[str, str]] = None
    for l in body:
        s = l.strip()
        if not s or s.startswith("#"):
            continue
        m_dom = re.match(r"^active_core_domains\s*:\s*\[(.*)\]\s*$", s)
        if m_dom:
            data["active_core_domains"] = [
                x.strip().strip("\"'") for x in m_dom.group(1).split(",") if x.strip()
            ]
            continue
        m_lock = re.match(r"^locked_refs\s*:\s*\[(.*)\]\s*$", s)
        if m_lock:
            data["locked_refs"] = [
                x.strip().strip("\"'") for x in m_lock.group(1).split(",") if x.strip()
            ]
            continue
        m_id = re.match(r"^-\s*id\s*:\s*(.+)$", s)
        if m_id:
            if cur_case is not None:
                cases.append(cur_case)
            cur_case = {"id": m_id.group(1).strip().strip("\"'")}
            continue
        if cur_case is not None:
            m_kv = re.match(r"^(input|expected|forbidden)\s*:\s*(.*)$", s)
            if m_kv:
                cur_case[m_kv.group(1)] = m_kv.group(2).strip().strip("\"'")
    if cur_case is not None:
        cases.append(cur_case)
    data["golden_cases"] = cases
    return block_start, block_end, data


def _check_route_file(route_path: Path, report: Report, ev_refs_from_docs: Dict[str, Set[str]]) -> None:
    r_text, r_lines = read_text(route_path)
    report.metrics[route_path.name] = {
        "lines": len(r_lines),
        "chars": len(r_text),
        "max_line": max((len(l) for l in r_lines), default=0),
    }
    if len(r_lines) > 120:
        report.add("结构与预算", "FAIL", route_path.name, None, f"路线卡行数 {len(r_lines)} 超出硬上限 120 行。")
    if len(r_text) > 4000:
        report.add("结构与预算", "FAIL", route_path.name, None, f"路线卡字数 {len(r_text)} 超出 4,000 硬拦截。")
    elif len(r_text) > 3500:
        report.add("结构与预算", "WARN", route_path.name, None, f"路线卡字数 {len(r_text)} 触发 3,500 软提醒（未超 4,000 硬限）。")
    for idx, l in enumerate(r_lines, 1):
        if len(l) > 150:
            report.add("结构与预算", "WARN", route_path.name, idx, f"单行长度 {len(l)} 字 (>150 字长墙提醒)。")
    head = "\n".join(r_lines[:12])
    if not ("探索暂定" in head or "已锁定" in head):
        report.add("结构与预算", "FAIL", route_path.name, 1, "现行路线卡顶部缺少二态状态标签（`探索暂定` 或 `已锁定`）。")
    seen_route_ids: Set[str] = set()
    for idx, line in enumerate(r_lines, 1):
        m_inv = re.match(r"^\s*-\s*(?:\*\*)?\[?.*?(INV-\d{2})`?(?:\*\*)?", line)
        if m_inv:
            rid = m_inv.group(1)
            if rid in seen_route_ids:
                report.add("交叉引用", "FAIL", route_path.name, idx, f"路线卡编号 {rid} 重复定义。")
            seen_route_ids.add(rid)
            for ev in re.findall(r"\bEV-\d{2}\b", line):
                ev_refs_from_docs.setdefault(ev, set()).add(rid)
        m_if = re.match(r"^\s*-\s*(?:\*\*)?\[?.*?(IF-\d{2})`?(?:\*\*)?", line)
        if m_if:
            rid = m_if.group(1)
            if rid in seen_route_ids:
                report.add("交叉引用", "FAIL", route_path.name, idx, f"路线卡编号 {rid} 重复定义。")
            seen_route_ids.add(rid)
            for ev in re.findall(r"\bEV-\d{2}\b", line):
                ev_refs_from_docs.setdefault(ev, set()).add(rid)
        if line.strip().startswith("|"):
            for ev in re.findall(r"\bEV-\d{2}\b", line):
                ev_refs_from_docs.setdefault(ev, set()).add(f"{route_path.name}:L{idx}")
    sec_def = find_section_range(r_lines, "5.")
    if sec_def and ("暂不做" in r_lines[sec_def[0]] or "Deferred" in r_lines[sec_def[0]]):
        for i in range(sec_def[0] + 1, sec_def[1]):
            s = r_lines[i].strip()
            if s.startswith("- ") and not re.search(r"(重访|条件|当|里程碑|指标|约束)", s):
                report.add(
                    "防照抄与格式",
                    "WARN",
                    route_path.name,
                    i + 1,
                    "Deferred（本阶段暂不做）条目建议附 1 句明确重访触发条件，防止沦为僵尸清单。",
                )


def _check_evidence_and_decisions(
    ev_files: List[Path],
    dec_files: List[Path],
    ev_refs_from_docs: Dict[str, Set[str]],
    report: Report,
) -> None:
    if ev_files:
        ev_path = ev_files[0]
        ev_text, ev_lines = read_text(ev_path)
        report.metrics[ev_path.name] = {
            "lines": len(ev_lines),
            "chars": len(ev_text),
            "max_line": max((len(l) for l in ev_lines), default=0),
        }

        index_map: Dict[str, Tuple[int, Set[str]]] = {}
        card_map: Dict[str, Tuple[int, Set[str], str]] = {}

        for idx, line in enumerate(ev_lines, 1):
            s = line.strip()
            if s.startswith("|") and re.search(r"\bEV-\d{2}\b", s):
                cells = [c.strip() for c in s.strip("|").split("|")]
                if len(cells) >= 6:
                    m_ev = re.search(r"\b(EV-\d{2})\b", cells[0])
                    if m_ev:
                        ev_id = m_ev.group(1)
                        if ev_id in index_map:
                            report.add("交叉引用", "FAIL", ev_path.name, idx, f"证据索引表 {ev_id} 重复。")
                        rel_ids = expand_id_ranges(cells[1])
                        if re.search(r"(^|[\s/`])W([\s/`]|$)", cells[1]):
                            rel_ids.add("W")
                        index_map[ev_id] = (idx, rel_ids)

        cur_ev: Optional[Tuple[str, int, Set[str], List[str]]] = None
        for idx, line in enumerate(ev_lines, 1):
            m_card = re.match(r"^####\s+`?(EV-\d{2})`?\s*\|(.*)$", line.strip())
            if m_card:
                if cur_ev:
                    card_map[cur_ev[0]] = (cur_ev[1], cur_ev[2], "\n".join(cur_ev[3]))
                ev_id = m_card.group(1)
                rest = m_card.group(2)
                if "[Superseded" in rest or "[Outdated" in rest:
                    cur_ev = None
                    continue
                rel_ids = expand_id_ranges(rest)
                if re.search(r"(^|[\s,`/：:])W([\s,`]|$)", rest):
                    rel_ids.add("W")
                cur_ev = (ev_id, idx, rel_ids, [line])
            elif cur_ev is not None:
                if line.strip().startswith(">") and "底线重申" in line:
                    card_map[cur_ev[0]] = (cur_ev[1], cur_ev[2], "\n".join(cur_ev[3]))
                    cur_ev = None
                else:
                    cur_ev[3].append(line)
        if cur_ev:
            card_map[cur_ev[0]] = (cur_ev[1], cur_ev[2], "\n".join(cur_ev[3]))

        for ev_id, (idx_line, idx_ids) in sorted(index_map.items()):
            if ev_id in card_map:
                c_line, c_ids, c_body = card_map[ev_id]
                if idx_ids != c_ids:
                    report.add(
                        "交叉引用",
                        "FAIL",
                        ev_path.name,
                        idx_line,
                        f"{ev_id} 索引表关联项 {sorted(idx_ids)} 与卡片头(L{c_line}) {sorted(c_ids)} 不一致。",
                    )
                if "基座建议" not in c_body:
                    report.add("防照抄与格式", "FAIL", ev_path.name, c_line, f"{ev_id} 缺少 `基座建议` 栏。")
                else:
                    if (
                        "语境符W / 代价不撞Non-Goals与底线 / 粒度直接遵循或降维" in c_body
                        or "直接遵循或降维" in c_body
                        or "语境=<" in c_body
                        or "代价=<" in c_body
                        or "粒度=<" in c_body
                    ):
                        report.add(
                            "防照抄与格式",
                            "FAIL",
                            ev_path.name,
                            c_line,
                            f"{ev_id} 的 `基座建议` 疑似原样照抄三检占位模板（未逐项写出具体判断）。",
                        )

        for ev_id, refs in sorted(ev_refs_from_docs.items()):
            if ev_id not in index_map:
                report.add("交叉引用", "FAIL", ev_path.name, None, f"基座引用了 {ev_id}（{sorted(refs)}），但证据账本索引表缺失该卡。")
                continue
            idx_line, idx_ids = index_map[ev_id]
            structural_refs = {r for r in refs if not r.endswith(".md") and ":L" not in r}
            missing_refs = sorted(structural_refs - idx_ids)
            if missing_refs:
                report.add(
                    "交叉引用",
                    "FAIL",
                    ev_path.name,
                    idx_line,
                    f"{ev_id} 索引表漏标反向引用项：{missing_refs}（基座中已引用本卡）。",
                )

    if dec_files:
        dec_path = dec_files[0]
        dec_text, dec_lines = read_text(dec_path)
        report.metrics[dec_path.name] = {
            "lines": len(dec_lines),
            "chars": len(dec_text),
            "max_line": max((len(l) for l in dec_lines), default=0),
        }
        if not ("现行代码" in dec_text and ("停手上报" in dec_text or "上报" in dec_text)):
            report.add("结构与预算", "FAIL", dec_path.name, 3, "决策账本缺少“以现行代码为准、冲突停手上报”防盲从护栏。")
        if "不入运行态" not in dec_text:
            report.add("结构与预算", "WARN", dec_path.name, 3, "决策账本建议显式声明“不入运行态”。")


def check_grounding_dir(grounding_dir: Path, report: Report) -> None:
    md_files = sorted(grounding_dir.glob("*.md"))
    map_files = [f for f in md_files if f.name.endswith("-map.md")]
    truth_files = [f for f in md_files if f.name.endswith("-truth.md")]
    route_files = [f for f in md_files if f.name.endswith("-route.md")]
    brief_files = [f for f in md_files if f.name.endswith(("-problem-brief.md", "-shard-brief.md"))]
    ev_files = [f for f in md_files if f.name.endswith("-evidence.md")]
    dec_files = [f for f in md_files if f.name.endswith("-decisions.md")]
    legacy_stubs = [f for f in md_files if f.name.endswith("-domain-context.md")]
    non_l1 = set(map_files + truth_files + route_files + brief_files + ev_files + dec_files + legacy_stubs)

    # Early dual-layer mode (*-truth.md + *-route.md without L0 *-map.md)
    if not map_files and (truth_files or route_files):
        ev_refs_from_docs: Dict[str, Set[str]] = {}
        if not truth_files:
            report.add("结构与预算", "FAIL", str(grounding_dir), None, "检测到路线卡 (*-route.md) 但缺少稳固真值基座 (*-truth.md)。")
        else:
            t_path = truth_files[0]
            t_text, t_lines = read_text(t_path)
            report.metrics[t_path.name] = {
                "lines": len(t_lines),
                "chars": len(t_text),
                "max_line": max((len(l) for l in t_lines), default=0),
            }
            if len(t_lines) > 120:
                report.add("结构与预算", "FAIL", t_path.name, None, f"真值基座行数 {len(t_lines)} 超出硬上限 120 行。")
            if len(t_text) > 4000:
                report.add("结构与预算", "FAIL", t_path.name, None, f"真值基座字数 {len(t_text)} 超出 4,000 硬拦截。")
            elif len(t_text) > 3500:
                report.add("结构与预算", "WARN", t_path.name, None, f"真值基座字数 {len(t_text)} 触发 3,500 软提醒。")
            for idx, l in enumerate(t_lines, 1):
                if len(l) > 150:
                    report.add("结构与预算", "WARN", t_path.name, idx, f"单行长度 {len(l)} 字 (>150 字长墙提醒)。")
            if not ("负结果" in t_text or "踩坑" in t_text):
                report.add("结构与预算", "WARN", t_path.name, None, "真值基座建议保留「已踩坑/已证伪负结果」节供换轨无损继承。")
            sec2_t = find_section_range(t_lines, "2.")
            seen_t_ids: Set[str] = set()
            if sec2_t:
                for i in range(sec2_t[0] + 1, sec2_t[1]):
                    line = t_lines[i]
                    if "[Deprecated]" in line:
                        continue
                    m_t = re.search(r"\b(T-\d{2})\b", line)
                    if m_t:
                        tid = m_t.group(1)
                        if tid in seen_t_ids:
                            report.add("交叉引用", "FAIL", t_path.name, i + 1, f"真值基座术语编号 {tid} 重复定义。")
                        seen_t_ids.add(tid)
                        if not re.search(r"(非|不是|勿|而非|不等|区分|排歧)", line):
                            report.add("防照抄与格式", "WARN", t_path.name, i + 1, f"真值基座术语 {tid} 建议补齐排歧锚点。")
            sec1 = find_section_range(t_lines, "1.")
            if sec1:
                in_w = False
                for i in range(sec1[0] + 1, sec1[1]):
                    line = t_lines[i]
                    if "(W)" in line or "外部前提" in line:
                        in_w = True
                    elif re.match(r"^\s*-\s*\*\*", line) and "外部前提" not in line:
                        in_w = False
                    if in_w:
                        for ev in re.findall(r"\bEV-\d{2}\b", line):
                            ev_refs_from_docs.setdefault(ev, set()).add("W")
            for line in t_lines:
                m_inv = re.match(r"^\s*-\s*(?:\*\*)?\[?.*?(INV-\d{2})`?(?:\*\*)?", line)
                if m_inv:
                    for ev in re.findall(r"\bEV-\d{2}\b", line):
                        ev_refs_from_docs.setdefault(ev, set()).add(m_inv.group(1))
                m_nr = re.match(r"^\s*-\s*(?:\*\*)?\[?.*?(NR-\d{2})`?(?:\*\*)?", line)
                if m_nr:
                    for ev in re.findall(r"\bEV-\d{2}\b", line):
                        ev_refs_from_docs.setdefault(ev, set()).add(m_nr.group(1))

        if not route_files:
            report.add("结构与预算", "FAIL", str(grounding_dir), None, "检测到稳固真值基座 (*-truth.md) 但缺少现行路线卡 (*-route.md)。")
        else:
            _check_route_file(route_files[0], report, ev_refs_from_docs)

        _check_evidence_and_decisions(ev_files, dec_files, ev_refs_from_docs, report)
        return

    if map_files:
        project_slug = map_files[0].name[: -len("-map.md")]
        l1_files = [
            f for f in md_files
            if f not in non_l1 and f.name.startswith(f"{project_slug}-domain-")
        ]
    else:
        l1_files = [f for f in md_files if f not in non_l1 and "-domain-" in f.name]

    if truth_files and map_files:
        for tf in truth_files:
            report.add(
                "结构与预算",
                "FAIL",
                tf.name,
                1,
                "深化期目录同时存在 L0 (*-map.md) 与早期真值基座 (*-truth.md)，构成双真值源风险；升格深化期须并入 L0 后清理旧 *-truth.md。",
            )

    if route_files and map_files:
        for rf in route_files:
            report.add(
                "结构与预算",
                "FAIL",
                rf.name,
                1,
                "深化期目录同时存在 L0 (*-map.md) 与早期路线卡 (*-route.md)，构成路线字段双写风险；升格深化期须自动收编入 L0/L1 并清理旧 *-route.md（换轨时再退回双文件）。",
            )

    if legacy_stubs and map_files:
        for stub in legacy_stubs:
            report.add(
                "结构与预算",
                "WARN",
                stub.name,
                1,
                "深化期目录中残留旧入口存根文件，建议确认是否需要保留或清理防误读。",
            )

    if not map_files:
        report.add("结构与预算", "FAIL", str(grounding_dir), None, "未找到 L0 路由地图 (*-map.md) 或双文件基座 (*-truth.md + *-route.md)。")
        return

    map_path = map_files[0]
    map_text, map_lines = read_text(map_path)
    report.metrics[map_path.name] = {
        "lines": len(map_lines),
        "chars": len(map_text),
        "max_line": max((len(l) for l in map_lines), default=0),
    }

    # --- D1: L0 budgets ---
    if len(map_lines) > 100:
        report.add("结构与预算", "FAIL", map_path.name, None, f"L0 行数 {len(map_lines)} 超出硬上限 100 行。")
    if len(map_text) > 4000:
        report.add("结构与预算", "FAIL", map_path.name, None, f"L0 字数 {len(map_text)} 超出 4,000 硬拦截。")
    elif len(map_text) > 3500:
        report.add("结构与预算", "WARN", map_path.name, None, f"L0 字数 {len(map_text)} 触发 3,500 软提醒（未超 4,000 硬限）。")
    for idx, l in enumerate(map_lines, 1):
        if len(l) > 150:
            report.add("结构与预算", "WARN", map_path.name, idx, f"单行长度 {len(l)} 字 (>150 字长墙提醒)。")

    # --- L0 Terms (T-xx) disambiguation & duplicate check ---
    sec2 = find_section_range(map_lines, "2.")
    l0_t_ids: List[str] = []
    t_no_disambig: List[str] = []
    if sec2:
        for i in range(sec2[0] + 1, sec2[1]):
            line = map_lines[i]
            if "[Deprecated]" in line:
                continue
            m_t = re.search(r"\b(T-\d{2})\b", line)
            if m_t:
                tid = m_t.group(1)
                if tid in l0_t_ids:
                    report.add("交叉引用", "FAIL", map_path.name, i + 1, f"术语编号 {tid} 重复定义。")
                l0_t_ids.append(tid)
                if not re.search(r"(非|不是|勿|而非|不等|区分|仅列为|排歧)", line):
                    t_no_disambig.append(f"{tid}(L{i+1})")
        if l0_t_ids and len(t_no_disambig) > len(l0_t_ids) / 2:
            report.add(
                "防照抄与格式",
                "FAIL",
                map_path.name,
                sec2[0] + 1,
                f"L0 术语表多数词条缺少排歧锚点（非什么/勿混淆为）：{', '.join(t_no_disambig)}。",
            )
        elif t_no_disambig:
            report.add(
                "防照抄与格式",
                "WARN",
                map_path.name,
                sec2[0] + 1,
                f"部分 L0 术语建议补齐排歧锚点：{', '.join(t_no_disambig)}。",
            )

    # --- L0 Interfaces (IF-xx) mapping arrow & INV-xx list ---
    sec3 = find_section_range(map_lines, "3.")
    l0_if_ids: List[str] = []
    l0_inv_ids: List[str] = []
    ev_refs_from_docs: Dict[str, Set[str]] = {}

    def record_ev_ref(ev_id: str, owner_id: str) -> None:
        ev_refs_from_docs.setdefault(ev_id, set()).add(owner_id)

    # Scan L0 section 1 for W references to EV-xx
    sec1 = find_section_range(map_lines, "1.")
    if sec1:
        for i in range(sec1[0] + 1, sec1[1]):
            line = map_lines[i]
            if "(W)" in line or "外部前提" in line:
                for ev in re.findall(r"\bEV-\d{2}\b", line):
                    record_ev_ref(ev, "W")

    if sec3:
        for i in range(sec3[0] + 1, sec3[1]):
            line = map_lines[i]
            m_if = re.match(r"^\s*-\s*(?:\*\*)?`?(IF-\d{2})`?(?:\*\*)?", line)
            if m_if:
                if_id = m_if.group(1)
                if if_id in l0_if_ids:
                    report.add("交叉引用", "FAIL", map_path.name, i + 1, f"接口编号 {if_id} 重复定义。")
                l0_if_ids.append(if_id)
                if not re.search(r"(->|<->|→|↔)", line):
                    report.add(
                        "防照抄与格式",
                        "FAIL",
                        map_path.name,
                        i + 1,
                        f"{if_id} 未写成 `<域A概念> -> <域B概念>` 映射格式（疑似纯流程分流话术）。",
                    )
                for ev in re.findall(r"\bEV-\d{2}\b", line):
                    record_ev_ref(ev, if_id)
            m_inv = re.match(r"^\s*-\s*(?:\*\*)?`?(INV-\d{2})`?(?:\*\*)?", line)
            if m_inv:
                inv_id = m_inv.group(1)
                if inv_id in l0_inv_ids:
                    report.add("交叉引用", "FAIL", map_path.name, i + 1, f"硬约束编号 {inv_id} 重复定义。")
                l0_inv_ids.append(inv_id)
                for ev in re.findall(r"\bEV-\d{2}\b", line):
                    record_ev_ref(ev, inv_id)

    # --- L0 Route table (section 4) ---
    sec4 = find_section_range(map_lines, "4.")
    route_locks: Dict[str, Set[str]] = {}
    if sec4:
        for i in range(sec4[0] + 1, sec4[1]):
            line = map_lines[i].strip()
            if not line.startswith("|") or re.match(r"^\|\s*:?---", line):
                continue
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) >= 3:
                m_file = re.search(r"([a-z0-9][a-z0-9_-]*-domain-[a-z0-9_-]+\.md)", cells[1])
                if m_file:
                    fname = m_file.group(1)
                    locks = {x for x in expand_id_ranges(cells[2]) if x.startswith(("IF-", "INV-"))}
                    route_locks[fname] = locks

    # --- Check L1 files ---
    all_act_ids: Dict[str, str] = {}
    all_gc_ids: Dict[str, str] = {}
    inv_owners: Dict[str, List[str]] = {}
    l1_body_cache: Dict[str, Tuple[List[str], Set[str], Set[str]]] = {}

    for l1_path in l1_files:
        l1_text, l1_lines = read_text(l1_path)
        report.metrics[l1_path.name] = {
            "lines": len(l1_lines),
            "chars": len(l1_text),
            "max_line": max((len(l) for l in l1_lines), default=0),
        }

        if len(l1_lines) > 80:
            report.add("结构与预算", "FAIL", l1_path.name, None, f"L1 行数 {len(l1_lines)} 超出硬上限 80 行。")
        if len(l1_text) > 4000:
            report.add("结构与预算", "FAIL", l1_path.name, None, f"L1 字数 {len(l1_text)} 超出 4,000 硬拦截。")
        elif len(l1_text) > 3500:
            report.add("结构与预算", "WARN", l1_path.name, None, f"L1 字数 {len(l1_text)} 触发 3,500 软提醒（未超 4,000 硬限）。")
        for idx, l in enumerate(l1_lines, 1):
            if len(l) > 150:
                report.add("结构与预算", "WARN", l1_path.name, idx, f"单行长度 {len(l)} 字 (>150 字长墙提醒)。")
            if re.match(r"^#{2,4}\s+2\.\d+", l.strip()):
                report.add("结构与预算", "FAIL", l1_path.name, idx, "L1 第 2 节禁止 2.1/2.2 子节。")

        # L1 section 2 table row count <= 6
        l1_sec2 = find_section_range(l1_lines, "2.")
        sec2_text = ""
        if l1_sec2:
            table_rows = 0
            in_table = False
            for i in range(l1_sec2[0] + 1, l1_sec2[1]):
                s = l1_lines[i].strip()
                sec2_text += s + "\n"
                if s.startswith("|"):
                    if re.match(r"^\|\s*:?---", s):
                        in_table = True
                        continue
                    if in_table:
                        table_rows += 1
            if table_rows > 6:
                report.add("结构与预算", "FAIL", l1_path.name, l1_sec2[0] + 1, f"L1 机制表 {table_rows} 行超出 ≤6 行上限。")
            elif table_rows == 0:
                report.add("结构与预算", "FAIL", l1_path.name, l1_sec2[0] + 1, "L1 第 2 节缺少机制表。")

        # L1 section 3 ACT-xx triple contract check
        l1_sec3 = find_section_range(l1_lines, "3.")
        sec3_text = ""
        if l1_sec3:
            act_blocks: List[Tuple[str, int, str]] = []
            cur_act: Optional[Tuple[str, int, List[str]]] = None
            for i in range(l1_sec3[0] + 1, l1_sec3[1]):
                line = l1_lines[i]
                sec3_text += line + "\n"
                m_act = re.match(r"^\s*-\s*(?:\*\*)?`?(ACT(?:-[A-Z]+)?-\d{2})`?", line)
                if m_act:
                    if cur_act:
                        act_blocks.append((cur_act[0], cur_act[1], "\n".join(cur_act[2])))
                    cur_act = (m_act.group(1), i + 1, [line])
                elif cur_act:
                    cur_act[2].append(line)
            if cur_act:
                act_blocks.append((cur_act[0], cur_act[1], "\n".join(cur_act[2])))

            if not act_blocks:
                report.add("结构与预算", "FAIL", l1_path.name, l1_sec3[0] + 1, "L1 第 3 节未检测到 ACT 动作契约。")
            for act_id, act_line, body in act_blocks:
                if act_id in all_act_ids:
                    report.add("交叉引用", "FAIL", l1_path.name, act_line, f"动作编号 {act_id} 与 {all_act_ids[act_id]} 重复。")
                all_act_ids[act_id] = l1_path.name
                has_pre = "前置" in body
                has_post = "后置" in body
                has_forbid = ("禁止副作用" in body) or ("禁令" in body)
                if not (has_pre and has_post and has_forbid):
                    report.add(
                        "结构与预算",
                        "FAIL",
                        l1_path.name,
                        act_line,
                        f"{act_id} 缺少完整三元结构（前置={has_pre}, 后置={has_post}, 禁令/禁止副作用={has_forbid}）。",
                    )
                for ev in re.findall(r"\bEV-\d{2}\b", body):
                    record_ev_ref(ev, act_id)

        # L1 section 4 Read-only YAML block
        b_start, b_end, ydata = parse_readonly_yaml(l1_lines)
        if b_start is None or b_end is None:
            report.add("结构与预算", "FAIL", l1_path.name, None, "缺少 `# [READ-ONLY CONTRACT BLOCK]` YAML 只读块。")
            continue

        # Must end at read-only block closing fence
        trailing = [
            (idx + 1, l1_lines[idx].strip())
            for idx in range(b_end + 1, len(l1_lines))
            if l1_lines[idx].strip()
        ]
        if trailing:
            report.add(
                "结构与预算",
                "FAIL",
                l1_path.name,
                trailing[0][0],
                f"只读块下方存在外挂非空内容（违背“文末止于只读块”）：`{trailing[0][1][:40]}`。",
            )

        if not ydata.get("has_marker"):
            report.add("结构与预算", "FAIL", l1_path.name, b_start + 1, "只读 YAML 块缺少 `# [READ-ONLY CONTRACT BLOCK]` 标记。")

        cases = ydata.get("golden_cases", [])
        assert isinstance(cases, list)
        if not (3 <= len(cases) <= 5):
            report.add(
                "结构与预算",
                "FAIL",
                l1_path.name,
                b_start + 1,
                f"只读块 Golden Cases 数量为 {len(cases)}，必须为 3–5 条。",
            )
        for c in cases:
            cid = c.get("id", "")
            if cid in all_gc_ids:
                report.add("交叉引用", "FAIL", l1_path.name, b_start + 1, f"GC 编号 {cid} 与 {all_gc_ids[cid]} 重复。")
            if cid:
                all_gc_ids[cid] = l1_path.name
            for k in ("input", "expected", "forbidden"):
                if not c.get(k):
                    report.add("结构与预算", "FAIL", l1_path.name, b_start + 1, f"{cid or 'GC'} 缺少 `{k}` 字段。")

        # Compare route_locks vs locked_refs
        yaml_locks = set(ydata.get("locked_refs", []))  # type: ignore[arg-type]
        if l1_path.name in route_locks:
            expected_locks = route_locks[l1_path.name]
            if yaml_locks != expected_locks:
                missing = sorted(expected_locks - yaml_locks)
                extra = sorted(yaml_locks - expected_locks)
                report.add(
                    "交叉引用",
                    "FAIL",
                    l1_path.name,
                    b_start + 1,
                    f"只读块 locked_refs 与 L0 路由表不一致（缺={missing}，多={extra}）。",
                )
        else:
            report.add("交叉引用", "WARN", l1_path.name, 1, "该 L1 未在 L0 第 4 节路由表中登记。")

        for inv in yaml_locks:
            if inv.startswith("INV-"):
                inv_owners.setdefault(inv, []).append(l1_path.name)

        # Record L1 EV references from section 2 (mechanism table)
        if l1_sec2:
            for i in range(l1_sec2[0] + 1, l1_sec2[1]):
                for ev in re.findall(r"\bEV-\d{2}\b", l1_lines[i]):
                    record_ev_ref(ev, f"{l1_path.name}:L{i+1}")

        l1_body_cache[l1_path.name] = (
            l1_lines,
            yaml_locks,
            expand_id_ranges(sec2_text + "\n" + sec3_text),
        )

    # --- D5: Static INV -> ACT coverage check (especially exclusive INV owners) ---
    for inv, owners in sorted(inv_owners.items()):
        if len(owners) == 1:
            owner = owners[0]
            l1_lines, _, body_ids = l1_body_cache[owner]
            full_s23 = ""
            s2 = find_section_range(l1_lines, "2.")
            s3 = find_section_range(l1_lines, "3.")
            if s2:
                full_s23 += "\n".join(l1_lines[s2[0] : s2[1]])
            if s3:
                full_s23 += "\n".join(l1_lines[s3[0] : s3[1]])
            has_mention = (inv in body_ids) or ("待承接" in full_s23) or ("PEND-" in full_s23)
            # Also allow semantic mention of key INV concept in ACT? Only warn/fail if zero explicit trace.
            if not has_mention:
                # Check if L0 mentions a linked IF for this INV, or strictly flag missing explicit trace
                report.add(
                    "INV→ACT覆盖链",
                    "WARN",
                    owner,
                    s3[0] + 1 if s3 else None,
                    f"专属锁定约束 {inv} 在本 L1 第 2/3 节中无显式编号引用或 `[待承接/PEND-xx]` 标注，请核验是否已在 ACT 实质承接（防止约束悬空）。",
                )

    _check_evidence_and_decisions(ev_files, dec_files, ev_refs_from_docs, report)


def check_skill_root(skill_root: Path, report: Report, label: Optional[str] = None) -> Tuple[Optional[str], Optional[str]]:
    prefix = f"{label}/" if label else ""
    skill_md = skill_root / "SKILL.md"
    if not skill_md.exists():
        report.add("Skill本体同步", "FAIL", str(skill_root), None, "未找到 SKILL.md。")
        return None, None

    s_text, s_lines = read_text(skill_md)
    report.metrics[f"{prefix}SKILL.md"] = {
        "lines": len(s_lines),
        "chars": len(s_text),
        "max_line": max((len(l) for l in s_lines), default=0),
    }

    if len(s_lines) > 500:
        report.add("Skill本体同步", "FAIL", f"{prefix}SKILL.md", None, f"SKILL.md 行数 {len(s_lines)} 超出 500 行上限。")
    if len(s_text) > 6000:
        report.add("Skill本体同步", "FAIL", f"{prefix}SKILL.md", None, f"SKILL.md 字数 {len(s_text)} 超出 6,000 字上限。")
    if "../" in s_text:
        report.add("Skill本体同步", "FAIL", f"{prefix}SKILL.md", None, "SKILL.md 存在 `../` 跨 skill 父路径硬编码（单装会断链）。")

    # Body single-line wall warning (skip YAML frontmatter)
    fm_end_idx = 0
    if s_lines and s_lines[0].strip() == "---":
        for idx in range(1, len(s_lines)):
            if s_lines[idx].strip() == "---":
                fm_end_idx = idx + 1
                break
    for idx in range(fm_end_idx, len(s_lines)):
        if len(s_lines[idx]) > 240:
            report.add(
                "Skill本体同步",
                "WARN",
                f"{prefix}SKILL.md",
                idx + 1,
                f"正文单行长度 {len(s_lines[idx])} 字 (>240 字长墙提醒，建议拆分为短条目防指令稀释)。",
            )

    skill_name: Optional[str] = None
    skill_desc: Optional[str] = None
    m_fm = re.match(r"^---\n(.*?)\n---", s_text, re.DOTALL)
    if not m_fm:
        report.add("Skill本体同步", "FAIL", f"{prefix}SKILL.md", 1, "SKILL.md 缺少 YAML frontmatter。")
    else:
        fm = m_fm.group(1)
        m_name = re.search(r"^name:\s*(.+)$", fm, re.MULTILINE)
        if not m_name:
            report.add("Skill本体同步", "FAIL", f"{prefix}SKILL.md", 1, "frontmatter 缺少 name。")
        else:
            skill_name = m_name.group(1).strip()
        m_desc = re.search(r"^description:\s*(.+)$", fm, re.MULTILINE)
        if not m_desc:
            report.add("Skill本体同步", "FAIL", f"{prefix}SKILL.md", 1, "frontmatter 缺少 description。")
        else:
            skill_desc = m_desc.group(1).strip()
            if len(skill_desc) > 1024:
                report.add("Skill本体同步", "FAIL", f"{prefix}SKILL.md", 1, f"description 长度 {len(skill_desc)} 超出 1,024 字符。")
            if "不用于" not in skill_desc and "排除" not in skill_desc:
                report.add("Skill本体同步", "WARN", f"{prefix}SKILL.md", 1, "description 缺少显式负边界排除词（如“不用于...”），易引发多 Skill 抢触发。")

    # Verify all referenced references/*.md links exist (1-level deep)
    for ref_rel in sorted(set(re.findall(r"references/[a-zA-Z0-9._-]+\.md", s_text))):
        if not (skill_root / ref_rel).exists():
            report.add("Skill本体同步", "FAIL", f"{prefix}SKILL.md", None, f"引用了不存在的参考文件 `{ref_rel}`。")

    # Check all references/*.md files for 1-level depth and budgets
    ref_dir = skill_root / "references"
    if ref_dir.is_dir():
        for ref_file in sorted(ref_dir.rglob("*.md")):
            rel_parts = ref_file.relative_to(ref_dir).parts
            if len(rel_parts) > 1:
                report.add("Skill本体同步", "FAIL", f"{prefix}references/{'/'.join(rel_parts)}", None, "参考文件嵌套超过一层直链（违背 agentskills.io 规范）。")
            r_text, r_lines = read_text(ref_file)
            report.metrics[f"{prefix}references/{ref_file.name}"] = {
                "lines": len(r_lines),
                "chars": len(r_text),
                "max_line": max((len(l) for l in r_lines), default=0),
            }
            if len(r_lines) > 160:
                report.add("Skill本体同步", "FAIL", f"{prefix}references/{ref_file.name}", None, f"行数 {len(r_lines)} 超出 160 行软预算。")
            if len(r_text) > 6000:
                report.add("Skill本体同步", "FAIL", f"{prefix}references/{ref_file.name}", None, f"字数 {len(r_text)} 超出 6,000 字软预算。")
            for r_idx, r_line in enumerate(r_lines):
                if len(r_line) > 340:
                    report.add(
                        "Skill本体同步",
                        "WARN",
                        f"{prefix}references/{ref_file.name}",
                        r_idx + 1,
                        f"参考文件单行长度 {len(r_line)} 字 (>340 字长墙提醒，建议拆分防指令稀释)。",
                    )

    # idea-domain-grounding specific hard contract checks
    if skill_name == "idea-domain-grounding" or (skill_name is None and (skill_root / "references" / "deepening-guide.md").exists()):
        if not ("语境符" in s_text and "Non-Goals" in s_text and "粒度" in s_text):
            report.add("Skill本体同步", "FAIL", f"{prefix}SKILL.md", None, "SKILL.md 缺少完整目标契合三检判定口径（单装自足性受损）。")

        dg = skill_root / "references" / "deepening-guide.md"
        if dg.exists():
            dg_text, _ = read_text(dg)
            required_tokens = [
                ("≤100", "L0 行数硬限"),
                ("≤80", "L1 行数硬限"),
                ("3,500", "3,500 软提醒"),
                ("4,000", "4,000 硬拦截"),
                ("≤6", "L1 机制表 ≤6 行"),
                ("3–5", "只读块 3–5 条 GC"),
                ("UNVERIFIED", "分维验收单 UNVERIFIED 态"),
                ("四维独立", "四维独立核验"),
                ("禁照抄", "防模板占位照抄"),
            ]
            for token, desc in required_tokens:
                if token not in dg_text:
                    report.add("Skill本体同步", "FAIL", f"{prefix}references/deepening-guide.md", None, f"缺少硬参数/规则关键字 `{token}`（{desc}）。")

    return skill_name, skill_desc


def check_agents_shell(agents_path: Path, report: Report) -> None:
    text, lines = read_text(agents_path)
    start_m = "<!-- idg-partner-shell:start -->"
    end_m = "<!-- idg-partner-shell:end -->"
    has_s, has_e = start_m in text, end_m in text
    if has_s != has_e:
        report.add("常驻微壳校验", "FAIL", agents_path.name, None, "常驻壳起止标记未成对出现（缺少 start 或 end 标记）。")
        return
    if has_s and has_e:
        s_idx = text.index(start_m)
        e_idx = text.index(end_m)
        if e_idx < s_idx:
            report.add("常驻微壳校验", "FAIL", agents_path.name, None, "常驻壳 end 标记出现在 start 标记之前。")
            return
        block = text[s_idx : e_idx + len(end_m)]
        b_lines = block.splitlines()
        label = f"{agents_path.name}[idg-partner-shell]"
    else:
        block = text
        b_lines = lines
        label = agents_path.name
    report.metrics[label] = {
        "lines": len(b_lines),
        "chars": len(block),
        "max_line": max((len(l) for l in b_lines), default=0),
    }
    if len(b_lines) > 25:
        report.add("常驻微壳校验", "FAIL", label, None, f"常驻壳行数 {len(b_lines)} 超出 25 行硬上限（防 EV-03 膨胀）。")
    if len(block) > 800:
        report.add("常驻微壳校验", "FAIL", label, None, f"常驻壳字符数 {len(block)} 超出 800 字硬上限（防 EV-03 膨胀）。")
    if "├──" in block or "└──" in block:
        report.add("常驻微壳校验", "FAIL", label, None, "常驻壳疑似混入全仓目录树概览（违背 EV-03 红线）。")
    if agents_path.name.lower() in ("agents.md", "claude.md") and (
        re.search(r"<(?!!--)[^>]+>", block)
        or "*-route.md" in block
        or "*-truth.md" in block
        or "*-map.md" in block
    ):
        report.add("常驻微壳校验", "FAIL", label, None, "项目常驻壳残留未替换占位符（`<...>` 或 `*-truth/route/map.md`），请填入真实路径。")


def check_handoff_consistency(
    handoff_path: Path, grounding_dir: Optional[Path], report: Report
) -> None:
    text, lines = read_text(handoff_path)
    report.metrics[handoff_path.name] = {
        "lines": len(lines),
        "chars": len(text),
        "max_line": max((len(l) for l in lines), default=0),
    }
    if len(lines) > 80:
        report.add(
            "运行态一致性",
            "FAIL",
            handoff_path.name,
            None,
            f"HANDOFF.md 行数 {len(lines)} 超出 80 行预算上限。",
        )

    header = "\n".join(lines[:15])
    state_hits = [
        tag
        for tag, kw in (
            ("pivot", "换轨新分支清场中"),
            ("exploratory", "探索暂定迭代中"),
            ("steady", "稳态演进"),
        )
        if kw in header
    ]
    if len(state_hits) > 1:
        h_state = "ambiguous"
        report.add(
            "运行态一致性",
            "FAIL",
            handoff_path.name,
            None,
            f"顶部同时出现多个运行态标签（{state_hits}），疑似残留未替换的三选一模板占位符。",
        )
    elif len(state_hits) == 1:
        h_state = state_hits[0]
    else:
        h_state = "unknown"
        report.add(
            "运行态一致性",
            "WARN",
            handoff_path.name,
            None,
            "顶部未检测到标准运行态声明（[探索暂定迭代中] / [稳态演进] / [换轨新分支清场中]）。",
        )

    # Check route.md vs HANDOFF.md state consistency
    search_dirs: List[Path] = []
    if grounding_dir is not None and grounding_dir.is_dir():
        search_dirs.append(grounding_dir)
    else:
        for cand in (handoff_path.parent / "grounding", handoff_path.parent):
            if cand.is_dir():
                search_dirs.append(cand)

    route_files: List[Path] = []
    seen_rf: Set[Path] = set()
    for d in search_dirs:
        for rf in sorted(d.glob("*-route.md")):
            rp = rf.resolve()
            if rp not in seen_rf:
                seen_rf.add(rp)
                route_files.append(rf)

    for rf in route_files:
        _, r_lines = read_text(rf)
        status_lines = [l for l in r_lines[:15] if "路线状态" in l]
        r_status_src = "\n".join(status_lines) if status_lines else "\n".join(r_lines[:5])
        has_exp = "探索暂定" in r_status_src
        has_locked = "已锁定" in r_status_src
        if has_exp and has_locked:
            report.add(
                "运行态一致性",
                "FAIL",
                rf.name,
                None,
                "路线状态行同时出现 `探索暂定` 与 `已锁定`，疑似残留未替换的二态模板占位符。",
            )
            continue
        is_exp = has_exp and not has_locked
        is_locked = has_locked and not has_exp
        if is_exp and h_state == "steady":
            report.add(
                "运行态一致性",
                "FAIL",
                handoff_path.name,
                None,
                f"路线卡 `{rf.name}` 仍标 `[探索暂定]`，但 `{handoff_path.name}` 标为 `[稳态演进]`（状态矛盾；持续实质迭代请显式结算转正，或同步标 `[探索暂定迭代中]`）。",
            )
        elif is_locked and h_state == "exploratory":
            report.add(
                "运行态一致性",
                "WARN",
                handoff_path.name,
                None,
                f"路线卡 `{rf.name}` 已转 `[已锁定]`，建议将 `{handoff_path.name}` 运行态同步更新为 `[稳态演进]`。",
            )

    # Check whether the workspace has initialized Git baseline (.git dir or worktree file)
    cur = handoff_path.resolve().parent
    has_git = any((p / ".git").exists() for p in [cur, *cur.parents])
    if not has_git:
        report.add(
            "运行态一致性",
            "WARN",
            handoff_path.name,
            None,
            "未在项目目录及其父目录检测到 `.git`，建议首轮落地前确认执行 `git init` 建立版本基线（非 Git 场景请明示降级）。",
        )


def check_suite_root(suite_root: Path, report: Report) -> None:
    expected_skills = [
        ("problem-to-idea", suite_root / "problem-to-idea" / "skill" / "problem-to-idea"),
        ("domain-shard-grounding", suite_root / "domain-shard-grounding" / "skill" / "domain-shard-grounding"),
        ("idea-domain-grounding", suite_root / "idea-domain-grounding-bundle" / "runtime"),
        ("domain-evidence", suite_root / "domain-evidence" / "skill" / "domain-evidence"),
        ("dev-continuity", suite_root / "dev-continuity" / "skill" / "dev-continuity"),
    ]
    seen_names: Dict[str, str] = {}
    descs: Dict[str, str] = {}
    for label, sdir in expected_skills:
        if not sdir.is_dir():
            report.add("套件全量校验", "FAIL", str(sdir), None, f"缺少运行态技能目录 `{label}`。")
            continue
        sname, sdesc = check_skill_root(sdir, report, label=label)
        if sname:
            if sname in seen_names:
                report.add("套件全量校验", "FAIL", f"{label}/SKILL.md", 1, f"技能 name `{sname}` 与 `{seen_names[sname]}` 重复。")
            seen_names[sname] = label
        if sdesc:
            descs[label] = sdesc

    total_desc_chars = sum(len(v) for v in descs.values())
    if total_desc_chars > 2500:
        report.add("套件全量校验", "WARN", "suite-descriptions", None, f"五件套 description 常驻总长 {total_desc_chars} 字符 (>2,500 提醒，关注 Level 1 驻留税)。")
    # Guard against over-firing generic trigger phrases duplicated across >=3 descriptions
    for generic in ("态势调度", "智能总控", "全流程规划"):
        hit = [k for k, v in descs.items() if generic in v]
        if len(hit) >= 3:
            report.add("套件全量校验", "FAIL", "suite-descriptions", None, f"泛化触发词 `{generic}` 在 ≥3 份 description 中重复出现（{hit}），存在抢触发死锁风险。")

    # Validate embedded template A-3 AGENTS.md shell stays within <=25 lines / <=800 chars
    idg_tpl = suite_root / "idea-domain-grounding-bundle" / "runtime" / "references" / "templates.md"
    if idg_tpl.is_file():
        tpl_text, _ = read_text(idg_tpl)
        s_m, e_m = "<!-- idg-partner-shell:start -->", "<!-- idg-partner-shell:end -->"
        if s_m in tpl_text and e_m in tpl_text:
            block = tpl_text[tpl_text.index(s_m) : tpl_text.index(e_m) + len(e_m)]
            b_lines = block.splitlines()
            if len(b_lines) > 25 or len(block) > 800:
                report.add(
                    "套件全量校验",
                    "FAIL",
                    "idea-domain-grounding/references/templates.md",
                    None,
                    f"模板 A-3 常驻壳本身超限（{len(b_lines)} 行 / {len(block)} 字，硬限 ≤25 行且 ≤800 字）。",
                )


def format_markdown(report: Report) -> str:
    out = io.StringIO()
    status = "FAIL" if report.has_fail else "PASS (静态机械项通过；语义项待独立只读模型核验)"
    out.write(f"# Grounding 静态确定性验收报告\n\n")
    out.write(f"- **目标路径**：`{report.target}`\n")
    out.write(f"- **脚本裁决**：**{status}**\n\n")

    out.write("## 1. 分维度验收单\n\n")
    out.write("| 维度 | 状态 | 责任方 |\n| :--- | :---: | :--- |\n")
    for dim, st in report.dimensions.items():
        owner = "独立只读大模型 / 实测" if st == "UNVERIFIED" else "validate_grounding.py"
        out.write(f"| {dim} | **{st}** | {owner} |\n")

    if report.metrics:
        out.write("\n## 2. 篇幅预算实测表\n\n")
        out.write("| 文件 | 行数 | 字符数 | 最长单行 |\n| :--- | :---: | :---: | :---: |\n")
        for fname, m in report.metrics.items():
            out.write(f"| `{fname}` | {m['lines']} | {m['chars']} | {m['max_line']} |\n")

    fails = [i for i in report.issues if i.severity == "FAIL"]
    warns = [i for i in report.issues if i.severity == "WARN"]
    if fails:
        out.write(f"\n## 3. 硬缺陷清单（FAIL: {len(fails)}）\n\n")
        for i, it in enumerate(fails, 1):
            loc = f"`{it.file}:{it.line}`" if it.line else f"`{it.file}`"
            out.write(f"{i}. **[{it.dimension}]** {loc} — {it.message}\n")
    if warns:
        out.write(f"\n## 4. 提醒项清单（WARN: {len(warns)}）\n\n")
        for i, it in enumerate(warns, 1):
            loc = f"`{it.file}:{it.line}`" if it.line else f"`{it.file}`"
            out.write(f"{i}. **[{it.dimension}]** {loc} — {it.message}\n")
    return out.getvalue()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Zero-dependency deterministic validator for idea-domain-grounding L0/L1 and runtime skills."
    )
    parser.add_argument(
        "grounding_dir",
        nargs="?",
        help="Path to grounding/dev-context directory containing *-map.md and *-domain-*.md.",
    )
    parser.add_argument(
        "--skill-root",
        type=str,
        default=None,
        help="Optional path to a runtime skill directory containing SKILL.md and references/.",
    )
    parser.add_argument(
        "--suite-root",
        type=str,
        default=None,
        help="Optional path to the 5-skill suite repository root to validate all 5 runtime skills.",
    )
    parser.add_argument(
        "--agents-md",
        type=str,
        default=None,
        help="Optional path to a project AGENTS.md to validate the ≤25-line/≤800-char idg-partner-shell block.",
    )
    parser.add_argument(
        "--handoff-md",
        type=str,
        default=None,
        help="Optional path to a project HANDOFF.md to validate <=80 lines, route/handoff state consistency, and .git baseline.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output machine-readable JSON instead of Markdown.",
    )
    args = parser.parse_args()

    if (
        not args.grounding_dir
        and not args.skill_root
        and not args.suite_root
        and not args.agents_md
        and not args.handoff_md
    ):
        parser.print_help(sys.stderr)
        return 2

    target_desc = (
        args.grounding_dir
        or args.skill_root
        or args.suite_root
        or args.agents_md
        or args.handoff_md
    )
    report = Report(target=target_desc)
    dims: List[str] = []

    gdir: Optional[Path] = None
    if args.grounding_dir:
        gdir = Path(args.grounding_dir)
        if not gdir.is_dir():
            print(f"Error: grounding_dir not found: {gdir}", file=sys.stderr)
            return 2
        dims.extend(["结构与预算", "交叉引用", "防照抄与格式", "INV→ACT覆盖链"])
        check_grounding_dir(gdir, report)

    if args.skill_root:
        sdir = Path(args.skill_root)
        if not sdir.is_dir():
            print(f"Error: skill_root not found: {sdir}", file=sys.stderr)
            return 2
        dims.append("Skill本体同步")
        check_skill_root(sdir, report)

    if args.suite_root:
        rdir = Path(args.suite_root)
        if not rdir.is_dir():
            print(f"Error: suite_root not found: {rdir}", file=sys.stderr)
            return 2
        dims.extend(["Skill本体同步", "套件全量校验"])
        check_suite_root(rdir, report)

    if args.agents_md:
        apath = Path(args.agents_md)
        if not apath.is_file():
            print(f"Error: agents_md not found: {apath}", file=sys.stderr)
            return 2
        dims.append("常驻微壳校验")
        check_agents_shell(apath, report)

    if args.handoff_md:
        hpath = Path(args.handoff_md)
        if not hpath.is_file():
            print(f"Error: handoff_md not found: {hpath}", file=sys.stderr)
            return 2
        dims.append("运行态一致性")
        check_handoff_consistency(hpath, gdir, report)

    # Always reserve semantic/runtime checks as UNVERIFIED for LLM/human verification
    report.dimensions["P0 跨轮非回归语义审"] = "UNVERIFIED"
    report.dimensions["语义级契约与证据质量审"] = "UNVERIFIED"
    report.dimensions["外部原文与运行态实测"] = "UNVERIFIED"
    dims.extend(["P0 跨轮非回归语义审", "语义级契约与证据质量审", "外部原文与运行态实测"])
    report.finalize_dimensions(dims)

    if args.json:
        payload = {
            "target": report.target,
            "has_fail": report.has_fail,
            "dimensions": report.dimensions,
            "metrics": report.metrics,
            "issues": [i.__dict__ for i in report.issues],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(format_markdown(report))

    return 1 if report.has_fail else 0


if __name__ == "__main__":
    sys.exit(main())
