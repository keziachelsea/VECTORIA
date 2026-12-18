import streamlit as st

from core import vector_math as vm
from core import transforms as tf
import base64
from pathlib import Path

from ui.helpers import gap, goto, html, wide_button

VEC_PAGE = "Vector Operations and Visualization"
GEO_PAGE = "Geometric Transformations"

ICON_VEC = """<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#142B4A" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20V4"/><path d="M4 20h16"/><path d="M4 20 18 7"/><path d="M13 7h5v5"/></svg>"""
ICON_GEO = """<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#142B4A" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="12" width="8" height="8" rx="1.5"/><path d="M14.5 5.5 19 3l2.5 4.5L17 10z"/><path d="M12 12c1-3 2.5-4.5 4-5"/><path d="M15.5 6.8 16.4 7.3"/></svg>"""


def render() -> None:
    html("""
    <div class="hero">
    <div class="mark">VECTORIA</div>
    <h1>Linear Algebra, Visualized.</h1>
    <p class="sub">An interactive laboratory for exploring vector operations and geometric transformations.</p>
    <div class="hand">Let's explore vectors.</div>
    </div>
    """)
    c1, c2 = st.columns(2, gap="large")
    with c1:
        with st.container(key="card_vec"):
            html(f"""<div class="icon-chip">{ICON_VEC}</div>
            <div class="card-title">Vector Operations and Visualization</div>
            <p class="card-text">Enter 2D or 3D vectors and explore eight operations with formulas, step-by-step numbers and an interactive plot.</p>""")
            wide_button("Open vector operations", key="go_vec", on_click=goto, args=(VEC_PAGE,), type="primary")
    with c2:
        with st.container(key="card_geo"):
            html(f"""<div class="icon-chip">{ICON_GEO}</div>
            <div class="card-title">Geometric Transformations</div>
            <p class="card-text">Upload an image and apply rotation, scaling, reflection, shearing or translation, with the exact matrix shown beside the result.</p>""")
            wide_button("Open transformations", key="go_geo", on_click=goto, args=(GEO_PAGE,), type="primary")

    gap(1.6)
    ops = "".join(f'<span class="chip">{o}</span>' for o in vm.OPERATIONS)
    trs = "".join(f'<span class="chip">{t}</span>' for t in tf.TRANSFORMATIONS)
    html(f"""<div class="section-label">Eight vector operations</div><div class="chips">{ops}</div>
    <div class="section-label">Five geometric transformations</div><div class="chips">{trs}</div>""")

    render_team()


TEAM = [
    ("Kezia Chelsea M. T.", "004202500092", "kezia", "KC"),
    ("Chrismades Elizabeth S.", "004202500100", "chrismades", "CE"),
    ("Sima Dewi S.", "004202500113", "sima", "SD"),
]
PHOTO_DIR = Path(__file__).resolve().parent.parent / "assets" / "team"


def _avatar(slug: str, initials: str) -> str:
    for ext, mime in (("jpg", "jpeg"), ("jpeg", "jpeg"), ("png", "png")):
        f = PHOTO_DIR / f"{slug}.{ext}"
        if f.exists():
            data = base64.b64encode(f.read_bytes()).decode()
            return f'<div class="avatar"><div><img src="data:image/{mime};base64,{data}" alt="{initials}"></div></div>'
    return f'<div class="avatar"><div>{initials}</div></div>'


def render_team() -> None:
    gap(1.0)
    html("""<div class="big-title">The team</div>
    <p class="big-sub">Industrial Engineering students who built VECTORIA for the Linear Algebra final project.</p>""")
    cols = st.columns(3, gap="large")
    for i, (col, (name, sid, slug, ini)) in enumerate(zip(cols, TEAM)):
        with col:
            with st.container(key=f"team_{i}"):
                html(f"""<div class="member">{_avatar(slug, ini)}
                <div class="m-name">{name}</div>
                <div class="m-meta"><div><span>Major</span><b>Industrial Engineering</b></div>
                <div><span>Batch</span><b>2025</b></div><div><span>Class</span><b>2</b></div></div>
                <div class="idbox"><div class="idlabel">Student ID</div><div class="idnum">{sid}</div></div></div>""")
