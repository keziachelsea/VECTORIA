"""Plotly figures for the vector operations (2D and 3D share one Scene class)."""
from __future__ import annotations

import numpy as np
import plotly.graph_objects as go

from core import vector_math as vm
from core.formatting import fmt, tup

C_A, C_B, C_R, C_X = "#244B78", "#8B7CF6", "#E07A5F", "#2A9D8F"   # A, B, result, auxiliary
GRID, AXIS, MUTED, TEXT = "#E7EAF0", "#778196", "#778196", "#202938"
FONT = '-apple-system, BlinkMacSystemFont, "SF Pro Text", "Inter", "Helvetica Neue", Arial, sans-serif'


def _rgba(hex_color: str, alpha: float) -> str:
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return f"rgba({r},{g},{b},{alpha})"


def _cone(tip, direction, length, radius, n=18):
    d = np.asarray(direction, float)
    d = d / np.linalg.norm(d)
    helper = np.array([1.0, 0, 0]) if abs(d[0]) < 0.9 else np.array([0, 1.0, 0])
    u = np.cross(d, helper)
    u /= np.linalg.norm(u)
    v = np.cross(d, u)
    base = np.asarray(tip, float) - d * length
    ang = np.linspace(0, 2 * np.pi, n, endpoint=False)
    ring = base + radius * (np.outer(np.cos(ang), u) + np.outer(np.sin(ang), v))
    verts = np.vstack([tip, ring, base])
    faces = []
    for i in range(n):
        j = (i + 1) % n
        faces.append((0, 1 + i, 1 + j))
        faces.append((n + 1, 1 + j, 1 + i))
    return verts, np.array(faces)


class Scene:
    """Collects vectors, segments, polygons and arcs, then renders them in 2D or 3D."""

    def __init__(self, dim: int):
        self.dim = dim
        self.items = []
        self.pts = [np.zeros(dim)]

    def _track(self, *ps):
        for p in ps:
            self.pts.append(np.asarray(p, float))

    def vec(self, head, name, color, tail=None, dash=None, width=5, label=None):
        tail = np.zeros(self.dim) if tail is None else np.asarray(tail, float)
        head = np.asarray(head, float)
        self._track(tail, head)
        self.items.append(("vec", dict(head=head, tail=tail, name=name, color=color, dash=dash, width=width, label=label)))

    def seg(self, p, q, color=MUTED, dash="dot", width=2, name=None):
        self._track(p, q)
        self.items.append(("seg", dict(p=np.asarray(p, float), q=np.asarray(q, float), color=color, dash=dash, width=width, name=name)))

    def poly(self, points, color, name, alpha=0.14):
        pts = [np.asarray(p, float) for p in points]
        self._track(*pts)
        self.items.append(("poly", dict(points=pts, color=color, name=name, alpha=alpha)))

    def curve(self, points, color, name=None, width=3):
        self._track(*points)
        self.items.append(("curve", dict(points=np.asarray(points, float), color=color, name=name, width=width)))

    def text(self, p, text, color=TEXT):
        self._track(p)
        self.items.append(("text", dict(p=np.asarray(p, float), text=text, color=color)))

    # ------------------------------------------------------------ rendering
    def build(self, title=None, height=560):
        allp = np.array(self.pts)
        lo, hi = min(float(allp.min()), 0.0), max(float(allp.max()), 0.0)
        span = max(hi - lo, 1.0)
        lo, hi = lo - 0.2 * span, hi + 0.2 * span
        ext = hi - lo
        fig = go.Figure()
        for kind, it in self.items:
            getattr(self, f"_draw_{kind}")(fig, it, ext)
        common = dict(font=dict(family=FONT, color=TEXT, size=13), paper_bgcolor="white", plot_bgcolor="white",
                      height=height, margin=dict(l=60 if self.dim == 2 else 10, r=15, t=20, b=110 if self.dim == 2 else 90), meta=title,
                      legend=dict(orientation="h", yanchor="top", y=-0.16 if self.dim == 2 else 0.0, xanchor="left", x=0, font=dict(size=12)))
        if self.dim == 2:
            ax = dict(range=[lo, hi], showgrid=True, gridcolor=GRID, zeroline=True, zerolinecolor=AXIS,
                      zerolinewidth=2, linecolor=GRID, ticks="outside", tickcolor=GRID, automargin=True)
            fig.update_layout(**common,
                              xaxis=dict(title="x-axis", **ax),
                              yaxis=dict(title="y-axis", scaleanchor="x", scaleratio=1, **ax))
        else:
            for k, nm in enumerate("xyz"):
                p, q = np.zeros(3), np.zeros(3)
                p[k], q[k] = lo, hi
                fig.add_trace(go.Scatter3d(x=[p[0], q[0]], y=[p[1], q[1]], z=[p[2], q[2]], mode="lines",
                                           line=dict(color=AXIS, width=2), showlegend=False, hoverinfo="skip"))
            ax = dict(range=[lo, hi], gridcolor=GRID, backgroundcolor="white", showbackground=True,
                      zerolinecolor=AXIS, linecolor=GRID, showspikes=False)
            fig.update_layout(**common, scene=dict(
                xaxis=dict(title="x-axis", **ax), yaxis=dict(title="y-axis", **ax), zaxis=dict(title="z-axis", **ax),
                aspectmode="cube", camera=dict(eye=dict(x=1.55, y=-1.55, z=1.0))))
        return fig

    def _draw_vec(self, fig, it, ext):
        t, h, c = it["tail"], it["head"], it["color"]
        length = float(np.linalg.norm(h - t))
        lab = it["label"] if it["label"] is not None else it["name"]
        if length < 1e-12:
            self._draw_zero(fig, h, it["name"], c)
            return
        dash = it["dash"]
        if self.dim == 2:
            fig.add_trace(go.Scatter(x=[t[0], h[0]], y=[t[1], h[1]], mode="lines+text", name=it["name"],
                                     line=dict(color=c, width=it["width"], dash=dash),
                                     text=["", lab if it["label"] != "" else ""], textposition="top right",
                                     textfont=dict(color=c, size=13), hovertemplate=f"{it['name']}<extra></extra>"))
            d = (h - t) / length
            fig.add_annotation(x=h[0], y=h[1], ax=h[0] - d[0] * 0.02 * length, ay=h[1] - d[1] * 0.02 * length,
                               xref="x", yref="y", axref="x", ayref="y", showarrow=True, text="",
                               arrowhead=2, arrowsize=1.6, arrowwidth=it["width"], arrowcolor=c)
        else:
            fig.add_trace(go.Scatter3d(x=[t[0], h[0]], y=[t[1], h[1]], z=[t[2], h[2]], mode="lines+text",
                                       name=it["name"], legendgroup=it["name"], line=dict(color=c, width=it["width"] + 2, dash=dash),
                                       text=["", lab if it["label"] != "" else ""], textposition="top center",
                                       textfont=dict(color=c, size=12), hovertemplate=f"{it['name']}<extra></extra>"))
            hl = min(0.09 * ext, 0.45 * length)
            verts, faces = _cone(h, h - t, hl, 0.035 * ext)
            fig.add_trace(go.Mesh3d(x=verts[:, 0], y=verts[:, 1], z=verts[:, 2], i=faces[:, 0], j=faces[:, 1], k=faces[:, 2],
                                    color=c, flatshading=True, opacity=1, showlegend=False, legendgroup=it["name"], hoverinfo="skip"))

    def _draw_zero(self, fig, p, name, color):
        if self.dim == 2:
            fig.add_trace(go.Scatter(x=[p[0]], y=[p[1]], mode="markers", name=name + " (zero vector)", marker=dict(color=color, size=10)))
        else:
            fig.add_trace(go.Scatter3d(x=[p[0]], y=[p[1]], z=[p[2]], mode="markers", name=name + " (zero vector)", marker=dict(color=color, size=5)))

    def _draw_seg(self, fig, it, ext):
        p, q = it["p"], it["q"]
        kw = dict(mode="lines", line=dict(color=it["color"], width=it["width"], dash=it["dash"]),
                  name=it["name"], showlegend=it["name"] is not None, hoverinfo="skip")
        if self.dim == 2:
            fig.add_trace(go.Scatter(x=[p[0], q[0]], y=[p[1], q[1]], **kw))
        else:
            fig.add_trace(go.Scatter3d(x=[p[0], q[0]], y=[p[1], q[1]], z=[p[2], q[2]], **kw))

    def _draw_curve(self, fig, it, ext):
        P = it["points"]
        kw = dict(mode="lines", line=dict(color=it["color"], width=it["width"]), name=it["name"],
                  showlegend=it["name"] is not None, hoverinfo="skip")
        if self.dim == 2:
            fig.add_trace(go.Scatter(x=P[:, 0], y=P[:, 1], **kw))
        else:
            fig.add_trace(go.Scatter3d(x=P[:, 0], y=P[:, 1], z=P[:, 2], **kw))

    def _draw_text(self, fig, it, ext):
        p = it["p"]
        kw = dict(mode="text", text=[it["text"]], textfont=dict(color=it["color"], size=13), showlegend=False, hoverinfo="skip")
        if self.dim == 2:
            fig.add_trace(go.Scatter(x=[p[0]], y=[p[1]], **kw))
        else:
            fig.add_trace(go.Scatter3d(x=[p[0]], y=[p[1]], z=[p[2]], **kw))

    def _draw_poly(self, fig, it, ext):
        P = np.array(it["points"])
        c = it["color"]
        closed = np.vstack([P, P[:1]])
        if self.dim == 2:
            fig.add_trace(go.Scatter(x=closed[:, 0], y=closed[:, 1], mode="lines", fill="toself", fillcolor=_rgba(c, it["alpha"]),
                                     line=dict(color=_rgba(c, 0.5), width=1), name=it["name"], hoverinfo="skip"))
        else:
            n = len(P)
            fig.add_trace(go.Mesh3d(x=P[:, 0], y=P[:, 1], z=P[:, 2], i=[0] * (n - 2), j=list(range(1, n - 1)), k=list(range(2, n)),
                                    color=c, opacity=it["alpha"] + 0.1, name=it["name"], showlegend=True, hoverinfo="skip"))
            fig.add_trace(go.Scatter3d(x=closed[:, 0], y=closed[:, 1], z=closed[:, 2], mode="lines",
                                       line=dict(color=_rgba(c, 0.6), width=2), showlegend=False, hoverinfo="skip"))


def arc_points(a, b, radius, num=48):
    """Points on a circular arc of the given radius, from direction A to direction B."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    ua = a / np.linalg.norm(a)
    ub = b / np.linalg.norm(b)
    theta = float(np.arccos(np.clip(np.dot(ua, ub), -1, 1)))
    if theta < 1e-9:
        return None, 0.0
    w = ub - np.dot(ub, ua) * ua
    if np.linalg.norm(w) < 1e-9:  # anti-parallel: choose any perpendicular direction
        if len(ua) == 2:
            w = np.array([-ua[1], ua[0]])
        else:
            h = np.array([1.0, 0, 0]) if abs(ua[0]) < 0.9 else np.array([0, 1.0, 0])
            w = np.cross(ua, h)
    uw = w / np.linalg.norm(w)
    t = np.linspace(0, theta, num)
    pts = radius * (np.outer(np.cos(t), ua) + np.outer(np.sin(t), uw))
    mid = radius * 1.35 * (np.cos(theta / 2) * ua + np.sin(theta / 2) * uw)
    return pts, theta, mid


def _angle_decoration(s: Scene, a, b):
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    if na < vm.EPS or nb < vm.EPS:
        return
    res = arc_points(a, b, 0.3 * min(na, nb))
    if res[0] is None:
        return
    pts, theta, mid = res
    s.curve(pts, "#202938", name=None, width=3)
    s.text(mid, f"θ = {fmt(np.degrees(theta), 1)}°")


def make_scene(op: str, a, b=None, k=None):
    a = vm.as_vector(a)
    n = a.size
    s = Scene(n)
    A = f"A = {tup(a)}"
    if op in (vm.ADD, vm.SUB, vm.DOT, vm.CROSS, vm.ANGLE, vm.PROJ):
        b = vm.as_vector(b)
        B = f"B = {tup(b)}"
    title = None

    if op == vm.ADD:
        r = vm.add(a, b)
        s.poly([np.zeros(n), a, r, b], C_R, "Parallelogram")
        s.seg(a, r, C_B, "dash", 2, "B shifted to the head of A")
        s.seg(b, r, C_A, "dash", 2, "A shifted to the head of B")
        s.vec(a, A, C_A, label="A"); s.vec(b, B, C_B, label="B")
        s.vec(r, f"A + B = {tup(r)}", C_R, width=6, label=f"A+B {tup(r, 2)}")
        title = "A + B: head-to-tail and parallelogram rule"
    elif op == vm.SUB:
        r = vm.subtract(a, b)
        s.vec(a, A, C_A, label="A"); s.vec(b, B, C_B, label="B")
        s.vec(r, f"A − B = {tup(r)}", C_R, width=6, label=f"A−B {tup(r, 2)}")
        s.vec(a, "A − B drawn from the head of B to the head of A", C_R, tail=b, dash="dash", width=3, label="")
        title = "A − B: the arrow from the head of B to the head of A"
    elif op == vm.SCALAR:
        r = vm.scalar_multiply(a, k)
        s.vec(a, A, C_A, label="A")
        s.vec(r, f"{fmt(k)}·A = {tup(r)}", C_R, width=6, label=f"{fmt(k)}A {tup(r, 2)}")
        title = f"Scalar multiplication by k = {fmt(k)}"
    elif op == vm.DOT:
        d = vm.dot(a, b)
        s.vec(a, A, C_A, label="A"); s.vec(b, B, C_B, label="B")
        if vm.magnitude(a) > vm.EPS and vm.magnitude(b) > vm.EPS:
            p = vm.projection(a, b)
            s.vec(p["projection"], "Shadow of A on B (projection)", C_X, width=5, label="")
            s.seg(a, p["projection"], MUTED, "dot", 2)
            _angle_decoration(s, a, b)
        title = f"A · B = {fmt(d)} = |A||B|cos θ"
    elif op == vm.CROSS:
        c = vm.cross(a, b)
        s.poly([np.zeros(3), a, a + b, b], C_X, "Parallelogram spanned by A and B", 0.16)
        s.vec(a, A, C_A, label="A"); s.vec(b, B, C_B, label="B")
        s.vec(c, f"A × B = {tup(c)}", C_R, width=6, label=f"A×B {tup(c, 2)}")
        title = "A × B is perpendicular to the plane of A and B"
        if vm.magnitude(c) < 1e-9:
            title = "A × B = 0: the vectors are parallel, so there is no perpendicular direction"
    elif op == vm.MAG:
        m = vm.magnitude(a)
        s.vec(a, f"A = {tup(a)}, |A| = {fmt(m)}", C_A, width=6, label=f"|A| = {fmt(m, 3)}")
        legs = [np.zeros(n)]
        for i in range(n):
            q = legs[-1].copy(); q[i] = a[i]; legs.append(q)
        for p, q in zip(legs[:-1], legs[1:]):
            s.seg(p, q, C_X, "dash", 2, "Component path (Pythagoras)" if np.allclose(p, 0) else None)
        title = f"|A| = {fmt(m)}: length of the arrow from the origin"
    elif op == vm.ANGLE:
        ang = vm.angle_between(a, b)
        s.vec(a, A, C_A, label="A"); s.vec(b, B, C_B, label="B")
        _angle_decoration(s, a, b)
        title = f"θ = {fmt(ang['degrees'], 2)}°"
    elif op == vm.PROJ:
        p = vm.projection(a, b)
        c = p["coefficient"]
        s.seg(b * (min(0, c) - 0.4), b * (max(1, c) + 0.4), MUTED, "dot", 1, "Line through B")
        s.vec(a, A, C_A, label="A"); s.vec(b, B, C_B, label="B")
        s.vec(p["projection"], "proj_B(A)", C_R, width=6, label="proj")
        s.vec(a, "Perpendicular component A⊥ = A − proj", C_X, tail=p["projection"], dash="dash", width=4, label="A⊥")
        title = "Projection of A onto B and the perpendicular remainder"
    else:
        raise vm.VectorError(f"Unknown operation: {op}")
    return s, title


def make_figure(op: str, a, b=None, k=None) -> go.Figure:
    scene, title = make_scene(op, a, b, k)
    return scene.build(title=title)


# --------------------------------------------- outline view for transformations
def outline_figure(before: np.ndarray, after: np.ndarray) -> go.Figure:
    def closed(P):
        return np.vstack([P, P[:1]])
    b, a = closed(before), closed(after)
    allp = np.vstack([before, after, [[0, 0]]])
    lo, hi = float(allp.min()), float(allp.max())
    pad = 0.12 * max(hi - lo, 1.0)
    lo, hi = lo - pad, hi + pad
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=b[:, 0], y=b[:, 1], mode="lines+markers", name="Original frame", line=dict(color=C_A, width=2, dash="dash"), marker=dict(size=7)))
    fig.add_trace(go.Scatter(x=a[:, 0], y=a[:, 1], mode="lines+markers", name="Transformed frame", fill="toself",
                             fillcolor=_rgba(C_B, 0.15), line=dict(color=C_B, width=3), marker=dict(size=7)))
    for i, (p, q) in enumerate(zip(before, after), 1):
        fig.add_trace(go.Scatter(x=[p[0], q[0]], y=[p[1], q[1]], mode="lines", line=dict(color="#C9CFDB", width=1, dash="dot"),
                                 showlegend=False, hoverinfo="skip"))
    ax = dict(range=[lo, hi], showgrid=True, gridcolor=GRID, zeroline=True, zerolinecolor=AXIS, zerolinewidth=2, linecolor=GRID)
    fig.update_layout(height=470, margin=dict(l=60, r=15, t=20, b=90), paper_bgcolor="white", plot_bgcolor="white",
                      font=dict(family=FONT, color=TEXT, size=13),
                      legend=dict(orientation="h", yanchor="top", y=-0.2, x=0),
                      xaxis=dict(title="x (px, origin at image centre)", **ax),
                      yaxis=dict(title="y (px, up)", scaleanchor="x", scaleratio=1, **ax))
    return fig


# ------------------------------------------------ matplotlib copy (used for the PDF)
def render_png(scene: Scene, title: str | None = None) -> bytes:
    """Draw the same scene with Matplotlib and return PNG bytes."""
    import io

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection

    ls = {"dot": ":", "dash": "--", None: "-"}
    allp = np.array(scene.pts)
    lo, hi = min(float(allp.min()), 0.0), max(float(allp.max()), 0.0)
    span = max(hi - lo, 1.0)
    lo, hi = lo - 0.2 * span, hi + 0.2 * span
    three = scene.dim == 3
    fig = plt.figure(figsize=(7, 7), dpi=160)
    ax = fig.add_subplot(111, projection="3d" if three else None)
    handles = {}

    def keep(h, name):
        if name and name not in handles:
            handles[name] = h

    for kind, it in scene.items:
        if kind == "poly":
            P = np.array(it["points"])
            if three:
                coll = Poly3DCollection([P], alpha=it["alpha"] + 0.12, facecolor=it["color"], edgecolor=it["color"], label=it["name"])
                ax.add_collection3d(coll)
                h = plt.Rectangle((0, 0), 1, 1, fc=it["color"], alpha=0.3)
            else:
                ax.fill(P[:, 0], P[:, 1], color=it["color"], alpha=it["alpha"] + 0.06, lw=0)
                h = plt.Rectangle((0, 0), 1, 1, fc=it["color"], alpha=0.3)
            keep(h, it["name"])
        elif kind in ("seg", "curve"):
            P = np.array([it["p"], it["q"]]) if kind == "seg" else it["points"]
            kw = dict(color=it["color"], lw=it["width"] * 0.7, ls=ls.get(it.get("dash"), "--") if kind == "seg" else "-")
            h = ax.plot(*P.T, **kw)[0]
            keep(h, it.get("name"))
        elif kind == "text":
            ax.text(*it["p"], it["text"], color=it["color"], fontsize=9, ha="center", va="bottom")
        elif kind == "vec":
            t, hd, c = it["tail"], it["head"], it["color"]
            L = float(np.linalg.norm(hd - t))
            if L < 1e-12:
                h = ax.scatter(*[[x] for x in hd], color=c, s=30)
                keep(h, it["name"] + " (zero vector)")
                continue
            dash = ls.get(it["dash"], "--")
            if three:
                f = 0.12
                base = hd - (hd - t) * f
                ax.plot(*np.array([t, base]).T, color=c, lw=it["width"] * 0.55, ls=dash)
                ax.quiver(*base, *(hd - base), color=c, arrow_length_ratio=0.9, lw=1.5, normalize=False)
            else:
                ax.annotate("", xy=hd, xytext=t, arrowprops=dict(arrowstyle="-|>", color=c, lw=it["width"] * 0.55, ls=dash,
                                                              mutation_scale=16, shrinkA=0, shrinkB=0))
            lab = it["label"] if it["label"] is not None else it["name"]
            if lab:
                off = 0.02 * span
                ax.text(*(hd + off), lab, color=c, fontsize=9, fontweight="bold")
            keep(plt.Line2D([0], [0], color=c, lw=it["width"] * 0.55, ls=dash), it["name"])
    ax.set_xlim(lo, hi)
    ax.set_ylim(lo, hi)
    if three:
        ax.set_zlim(lo, hi)
        ax.set_box_aspect((1, 1, 1))
        ax.view_init(elev=22, azim=-55)
        ax.set_xlabel("x-axis"); ax.set_ylabel("y-axis"); ax.set_zlabel("z-axis")
    else:
        ax.set_aspect("equal")
        ax.axhline(0, color=AXIS, lw=1.4)
        ax.axvline(0, color=AXIS, lw=1.4)
        ax.grid(True, color=GRID, lw=0.8)
        ax.set_xlabel("x-axis"); ax.set_ylabel("y-axis")
        for sp in ax.spines.values():
            sp.set_color(GRID)
    if handles:
        fig.legend(list(handles.values()), list(handles.keys()), loc="lower center", ncol=1, frameon=False, fontsize=9)
    if title:
        ax.set_title(title, fontsize=11, color=TEXT, pad=12)
    fig.tight_layout(rect=(0, 0.05 + 0.03 * len(handles), 1, 1))
    buf = io.BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight")
    plt.close(fig)
    return buf.getvalue()
