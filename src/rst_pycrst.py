##from __future__ import annotations
##import builtins
##import keyword
##import re
##from typing import List, Optional
##from rst_state import RSTProject
##
##_PYTHON_RESERVED = set(keyword.kwlist) | set(dir(builtins))
##
##
##def normalize_relname(name: str) -> str:
##    """Convert an RST relation label into a valid Python identifier."""
##    clean = re.sub(r"[^0-9a-zA-Z_]", "_", name.strip().lower())
##    if not clean or clean[0].isdigit():
##        clean = f"rel_{clean}"
##    if clean in _PYTHON_RESERVED:
##        clean = f"{clean}_"
##    return clean
##
##
##def format_proposition(expr: str, indent: int = 3) -> str:
##    """Format a compact relational proposition with pycrst-style indentation."""
##    out: List[str] = []
##    depth = 0
##    i = 0
##    while i < len(expr):
##        ch = expr[i]
##        if ch == "(":
##            depth += 1
##            out.append("(\n" + (" " * (depth * indent)))
##        elif ch == ")":
##            depth = max(0, depth - 1)
##            out.append(")")
##        elif ch == ",":
##            out.append(",\n" + (" " * (depth * indent)))
##            while i + 1 < len(expr) and expr[i + 1] == " ":
##                i += 1
##        else:
##            out.append(ch)
##        i += 1
##    return "".join(out)
##
##
##def project_to_proposition(project: RSTProject, pretty: bool = False) -> tuple[str, List[int]]:
##    """Convert an RSTProject tree into a pycrst relational proposition string.
##
##    Returns (proposition_text, skipped_orphan_positions).
##    """
##    if not project.text_nodes:
##        return "", []
##
##    def span_start(nid: int) -> int:
##        sp = project.nodes[nid].span or project.find_node_span(nid)
##        return project.nid_position(sp[0]) if sp else project.nid_position(nid)
##
##    def eval_node(nid: int, visited: Optional[set] = None) -> str:
##        if visited is None:
##            visited = set()
##        if nid in visited or nid not in project.nodes:
##            return str(project.nid_position(nid))
##        visited.add(nid)
##
##        node = project.nodes[nid]
##
##        # 1. Base nucleus expression
##        if node.ntype == "text":
##            nuc_expr = str(project.nid_position(nid))
##            sat_ids = [
##                cid for cid in node.children
##                if cid in project.nodes and project.rst_relation_p(project.nodes[cid].relname)
##            ]
##
##        elif node.ntype == "span":
##            span_nuc = next(
##                (cid for cid in node.children
##                 if cid in project.nodes and project.nodes[cid].relname == "Span"),
##                None,
##            )
##            if span_nuc is None and node.children:
##                span_nuc = node.children[0]
##            nuc_expr = eval_node(span_nuc, set(visited)) if span_nuc is not None else str(nid)
##            sat_ids = [
##                cid for cid in node.children
##                if cid != span_nuc and cid in project.nodes
##                and project.rst_relation_p(project.nodes[cid].relname)
##            ]
##
##        elif node.ntype == "multinuc":
##            mn_children = sorted(
##                [cid for cid in node.children
##                 if cid in project.nodes and project.multinuc_relation_p(project.nodes[cid].relname)],
##                key=span_start,
##            )
##            if mn_children:
##                rel_label = normalize_relname(project.nodes[mn_children[0]].relname)
##                args = ",".join(eval_node(cid, set(visited)) for cid in mn_children)
##                nuc_expr = f"{rel_label}({args})"
##            else:
##                nuc_expr = str(nid)
##
##            sat_ids = [
##                cid for cid in node.children
##                if cid in project.nodes and project.rst_relation_p(project.nodes[cid].relname)
##            ]
##
##        else:
##            nuc_expr = str(project.nid_position(nid))
##            sat_ids = []
##
##        # 2. Attach direct RST satellites as rel(satellite, nucleus)
##        if not sat_ids:
##            return nuc_expr
##
##        sat_ids.sort(key=span_start)
##        rel_exprs = []
##        for sid in sat_ids:
##            rel_label = normalize_relname(project.nodes[sid].relname)
##            sat_expr = eval_node(sid, set(visited))
##            rel_exprs.append(f"{rel_label}({sat_expr},{nuc_expr})")
##
##        if len(rel_exprs) == 1:
##            return rel_exprs[0]
##        return f"convergence({','.join(rel_exprs)})"
##
##    # Identify connected roots vs. unattached orphan text segments (e.g., headlines)
##    roots = [
##        nid for nid, node in project.nodes.items()
##        if node.parent is None and node.children
##    ]
##    skipped_orphans: List[int] = []
##    if roots:
##        skipped_orphans = sorted(
##            project.nid_position(nid)
##            for nid, node in project.nodes.items()
##            if node.parent is None and not node.children and node.ntype == "text"
##        )
##    else:
##        roots = [
##            nid for nid, node in project.nodes.items()
##            if node.parent is None and node.ntype == "text"
##        ]
##
##    roots.sort(key=span_start)
##    root_exprs = [eval_node(rid) for rid in roots]
##    compact = root_exprs[0] if len(root_exprs) == 1 else f"convergence({','.join(root_exprs)})"
##    return (format_proposition(compact) if pretty else compact), skipped_orphans
##

from __future__ import annotations
import builtins
from dataclasses import dataclass
import keyword
import re
from typing import List, Optional, Tuple, Union
from rst_state import RSTProject

_PYTHON_RESERVED = set(keyword.kwlist) | set(dir(builtins))


@dataclass(frozen=True)
class _ExprNode:
    """Lightweight AST node representing a relational proposition term."""
    func: str
    args: Tuple[Union[int, "_ExprNode"], ...]

    def render(self) -> str:
        parts = [
            str(arg) if isinstance(arg, int) else arg.render()
            for arg in self.args
        ]
        return f"{self.func}({','.join(parts)})"


def normalize_relname(name: str) -> str:
    """Convert an RST relation label into a valid Python identifier."""
    clean = re.sub(r"[^0-9a-zA-Z_]", "_", name.strip().lower())
    if not clean or clean[0].isdigit():
        clean = f"rel_{clean}"
    if clean in _PYTHON_RESERVED:
        clean = f"{clean}_"
    return clean


def format_proposition(expr: str, indent: int = 3) -> str:
    """Format a compact relational proposition with pycrst-style indentation."""
    out: List[str] = []
    depth = 0
    i = 0
    while i < len(expr):
        ch = expr[i]
        if ch == "(":
            depth += 1
            out.append("(\n" + (" " * (depth * indent)))
        elif ch == ")":
            depth = max(0, depth - 1)
            out.append(")")
        elif ch == ",":
            out.append(",\n" + (" " * (depth * indent)))
            while i + 1 < len(expr) and expr[i + 1] == " ":
                i += 1
        else:
            out.append(ch)
        i += 1
    return "".join(out)


def _build_proposition_ast(project: RSTProject) -> Tuple[Optional[Union[int, _ExprNode]], List[int]]:
    """Build the shared relational proposition AST and list skipped orphan positions."""
    if not project.text_nodes:
        return None, []

    def span_start(nid: int) -> int:
        sp = project.nodes[nid].span or project.find_node_span(nid)
        return project.nid_position(sp[0]) if sp else project.nid_position(nid)

    def eval_node(nid: int, visited: Optional[set] = None) -> Union[int, _ExprNode]:
        if visited is None:
            visited = set()
        if nid in visited or nid not in project.nodes:
            return project.nid_position(nid)
        visited.add(nid)

        node = project.nodes[nid]

        # 1. Base nucleus expression
        if node.ntype == "text":
            nuc_expr: Union[int, _ExprNode] = project.nid_position(nid)
            sat_ids = [
                cid for cid in node.children
                if cid in project.nodes and project.rst_relation_p(project.nodes[cid].relname)
            ]

        elif node.ntype == "span":
            span_nuc = next(
                (cid for cid in node.children
                 if cid in project.nodes and project.nodes[cid].relname == "Span"),
                None,
            )
            if span_nuc is None and node.children:
                span_nuc = node.children[0]
            nuc_expr = eval_node(span_nuc, set(visited)) if span_nuc is not None else nid
            sat_ids = [
                cid for cid in node.children
                if cid != span_nuc and cid in project.nodes
                and project.rst_relation_p(project.nodes[cid].relname)
            ]

        elif node.ntype == "multinuc":
            mn_children = sorted(
                [cid for cid in node.children
                 if cid in project.nodes and project.multinuc_relation_p(project.nodes[cid].relname)],
                key=span_start,
            )
            if mn_children:
                rel_label = normalize_relname(project.nodes[mn_children[0]].relname)
                args = tuple(eval_node(cid, set(visited)) for cid in mn_children)
                nuc_expr = _ExprNode(rel_label, args)
            else:
                nuc_expr = nid

            sat_ids = [
                cid for cid in node.children
                if cid in project.nodes and project.rst_relation_p(project.nodes[cid].relname)
            ]

        else:
            nuc_expr = project.nid_position(nid)
            sat_ids = []

        # 2. Attach direct RST satellites as rel(satellite, nucleus)
        if not sat_ids:
            return nuc_expr

        sat_ids.sort(key=span_start)
        rel_exprs: List[_ExprNode] = []
        for sid in sat_ids:
            rel_label = normalize_relname(project.nodes[sid].relname)
            sat_expr = eval_node(sid, set(visited))
            rel_exprs.append(_ExprNode(rel_label, (sat_expr, nuc_expr)))

        if len(rel_exprs) == 1:
            return rel_exprs[0]
        return _ExprNode("convergence", tuple(rel_exprs))

    # Identify connected roots vs. unattached orphan text segments (e.g., headlines)
    roots = [
        nid for nid, node in project.nodes.items()
        if node.parent is None and node.children
    ]
    skipped_orphans: List[int] = []
    if roots:
        skipped_orphans = sorted(
            project.nid_position(nid)
            for nid, node in project.nodes.items()
            if node.parent is None and not node.children and node.ntype == "text"
        )
    else:
        roots = [
            nid for nid, node in project.nodes.items()
            if node.parent is None and node.ntype == "text"
        ]

    roots.sort(key=span_start)
    root_exprs = [eval_node(rid) for rid in roots]
    if not root_exprs:
        return None, skipped_orphans

    root_ast: Union[int, _ExprNode] = (
        root_exprs[0] if len(root_exprs) == 1 else _ExprNode("convergence", tuple(root_exprs))
    )
    return root_ast, skipped_orphans


def _collect_replay_steps(node: Union[int, _ExprNode], steps: List[str]) -> None:
    """Evaluate AST arguments in post-order to record logical replay steps."""
    if isinstance(node, int):
        return
    for arg in node.args:
        _collect_replay_steps(arg, steps)
    steps.append(node.render())


def project_to_proposition(project: RSTProject, pretty: bool = False) -> Tuple[str, List[int]]:
    """Convert an RSTProject tree into a pycrst relational proposition string.

    Returns (proposition_text, skipped_orphan_positions).
    """
    root_ast, skipped_orphans = _build_proposition_ast(project)
    if root_ast is None:
        return "", skipped_orphans

    compact = str(root_ast) if isinstance(root_ast, int) else root_ast.render()
    return (format_proposition(compact) if pretty else compact), skipped_orphans


def project_to_replay(
    project: RSTProject,
    source_filename: str = "",
    app_banner: str = "",
) -> Tuple[str, List[int]]:
    """Convert an RSTProject tree into a post-order logical replay script.

    Returns (replay_script_text, skipped_orphan_positions).
    """
    root_ast, skipped_orphans = _build_proposition_ast(project)
    if root_ast is None:
        return "", skipped_orphans

    steps: List[str] = []
    _collect_replay_steps(root_ast, steps)

    header: List[str] = []
    if app_banner:
        header.append(f"# Logical replay generated by {app_banner}")
    else:
        header.append("# Logical replay")
    if source_filename:
        header.append(f"# Source: {source_filename}")
    header.append("")

    return "\n".join(header + steps) + "\n", skipped_orphans

# generate_logical_replay = project_to_replay
