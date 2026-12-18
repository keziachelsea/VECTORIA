"""Number and LaTeX formatting helpers (presentation only, no mathematics)."""
from __future__ import annotations

import numpy as np


def fmt(x, nd: int = 4) -> str:
    """Format a number compactly: no trailing zeros and never '-0'."""
    x = float(x)
    if abs(x) < 0.5 * 10 ** (-nd):
        return "0"
    return f"{x:.{nd}f}".rstrip("0").rstrip(".")


def paren(x, nd: int = 4) -> str:
    """Format a number and wrap negatives in parentheses, e.g. (-2)."""
    s = fmt(x, nd)
    return f"({s})" if s.startswith("-") else s


def tup(v, nd: int = 3) -> str:
    """Plain-text tuple such as (3, 2, 1)."""
    return "(" + ", ".join(fmt(x, nd) for x in v) + ")"


def pm(items) -> str:
    """LaTeX column vector from already-formatted strings."""
    return r"\begin{pmatrix}" + r"\\".join(items) + r"\end{pmatrix}"


def vec_tex(v, nd: int = 4) -> str:
    return pm([fmt(x, nd) for x in v])


def mat_tex(M, nd: int = 4) -> str:
    M = np.asarray(M, dtype=float)
    rows = [" & ".join(fmt(x, nd) for x in row) for row in M]
    return r"\begin{pmatrix}" + r"\\".join(rows) + r"\end{pmatrix}"


def aligned(lhs: str, rhs_list) -> str:
    """Aligned multi-line equation: lhs = rhs1 = rhs2 = ..."""
    body = f"{lhs} &= {rhs_list[0]}"
    for r in rhs_list[1:]:
        body += r" \\ &= " + r
    return r"\begin{aligned}" + body + r"\end{aligned}"
