import io
from pathlib import Path

import pandas as pd
import streamlit as st

from core import explain
from core import transforms as tf
from core.formatting import fmt
from ui import plots
from ui.helpers import gap, html, plot, show_image

ASSET = Path(__file__).resolve().parent.parent / "assets" / "sample_image.png"
DEFAULTS = {"tf_angle": 30, "tf_sx": 1.5, "tf_sy": 1.0, "tf_refl": list(tf.REFLECTIONS)[0],
            "tf_shx": 0.5, "tf_shy": 0.0, "tf_tx": 60, "tf_ty": 40}


def _reset() -> None:
    for key, val in DEFAULTS.items():
        st.session_state[key] = val
    st.session_state["tf_upl_ver"] = st.session_state.get("tf_upl_ver", 0) + 1


@st.cache_data(show_spinner=False)
def _load_upload(data: bytes):
    return tf.prepare_image(io.BytesIO(data))


@st.cache_data(show_spinner=False)
def _demo():
    if ASSET.exists():
        return tf.prepare_image(str(ASSET))
    return tf.make_demo_image()


def _parameter_controls(kind: str) -> None:
    if kind == tf.ROTATION:
        st.slider("Rotation angle (degrees)", -360, 360, key="tf_angle", step=1,
                  help="Positive angles rotate counter-clockwise, negative angles clockwise.")
    elif kind == tf.SCALING:
        st.slider("Horizontal scale Sx", 0.1, 3.0, key="tf_sx", step=0.05, help="Below 1 reduces, above 1 enlarges.")
        st.slider("Vertical scale Sy", 0.1, 3.0, key="tf_sy", step=0.05)
    elif kind == tf.REFLECTION:
        st.radio("Reflect", list(tf.REFLECTIONS), key="tf_refl")
    elif kind == tf.SHEARING:
        st.slider("Horizontal shear Shx", -1.5, 1.5, key="tf_shx", step=0.05)
        st.slider("Vertical shear Shy", -1.5, 1.5, key="tf_shy", step=0.05)
    else:
        st.slider("Horizontal translation Tx (px, positive = right)", -400, 400, key="tf_tx", step=5)
        st.slider("Vertical translation Ty (px, positive = up)", -400, 400, key="tf_ty", step=5)


def render() -> None:
    ss = st.session_state
    ss.setdefault("tf_upl_ver", 0)
    for key, val in DEFAULTS.items():
        ss.setdefault(key, val)
    ss.setdefault("tf_kind", tf.ROTATION)

    html("""<div class="page-head"><div class="hand">Transform the plane.</div>
    <h1>Geometric Transformations</h1>
    <p>Upload an image, pick a transformation and tune its parameters. Each pixel is moved by a matrix, and the matrix is shown next to the result.</p></div>""")

    # ---- Row 1: controls (image | transformation | parameters)
    with st.container(border=True):
        c_img, c_kind, c_par = st.columns([1.15, 1, 1.25], gap="large")
        with c_img:
            st.markdown('<div class="section-label">1. Image</div>', unsafe_allow_html=True)
            up = st.file_uploader("Upload a PNG, JPG or JPEG image", type=["png", "jpg", "jpeg"], key=f"tf_upload_{ss.tf_upl_ver}")
            img, source = _demo(), "Demonstration image"
            if up is not None:
                try:
                    img, source = _load_upload(up.getvalue()), up.name
                except tf.ImageError as err:
                    st.error(str(err))
                    st.caption("Showing the demonstration image instead.")
            else:
                st.caption("No file uploaded yet, so the demonstration image is used.")
        with c_kind:
            st.markdown('<div class="section-label">2. Transformation</div>', unsafe_allow_html=True)
            kind = st.selectbox("Choose transformation", tf.TRANSFORMATIONS, key="tf_kind")
            st.markdown('<div class="hint">Click the box above to open the list of five transformations.</div>', unsafe_allow_html=True)
            st.button("Reset all", on_click=_reset, key="tf_reset")
        with c_par:
            st.markdown('<div class="section-label">3. Parameters</div>', unsafe_allow_html=True)
            _parameter_controls(kind)

    params = {"angle": ss.tf_angle, "sx": ss.tf_sx, "sy": ss.tf_sy, "reflection": ss.tf_refl,
              "shx": ss.tf_shx, "shy": ss.tf_shy, "tx": ss.tf_tx, "ty": ss.tf_ty}
    desc = explain.describe_transform(kind, params)
    try:
        out, info = tf.transform_image(img, desc["matrix3"], include_original_frame=(kind == tf.TRANSLATION))
    except tf.TransformError as err:
        gap(1)
        st.error(str(err))
        return

    # ---- Row 2: before / after, large
    gap(1.4)
    with st.container(border=True):
        head, dl = st.columns([3, 1])
        with head:
            st.markdown(f'<span class="pill">{kind}</span>', unsafe_allow_html=True)
            st.caption("Hover over an image to enlarge it.")
        with dl:
            buf = io.BytesIO()
            out.save(buf, format="PNG")
            st.download_button("Download result (PNG)", buf.getvalue(), file_name="vectoria_transformed.png", mime="image/png")
        gap(0.6)
        c1, c2 = st.columns(2, gap="large")
        with c1:
            st.markdown('<div class="section-label">Original</div>', unsafe_allow_html=True)
            show_image(img, f"{source} ({img.size[0]} × {img.size[1]} px)")
        with c2:
            st.markdown('<div class="section-label">Transformed</div>', unsafe_allow_html=True)
            show_image(out, f"Result ({out.size[0]} × {out.size[1]} px)")
        gap(0.6)

    # ---- Row 3: parameters and matrix
    gap(1.4)
    with st.container(border=True):
        p1, p2 = st.columns([1, 1.7], gap="large")
        with p1:
            st.markdown('<div class="section-label">Parameters</div>', unsafe_allow_html=True)
            rows = "\n".join(f"| {k} | {v} |" for k, v in desc["params"])
            st.markdown("| Parameter | Value |\n|---|---|\n" + rows)
            for e in desc["extra"]:
                st.caption(e)
        with p2:
            st.markdown('<div class="section-label">Transformation matrix</div>', unsafe_allow_html=True)
            st.latex(desc["symbolic"])
            if desc["numeric"] != desc["symbolic"]:
                st.latex(desc["numeric"])
            m_left, m_right = st.columns(2)
            with m_left:
                st.latex(desc["homogeneous"])
            with m_right:
                st.latex(desc["equation"])

    # ---- Row 4: corner coordinates | educational note
    gap(1.4)
    n1, n2 = st.columns(2, gap="large")
    with n1:
        with st.container(border=True):
            st.markdown('<div class="section-label">Corner coordinates</div>', unsafe_allow_html=True)
            names = ["Bottom-left", "Bottom-right", "Top-right", "Top-left"]
            df = pd.DataFrame({
                "Corner": names,
                "Original (x, y)": [f"({fmt(x, 2)}, {fmt(y, 2)})" for x, y in info["corners_before"]],
                "Transformed (x', y')": [f"({fmt(x, 2)}, {fmt(y, 2)})" for x, y in info["corners_after"]],
            })
            st.dataframe(df, hide_index=True)
    with n2:
        html("""<div class="note"><b>Why homogeneous coordinates?</b><br>
        Rotation, scaling, reflection and shearing are <i>linear</i>: a 2 × 2 matrix maps (x, y) to (x', y') and always keeps the origin fixed.
        Translation moves the origin, so no 2 × 2 matrix can represent it. Writing each point as (x, y, 1) lets a 3 × 3 matrix do it, with Tx and Ty in the last column.
        VECTORIA uses 3 × 3 matrices for every transformation, so they all apply (and combine) the same way.<br><br>
        Coordinates are centred on the image: x points right, y points up, and positive angles turn counter-clockwise.
        The result is drawn by inverse mapping, and the canvas grows to fit it so nothing is cropped.</div>""")

    # ---- Row 5: coordinate plane
    gap(2.2)
    with st.container(border=True):
        st.markdown('<div class="section-label">Coordinate-plane view</div>', unsafe_allow_html=True)
        plot(plots.outline_figure(info["corners_before"], info["corners_after"]), key="outline")
