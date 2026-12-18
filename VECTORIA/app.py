"""VECTORIA: an interactive Linear Algebra laboratory (Streamlit entry point)."""
from pathlib import Path

import streamlit as st

from ui import sound, styles
from views import home, transform_page, vector_page

ICON = Path(__file__).parent / "assets" / "logo.png"
st.set_page_config(page_title="VECTORIA | Linear Algebra, Visualized", page_icon=str(ICON) if ICON.exists() else "📐",
                   layout="wide", initial_sidebar_state="expanded")
styles.inject()

HOME = "Home"
PAGES = [HOME, home.VEC_PAGE, home.GEO_PAGE]
st.session_state.setdefault("page", HOME)

with st.sidebar:
    st.markdown('<div class="brand">VECTORIA</div><div class="brand-sub">An Interactive Linear Algebra Laboratory</div>', unsafe_allow_html=True)
    st.radio("Navigation", PAGES, key="page", label_visibility="collapsed")
    st.toggle("Sound effects", value=True, key="sound_on")
    st.markdown('<div class="side-foot">Explore vectors. Understand transformations. Visualize mathematics.</div>', unsafe_allow_html=True)

sound.enable(st.session_state.get("sound_on", True))
page = st.session_state["page"]
if page == home.VEC_PAGE:
    vector_page.render()
elif page == home.GEO_PAGE:
    transform_page.render()
else:
    home.render()
