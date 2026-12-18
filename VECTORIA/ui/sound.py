"""Soft synthesised UI sounds (Web Audio API, no audio files needed)."""
from __future__ import annotations

import inspect

import streamlit as st
import streamlit.components.v1 as components

JS = """
(function () {
  var enabled = __ENABLED__;
  var docs = [window.document];
  try {
    // Only when running inside Streamlit's own helper iframe (older Streamlit versions)
    if (window.parent && window.parent !== window && window.location.href.indexOf("srcdoc") > -1 && window.parent.document) {
      docs.push(window.parent.document);
    }
  } catch (err) {}

  function setup(d) {
    if (d.__vx) { d.__vx.enabled = enabled; return; }
    var vx = d.__vx = { enabled: enabled, ctx: null };
    var win = d.defaultView || window;
    function audio() {
      var AC = win.AudioContext || win.webkitAudioContext;
      if (!AC) { return null; }
      if (!vx.ctx) { vx.ctx = new AC(); }
      if (vx.ctx.state === "suspended") { vx.ctx.resume(); }
      return vx.ctx;
    }
    function note(freq, start, dur, type, vol, glideTo) {
      var c = audio(); if (!c) { return; }
      var t = c.currentTime + start;
      var o = c.createOscillator(), g = c.createGain();
      o.type = type; o.frequency.setValueAtTime(freq, t);
      if (glideTo) { o.frequency.exponentialRampToValueAtTime(glideTo, t + dur); }
      g.gain.setValueAtTime(0.0001, t);
      g.gain.exponentialRampToValueAtTime(vol, t + 0.015);
      g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
      o.connect(g); g.connect(c.destination);
      o.start(t); o.stop(t + dur + 0.03);
    }
    var sounds = {
      click: function () { note(900, 0, 0.09, "triangle", 0.18, 1300); },
      primary: function () { note(660, 0, 0.11, "sine", 0.2); note(990, 0.08, 0.16, "sine", 0.2); },
      open: function () { note(520, 0, 0.11, "sine", 0.16, 720); },
      pick: function () { note(700, 0, 0.08, "triangle", 0.17); note(1050, 0.06, 0.11, "triangle", 0.15); },
      tick: function () { note(1500, 0, 0.05, "square", 0.05); }
    };
    function play(name) { if (vx.enabled) { try { sounds[name](); } catch (e) {} } }
    d.addEventListener("click", function (e) {
      var t = e.target; if (!t || !t.closest) { return; }
      if (t.closest('[role="radiogroup"] label') || t.closest('[role="option"]')) { return play("pick"); }
      if (t.closest('[data-baseweb="select"]') || t.closest('[data-testid="stSelectbox"]')) { return play("open"); }
      var b = t.closest("button");
      if (b) {
        var primary = b.getAttribute("kind") === "primary" || (b.getAttribute("data-testid") || "").indexOf("primary") > -1;
        return play(primary ? "primary" : "click");
      }
    }, true);
    d.addEventListener("pointerup", function (e) {
      var t = e.target; if (t && t.closest && t.closest('[data-testid="stSlider"]')) { play("tick"); }
    }, true);
  }
  docs.forEach(setup);
})();
"""


def enable(enabled: bool) -> None:
    code = JS.replace("__ENABLED__", "true" if enabled else "false")
    if "unsafe_allow_javascript" in inspect.signature(st.html).parameters:
        st.html(f"<script>{code}</script>", unsafe_allow_javascript=True)
    else:
        components.html(f"<script>{code}</script>", height=0)
