import streamlit as st

from core import explain
from core import vector_math as vm
from ui import plots
from ui import report
from ui.helpers import gap, html, plot

DEFAULT_A = [3.0, 2.0, 1.0]
DEFAULT_B = [1.0, 3.0, 2.0]
NEEDS_B = {vm.ADD, vm.SUB, vm.DOT, vm.CROSS, vm.ANGLE, vm.PROJ}
HINTS = {
    vm.ADD: "Adds matching components. Plotted head-to-tail with the parallelogram.",
    vm.SUB: "Subtracts matching components. A − B points from the head of B to the head of A.",
    vm.SCALAR: "Stretches, shrinks or reverses A by the scalar k.",
    vm.DOT: "Multiplies matching components and sums them to a single number.",
    vm.CROSS: "Defined only in 3D. Produces a vector perpendicular to both A and B.",
    vm.MAG: "Length of A, from the Pythagorean theorem.",
    vm.ANGLE: "The angle θ between A and B, from the dot product.",
    vm.PROJ: "The component of A along B, plus the perpendicular remainder.",
}


def _component_inputs(label, prefix, defaults, dim):
    st.markdown(f"**{label}**")
    cols = st.columns(dim)
    vals = []
    for i, name in enumerate("xyz"[:dim]):
        key = f"vec_{prefix}{i}"
        st.session_state.setdefault(key, defaults[i])
        vals.append(cols[i].number_input(name, key=key, step=0.5, format="%.2f"))
    return vals


def render() -> None:
    html("""<div class="page-head"><div class="hand">See the mathematics come alive.</div>
    <h1>Vector Operations and Visualization</h1>
    <p>Choose an operation, enter the components, and the formula, the numerical steps and the plot all update together.</p></div>""")

    left, right = st.columns([1, 1.7], gap="large")
    with left:
        with st.container(border=True):
            st.markdown('<div class="section-label">Inputs</div>', unsafe_allow_html=True)
            op = st.selectbox("Choose operation", vm.OPERATIONS, key="vec_op")
            st.markdown('<div class="hint">Click the box above to open the list of eight operations.</div>', unsafe_allow_html=True)
            st.caption(HINTS[op])
            if op == vm.CROSS:
                dim = 3
                st.info("The cross product is only defined for three-dimensional vectors, so the dimension is fixed to 3D.")
            else:
                st.session_state.setdefault("vec_dim", "2D")
                dim = 3 if st.radio("Dimension", ["2D", "3D"], horizontal=True, key="vec_dim") == "3D" else 2
            a = _component_inputs("Vector A", "a", DEFAULT_A, dim)
            b, k = None, None
            if op in NEEDS_B:
                b = _component_inputs("Vector B", "b", DEFAULT_B, dim)
            if op == vm.SCALAR:
                st.session_state.setdefault("vec_k", 2.0)
                k = st.number_input("Scalar k", key="vec_k", step=0.5, format="%.2f")
            if op == vm.MAG:
                st.caption("Magnitude uses Vector A only.")

    values = a + (b or []) + ([k] if op == vm.SCALAR else [])
    if any(v is None for v in values):
        with right:
            st.warning("Enter a value for every component to see the result.")
        return

    try:
        expl = explain.explain(op, a, b, k)
        det = explain.detail_text(op, a, b, k)
        fig = plots.make_figure(op, a, b, k)
    except vm.VectorError as err:
        with right:
            st.error(str(err))
            st.caption("Change the vectors above and the calculation will run again.")
        return

    with right:
        with st.container(border=True):
            if fig.layout.meta:
                st.markdown(f'<div class="section-label">{fig.layout.meta}</div>', unsafe_allow_html=True)
            plot(fig, key=f"fig_{op}_{dim}")
            if dim == 3:
                st.caption("Drag to rotate, scroll to zoom, right-drag to pan. Double-click to reset the view.")
            else:
                st.caption("Scroll to zoom and drag to pan. Double-click to reset the view.")
        gap(0.8)
        with st.container(border=True):
            st.markdown('<div class="section-label">Go further</div>', unsafe_allow_html=True)
            with st.expander("Explain this calculation step by step"):
                st.markdown(f"**Formula:** {det['plain_formula']}")
                for i, line in enumerate(det["detail"], 1):
                    st.markdown(f"{i}. {line}")
            gap(0.3)
            sig = (op, tuple(a), tuple(b or ()), k)
            if st.button("Generate PDF with calculation and graph", key="pdf_make"):
                try:
                    with st.spinner("Building your PDF..."):
                        st.session_state["pdf"] = {"sig": sig, "data": report.build_pdf(op, a, b, k), "name": report.pdf_filename(op)}
                except Exception as exc:  # noqa: BLE001 - show any failure to the user
                    st.session_state.pop("pdf", None)
                    st.error(f"The PDF could not be created: {exc}")
            ready = st.session_state.get("pdf")
            if ready and ready["sig"] == sig:
                st.download_button("Download " + ready["name"], ready["data"], file_name=ready["name"], mime="application/pdf", key="pdf_dl")
            elif ready:
                st.caption("The inputs changed since the last PDF. Generate it again to include the new values.")

    gap(1.2)

    def step(n, text):
        st.markdown(f'<div class="step-row"><span class="num">{n}</span>{text}</div>', unsafe_allow_html=True)

    with st.container(border=True):
        st.markdown(f'<div class="section-label">{op}: calculation</div>', unsafe_allow_html=True)
        step(1, "Formula")
        for f in expl["formula"]:
            st.latex(f)
        step(2, "Numerical calculation")
        for s_ in expl["steps"]:
            st.latex(s_)
        step(3, "Result")
        with st.container(key="result_panel"):
            for r in expl["result"]:
                st.latex(r)
        for note in expl["notes"]:
            st.info(note)
        step(4, "Interpretation")
        st.markdown(f'<div class="interp">{expl["interpretation"]}</div>', unsafe_allow_html=True)
