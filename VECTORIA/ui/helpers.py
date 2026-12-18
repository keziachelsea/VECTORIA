"""Small Streamlit helpers that stay compatible across Streamlit versions."""
from __future__ import annotations

import inspect

import streamlit as st


def html(markup: str) -> None:
    """Render raw HTML. Lines are stripped so Markdown never treats them as code blocks."""
    cleaned = "\n".join(line.strip() for line in markup.splitlines() if line.strip())
    st.markdown(cleaned, unsafe_allow_html=True)


def _has(fn, name: str) -> bool:
    try:
        return name in inspect.signature(fn).parameters
    except (TypeError, ValueError):
        return False


def plot(fig, key=None) -> None:
    cfg = {"displaylogo": False, "scrollZoom": True}
    kw = {"config": cfg, "key": key}
    if _has(st.plotly_chart, "theme"):
        kw["theme"] = None
    if _has(st.plotly_chart, "width"):
        kw["width"] = "stretch"
    else:
        kw["use_container_width"] = True
    st.plotly_chart(fig, **kw)


def show_image(img, caption: str) -> None:
    if _has(st.image, "width"):
        st.image(img, caption=caption, width="stretch")
    else:
        st.image(img, caption=caption, use_container_width=True)


def goto(page: str) -> None:
    st.session_state["page"] = page


def wide_button(label: str, **kwargs):
    """Full-width button on any Streamlit version."""
    if _has(st.button, "width"):
        return st.button(label, width="stretch", **kwargs)
    return st.button(label, use_container_width=True, **kwargs)


def gap(rem: float = 1.2) -> None:
    st.markdown(f"<div style='height:{rem}rem'></div>", unsafe_allow_html=True)
