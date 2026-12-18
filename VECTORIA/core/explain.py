"""Builds the formula / substitution / result / interpretation text (LaTeX) for each
operation. Every number is computed from the user's input through core.vector_math."""
from __future__ import annotations

import numpy as np

from . import transforms as tf
from . import vector_math as vm
from .formatting import aligned, fmt, mat_tex, paren, pm, tup, vec_tex

A_ = r"\mathbf{A}"
B_ = r"\mathbf{B}"


def _idx(n):
    return range(1, n + 1)


def explain(op: str, a, b=None, k=None) -> dict:
    a = vm.as_vector(a)
    n = a.size
    out = {"op": op, "formula": [], "steps": [], "result": [], "interpretation": "", "notes": [], "summary": ""}

    if op == vm.ADD:
        b = vm.as_vector(b)
        r = vm.add(a, b)
        out["formula"] = [A_ + "+" + B_ + "=" + pm([f"a_{i}+b_{i}" for i in _idx(n)])]
        out["steps"] = [aligned(A_ + "+" + B_, [
            vec_tex(a) + "+" + vec_tex(b),
            pm([f"{fmt(x)}+{paren(y)}" for x, y in zip(a, b)]),
            vec_tex(r)])]
        out["result"] = [A_ + "+" + B_ + "=" + vec_tex(r)]
        out["interpretation"] = (
            "Vector addition combines two displacements. Placing the tail of B at the head of A "
            "(head-to-tail) lands on the point " + tup(r) + ", and the sum is the diagonal of the "
            f"parallelogram spanned by A and B. Its length is |A + B| = {fmt(vm.magnitude(r))}, "
            f"which never exceeds |A| + |B| = {fmt(vm.magnitude(a) + vm.magnitude(b))} (triangle inequality).")
        out["summary"] = f"A + B = {tup(r)}"

    elif op == vm.SUB:
        b = vm.as_vector(b)
        r = vm.subtract(a, b)
        out["formula"] = [A_ + "-" + B_ + "=" + pm([f"a_{i}-b_{i}" for i in _idx(n)])]
        out["steps"] = [aligned(A_ + "-" + B_, [
            vec_tex(a) + "-" + vec_tex(b),
            pm([f"{fmt(x)}-{paren(y)}" for x, y in zip(a, b)]),
            vec_tex(r)])]
        out["result"] = [A_ + "-" + B_ + "=" + vec_tex(r)]
        out["interpretation"] = (
            "Subtraction A − B equals A + (−B). Geometrically it is the arrow that starts at the head of B "
            "and ends at the head of A, so its length " + fmt(vm.magnitude(r)) +
            " is the distance between the two points.")
        out["summary"] = f"A − B = {tup(r)}"

    elif op == vm.SCALAR:
        kk = float(k)
        r = vm.scalar_multiply(a, kk)
        out["formula"] = [r"k\," + A_ + "=" + pm([f"k\\,a_{i}" for i in _idx(n)])]
        out["steps"] = [aligned(fmt(kk) + r"\," + A_, [
            paren(kk) + r"\cdot" + vec_tex(a),
            pm([f"{paren(kk)}\\cdot{paren(x)}" for x in a]),
            vec_tex(r)])]
        out["result"] = [fmt(kk) + r"\," + A_ + "=" + vec_tex(r)]
        if abs(kk) < 1e-12:
            txt = "Multiplying by 0 collapses the vector to the zero vector."
        elif kk < 0:
            txt = f"A negative scalar reverses the direction of A and scales its length by |k| = {fmt(abs(kk))}."
        elif kk > 1:
            txt = f"Since k > 1, the vector keeps its direction and is stretched by a factor of {fmt(kk)}."
        elif kk == 1:
            txt = "Multiplying by 1 leaves the vector unchanged."
        else:
            txt = f"Since 0 < k < 1, the vector keeps its direction and is shrunk by a factor of {fmt(kk)}."
        out["interpretation"] = txt + f" The new length is {fmt(vm.magnitude(r))} compared with {fmt(vm.magnitude(a))}."
        out["summary"] = f"{fmt(kk)}·A = {tup(r)}"

    elif op == vm.DOT:
        b = vm.as_vector(b)
        d = vm.dot(a, b)
        prods = [x * y for x, y in zip(a, b)]
        out["formula"] = [A_ + r"\cdot" + B_ + "=" + "+".join(f"a_{i}b_{i}" for i in _idx(n))
                          + r"=\|" + A_ + r"\|\,\|" + B_ + r"\|\cos\theta"]
        out["steps"] = [aligned(A_ + r"\cdot" + B_, [
            "+".join(f"{paren(x)}{paren(y)}" for x, y in zip(a, b)),
            "+".join(paren(p) for p in prods),
            fmt(d)])]
        out["result"] = [A_ + r"\cdot" + B_ + "=" + fmt(d)]
        if abs(d) < 1e-9:
            txt = "The dot product is 0, so A and B are orthogonal (perpendicular), or at least one of them is the zero vector."
        elif d > 0:
            txt = "The dot product is positive, so the angle between A and B is acute (less than 90°): the vectors point in broadly the same direction."
        else:
            txt = "The dot product is negative, so the angle between A and B is obtuse (more than 90°): the vectors point in broadly opposite directions."
        try:
            ang = vm.angle_between(a, b)
            txt += f" Here θ = {fmt(ang['degrees'], 2)}°, and |A||B|cos θ reproduces {fmt(d)}."
        except vm.VectorError:
            pass
        out["interpretation"] = txt
        out["summary"] = f"A · B = {fmt(d)}"

    elif op == vm.CROSS:
        b = vm.as_vector(b)
        c = vm.cross(a, b)
        a1, a2, a3 = a
        b1, b2, b3 = b
        out["formula"] = [A_ + r"\times" + B_ + "=" + pm([
            "a_2b_3-a_3b_2", "a_3b_1-a_1b_3", "a_1b_2-a_2b_1"])]
        out["steps"] = [aligned(A_ + r"\times" + B_, [
            pm([f"{paren(a2)}{paren(b3)}-{paren(a3)}{paren(b2)}",
                f"{paren(a3)}{paren(b1)}-{paren(a1)}{paren(b3)}",
                f"{paren(a1)}{paren(b2)}-{paren(a2)}{paren(b1)}"]),
            pm([f"{fmt(a2 * b3)}-{paren(a3 * b2)}", f"{fmt(a3 * b1)}-{paren(a1 * b3)}", f"{fmt(a1 * b2)}-{paren(a2 * b1)}"]),
            vec_tex(c)])]
        da, db = float(np.dot(c, a)), float(np.dot(c, b))
        out["result"] = [A_ + r"\times" + B_ + "=" + vec_tex(c),
                         r"(" + A_ + r"\times" + B_ + r")\cdot" + A_ + "=" + fmt(da, 6)
                         + r",\qquad (" + A_ + r"\times" + B_ + r")\cdot" + B_ + "=" + fmt(db, 6)]
        area = vm.magnitude(c)
        if area < 1e-9:
            txt = "The cross product is the zero vector, so A and B are parallel (or one is zero): they span no parallelogram."
        else:
            txt = (f"The result is perpendicular to both A and B (both dot products above are 0) and its direction follows the right-hand rule. "
                   f"Its length |A × B| = {fmt(area)} equals the area of the parallelogram spanned by A and B.")
            try:
                ang = vm.angle_between(a, b)
                txt += f" This agrees with |A||B| sin θ, where θ = {fmt(ang['degrees'], 2)}°."
            except vm.VectorError:
                pass
        out["interpretation"] = txt
        out["summary"] = f"A × B = {tup(c)}"

    elif op == vm.MAG:
        m = vm.magnitude(a)
        sq = [x * x for x in a]
        out["formula"] = [r"\|" + A_ + r"\|=\sqrt{" + "+".join(f"a_{i}^2" for i in _idx(n)) + "}"]
        out["steps"] = [aligned(r"\|" + A_ + r"\|", [
            r"\sqrt{" + "+".join(f"{paren(x)}^2" for x in a) + "}",
            r"\sqrt{" + "+".join(paren(s) for s in sq) + "}",
            r"\sqrt{" + fmt(sum(sq)) + "}",
            fmt(m)])]
        out["result"] = [r"\|" + A_ + r"\|=" + fmt(m)]
        if m < vm.EPS:
            out["interpretation"] = "The magnitude is 0, so A is the zero vector: it has no length and no direction."
        else:
            u = vm.unit_vector(a)
            out["result"].append(r"\hat{\mathbf{A}}=\dfrac{" + A_ + r"}{\|" + A_ + r"\|}=" + vec_tex(u))
            out["interpretation"] = (
                "The magnitude is the length of the arrow from the origin to the point " + tup(a) +
                ": the Pythagorean theorem applied to its components (see the dashed right-angle path in the plot). "
                "Dividing A by its length gives the unit vector in the same direction.")
        out["summary"] = f"|A| = {fmt(m)}"

    elif op == vm.ANGLE:
        b = vm.as_vector(b)
        ang = vm.angle_between(a, b)
        d, na, nb = vm.dot(a, b), vm.magnitude(a), vm.magnitude(b)
        out["formula"] = [r"\theta=\cos^{-1}\!\left(\dfrac{" + A_ + r"\cdot" + B_ + r"}{\|" + A_ + r"\|\,\|" + B_ + r"\|}\right)"]
        steps = [
            aligned(A_ + r"\cdot" + B_, ["+".join(f"{paren(x)}{paren(y)}" for x, y in zip(a, b)), fmt(d)]),
            r"\|" + A_ + r"\|=" + fmt(na) + r",\qquad \|" + B_ + r"\|=" + fmt(nb),
            aligned(r"\cos\theta", [r"\dfrac{" + fmt(d) + "}{" + fmt(na) + r"\cdot " + fmt(nb) + "}", fmt(ang["cos"], 6)]),
            aligned(r"\theta", [r"\cos^{-1}(" + fmt(ang["cos"], 6) + ")", fmt(ang["degrees"], 4) + r"^\circ"]),
        ]
        out["steps"] = steps
        out["result"] = [r"\theta=" + fmt(ang["degrees"], 4) + r"^\circ=" + fmt(ang["radians"], 4) + r"\text{ rad}"]
        if abs(ang["cos_raw"]) > 1:
            out["notes"].append("Floating-point rounding pushed cos θ slightly outside [−1, 1]; the value was clamped to the valid range before applying cos⁻¹.")
        deg = ang["degrees"]
        if abs(deg) < 1e-6:
            txt = "The vectors point in exactly the same direction (parallel)."
        elif abs(deg - 180) < 1e-6:
            txt = "The vectors point in exactly opposite directions (anti-parallel)."
        elif abs(deg - 90) < 1e-6:
            txt = "The vectors are orthogonal (perpendicular)."
        elif deg < 90:
            txt = "The angle is acute: the vectors point in broadly the same direction."
        else:
            txt = "The angle is obtuse: the vectors point in broadly opposite directions."
        out["interpretation"] = txt + " The angle is always measured between 0° and 180°, in the plane containing both vectors."
        out["summary"] = f"θ = {fmt(deg, 2)}°"

    elif op == vm.PROJ:
        b = vm.as_vector(b)
        p = vm.projection(a, b)
        d = vm.dot(a, b)
        out["formula"] = [r"\operatorname{proj}_{" + B_ + "}(" + A_ + r")=\dfrac{" + A_ + r"\cdot" + B_ + r"}{\|" + B_ + r"\|^2}\," + B_,
                          r"\mathbf{A}_{\perp}=" + A_ + r"-\operatorname{proj}_{" + B_ + "}(" + A_ + ")"]
        out["steps"] = [
            A_ + r"\cdot" + B_ + "=" + fmt(d) + r",\qquad \|" + B_ + r"\|^2=" + fmt(p["b_squared"]),
            aligned(r"\operatorname{proj}_{" + B_ + "}(" + A_ + ")", [
                r"\dfrac{" + fmt(d) + "}{" + fmt(p["b_squared"]) + r"}\," + vec_tex(b),
                paren(p["coefficient"]) + r"\cdot" + vec_tex(b),
                vec_tex(p["projection"])]),
            aligned(r"\mathbf{A}_{\perp}", [vec_tex(a) + "-" + vec_tex(p["projection"]), vec_tex(p["perpendicular"])]),
        ]
        chk = float(np.dot(p["projection"], p["perpendicular"]))
        out["result"] = [r"\operatorname{proj}_{" + B_ + "}(" + A_ + ")=" + vec_tex(p["projection"]),
                         r"\mathbf{A}_{\perp}=" + vec_tex(p["perpendicular"]),
                         r"\operatorname{proj}_{" + B_ + r"}(" + A_ + r")\cdot\mathbf{A}_{\perp}=" + fmt(chk, 6)]
        c = p["coefficient"]
        side = ("in the same direction as B" if c > 1e-12 else "opposite to B" if c < -1e-12 else "equal to the zero vector (A ⊥ B)")
        out["interpretation"] = (
            f"The projection is the 'shadow' of A on the line through B: a vector {side}, with length "
            f"{fmt(vm.magnitude(p['projection']))}. The remainder A⊥ is perpendicular to B, so "
            "A = proj + A⊥ splits A into a part along B and a part orthogonal to B (their dot product above is 0).")
        out["summary"] = f"proj_B(A) = {tup(p['projection'])}"
    else:
        raise vm.VectorError(f"Unknown operation: {op}")
    return out


# --------------------------------------------------------- transformations
def describe_transform(kind: str, p: dict) -> dict:
    """Parameter table, symbolic/numeric matrices and the homogeneous equation."""
    m3 = tf.build_matrix(kind, p)
    d = {"matrix3": m3, "params": [], "symbolic": "", "numeric": "", "extra": []}
    if kind == tf.ROTATION:
        d["params"] = [("Rotation angle θ", f"{fmt(p['angle'])}°")]
        d["symbolic"] = r"R(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}"
        d["numeric"] = r"R(" + fmt(p["angle"]) + r"^\circ)=" + mat_tex(m3[:2, :2])
    elif kind == tf.SCALING:
        d["params"] = [("Horizontal scale Sx", fmt(p["sx"])), ("Vertical scale Sy", fmt(p["sy"]))]
        d["symbolic"] = r"S=\begin{pmatrix}S_x&0\\0&S_y\end{pmatrix}"
        d["numeric"] = r"S=" + mat_tex(m3[:2, :2])
    elif kind == tf.REFLECTION:
        d["params"] = [("Reflection", p["reflection"])]
        d["symbolic"] = d["numeric"] = r"F=" + mat_tex(m3[:2, :2])
    elif kind == tf.SHEARING:
        h, v, comb = tf.shear_matrices(p["shx"], p["shy"])
        d["params"] = [("Horizontal shear Shx", fmt(p["shx"])), ("Vertical shear Shy", fmt(p["shy"]))]
        d["symbolic"] = (r"H=\begin{pmatrix}1&Sh_x\\0&1\end{pmatrix},\quad V=\begin{pmatrix}1&0\\Sh_y&1\end{pmatrix},\quad M=VH")
        d["numeric"] = r"H=" + mat_tex(h) + r",\quad V=" + mat_tex(v) + r",\quad M=VH=" + mat_tex(comb)
        d["extra"] = ["The horizontal shear is applied first, then the vertical shear. If one factor is 0, M reduces to the single standard shear matrix."]
    elif kind == tf.TRANSLATION:
        d["params"] = [("Horizontal shift Tx (px, right)", fmt(p["tx"])), ("Vertical shift Ty (px, up)", fmt(p["ty"]))]
        d["symbolic"] = r"T=\begin{pmatrix}1&0&T_x\\0&1&T_y\\0&0&1\end{pmatrix}"
        d["numeric"] = r"T=" + mat_tex(m3)
    d["homogeneous"] = r"M_{\text{homog.}}=" + mat_tex(m3)
    d["equation"] = (r"\begin{pmatrix}x'\\y'\\1\end{pmatrix}=M_{\text{homog.}}\begin{pmatrix}x\\y\\1\end{pmatrix}")
    return d


# ------------------------------------------------ detailed, plain-text version
_SUB = "₁₂₃"


def detail_text(op: str, a, b=None, k=None) -> dict:
    """Plain-text formula, step-by-step explanation and result (used by the app and the PDF)."""
    a = vm.as_vector(a)
    n = a.size
    ax = "xyz"[:n]
    sub = lambda sym: [f"{sym}{_SUB[i]}" for i in range(n)]  # noqa: E731
    out = {"plain_formula": "", "detail": [], "result_plain": []}
    d = out["detail"]
    if op in (vm.ADD, vm.SUB, vm.DOT, vm.CROSS, vm.ANGLE, vm.PROJ):
        b = vm.as_vector(b)
        d.append(f"Write the vectors by components: A = {tup(a)} and B = {tup(b)}.")

    if op in (vm.ADD, vm.SUB):
        sign = "+" if op == vm.ADD else "−"
        r = vm.add(a, b) if op == vm.ADD else vm.subtract(a, b)
        word = "Add" if op == vm.ADD else "Subtract"
        out["plain_formula"] = f"A {sign} B = (" + ", ".join(f"{x} {sign} {y}" for x, y in zip(sub("a"), sub("b"))) + ")"
        for i in range(n):
            d.append(f"{word} the {ax[i]}-components: {fmt(a[i])} {sign} {paren(b[i])} = {fmt(r[i])}.")
        d.append(f"Combine the results: A {sign} B = {tup(r)}.")
        if op == vm.ADD:
            d.append(f"Geometric check: walk along A from the origin to {tup(a)}, then along B. You finish at {tup(r)}, the far corner of the parallelogram spanned by A and B.")
        else:
            d.append(f"Geometric check: B + (A − B) = {tup(b + r)}, which is A. So A − B is the arrow from the head of B to the head of A.")
        out["result_plain"] = [f"A {sign} B = {tup(r)}", f"Length: |A {sign} B| = {fmt(vm.magnitude(r))}"]
    elif op == vm.SCALAR:
        kk = float(k)
        r = vm.scalar_multiply(a, kk)
        d.append(f"Write the vector and the scalar: A = {tup(a)} and k = {fmt(kk)}.")
        out["plain_formula"] = "k·A = (" + ", ".join(f"k·{x}" for x in sub("a")) + ")"
        for i in range(n):
            d.append(f"Multiply the {ax[i]}-component by k: {paren(kk)} × {paren(a[i])} = {fmt(r[i])}.")
        d.append(f"Combine the results: {fmt(kk)}·A = {tup(r)}.")
        d.append(f"Length check: |{fmt(kk)}·A| = |k|·|A| = {fmt(abs(kk))} × {fmt(vm.magnitude(a))} = {fmt(vm.magnitude(r))}.")
        out["result_plain"] = [f"{fmt(kk)}·A = {tup(r)}"]
    elif op == vm.DOT:
        dd = vm.dot(a, b)
        out["plain_formula"] = "A · B = " + " + ".join(f"{x}{y}" for x, y in zip(sub("a"), sub("b"))) + " = |A||B|cos θ"
        for i in range(n):
            d.append(f"Multiply the {ax[i]}-components: {paren(a[i])} × {paren(b[i])} = {fmt(a[i] * b[i])}.")
        d.append("Add the products: " + " + ".join(paren(x * y) for x, y in zip(a, b)) + f" = {fmt(dd)}.")
        d.append("The sign tells the story: positive means an acute angle, zero means perpendicular, negative means an obtuse angle.")
        try:
            ang = vm.angle_between(a, b)
            d.append(f"Check with the angle: |A||B|cos θ = {fmt(vm.magnitude(a))} × {fmt(vm.magnitude(b))} × {fmt(ang['cos'], 4)} = {fmt(dd)}.")
        except vm.VectorError:
            pass
        out["result_plain"] = [f"A · B = {fmt(dd)}"]
    elif op == vm.CROSS:
        c = vm.cross(a, b)
        out["plain_formula"] = "A × B = (a₂b₃ − a₃b₂, a₃b₁ − a₁b₃, a₁b₂ − a₂b₁)"
        a1, a2, a3 = a
        b1, b2, b3 = b
        d.append(f"x-component: a₂b₃ − a₃b₂ = {paren(a2)}×{paren(b3)} − {paren(a3)}×{paren(b2)} = {fmt(c[0])}.")
        d.append(f"y-component: a₃b₁ − a₁b₃ = {paren(a3)}×{paren(b1)} − {paren(a1)}×{paren(b3)} = {fmt(c[1])}.")
        d.append(f"z-component: a₁b₂ − a₂b₁ = {paren(a1)}×{paren(b2)} − {paren(a2)}×{paren(b1)} = {fmt(c[2])}.")
        d.append(f"Combine the results: A × B = {tup(c)}.")
        d.append(f"Perpendicular check: (A × B)·A = {fmt(np.dot(c, a), 6)} and (A × B)·B = {fmt(np.dot(c, b), 6)}. Both are 0, so the result is perpendicular to A and to B.")
        d.append(f"Its length {fmt(vm.magnitude(c))} is the area of the parallelogram spanned by A and B.")
        out["result_plain"] = [f"A × B = {tup(c)}", f"|A × B| = {fmt(vm.magnitude(c))}"]
    elif op == vm.MAG:
        m = vm.magnitude(a)
        d.append(f"Write the vector: A = {tup(a)}.")
        out["plain_formula"] = "|A| = √(" + " + ".join(f"{x}²" for x in sub("a")) + ")"
        d.append("Square each component: " + ", ".join(f"{paren(x)}² = {fmt(x * x)}" for x in a) + ".")
        d.append("Add the squares: " + " + ".join(fmt(x * x) for x in a) + f" = {fmt(float(np.sum(a ** 2)))}.")
        d.append(f"Take the square root: |A| = √{fmt(float(np.sum(a ** 2)))} = {fmt(m)}.")
        out["result_plain"] = [f"|A| = {fmt(m)}"]
        if m >= vm.EPS:
            u = vm.unit_vector(a)
            d.append(f"Dividing A by its length gives the unit vector {tup(u)}, which has length 1.")
            out["result_plain"].append(f"Unit vector = {tup(u)}")
    elif op == vm.ANGLE:
        ang = vm.angle_between(a, b)
        dd, na, nb = vm.dot(a, b), vm.magnitude(a), vm.magnitude(b)
        out["plain_formula"] = "θ = cos⁻¹( (A · B) / (|A||B|) )"
        d.append(f"Dot product: A · B = {fmt(dd)}.")
        d.append(f"Lengths: |A| = {fmt(na)} and |B| = {fmt(nb)}.")
        d.append(f"Cosine of the angle: cos θ = {fmt(dd)} / ({fmt(na)} × {fmt(nb)}) = {fmt(ang['cos'], 6)} (kept inside [−1, 1] to avoid rounding errors).")
        d.append(f"Inverse cosine: θ = cos⁻¹({fmt(ang['cos'], 6)}) = {fmt(ang['degrees'], 4)}° = {fmt(ang['radians'], 4)} rad.")
        out["result_plain"] = [f"θ = {fmt(ang['degrees'], 4)}° ({fmt(ang['radians'], 4)} rad)"]
    elif op == vm.PROJ:
        p = vm.projection(a, b)
        dd = vm.dot(a, b)
        out["plain_formula"] = "proj_B(A) = ((A · B) / |B|²) B     and     A⊥ = A − proj_B(A)"
        d.append(f"Dot product: A · B = {fmt(dd)}.")
        d.append(f"Squared length of B: |B|² = {fmt(p['b_squared'])}.")
        d.append(f"Scale factor: (A · B) / |B|² = {fmt(dd)} / {fmt(p['b_squared'])} = {fmt(p['coefficient'], 6)}.")
        d.append(f"Projection: {fmt(p['coefficient'], 6)} × B = {tup(p['projection'])}.")
        d.append(f"Perpendicular part: A − proj = {tup(a)} − {tup(p['projection'])} = {tup(p['perpendicular'])}.")
        d.append(f"Check: proj · A⊥ = {fmt(np.dot(p['projection'], p['perpendicular']), 6)}, so the two parts are perpendicular and add back up to A.")
        out["result_plain"] = [f"proj_B(A) = {tup(p['projection'])}", f"A⊥ = {tup(p['perpendicular'])}"]
    else:
        raise vm.VectorError(f"Unknown operation: {op}")
    return out
