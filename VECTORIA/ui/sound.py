"""Soft synthesised UI sounds (Web Audio API, no audio files needed)."""
from __future__ import annotations

import inspect

import streamlit as st
import streamlit.components.v1 as components

JS = """
(function () {
  var host = window.frameElement ? window.parent : window;
  var doc = host.document;
  var state = host.__vectoriaSound = host.__vectoriaSound || {};
  state.enabled = __ENABLED__;
  if (state.ready) { return; }
  state.ready = true;
  var ctx = null;
  function audio() {
    var AC = host.AudioContext || host.webkitAudioContext;
    if (!AC) { return null; }
    if (!ctx) { ctx = new AC(); }
    if (ctx.state === "suspended") { ctx.resume(); }
    return ctx;
  }
  function note(freq, start, dur, type, vol, glideTo) {
    var c = audio(); if (!c) { return; }
    var t = c.currentTime + start;
    var o = c.createOscillator(), g = c.createGain();
    o.type = type; o.frequency.setValueAtTime(freq, t);
    if (glideTo) { o.frequency.exponentialRampToValueAtTime(glideTo, t + dur); }
    g.gain.setValueAtTime(0.0001, t);
    g.gain.exponentialRampToValueAtTime(vol, t + 0.012);
    g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    o.connect(g); g.connect(c.destination);
    o.start(t); o.stop(t + dur + 0.02);
  }
  var sounds = {
    click: function () { note(900, 0, 0.07, "triangle", 0.07, 1300); },
    primary: function () { note(660, 0, 0.09, "sine", 0.09); note(990, 0.075, 0.13, "sine", 0.09); },
    open: function () { note(520, 0, 0.09, "sine", 0.06, 700); },
    pick: function () { note(700, 0, 0.06, "triangle", 0.07); note(1050, 0.05, 0.09, "triangle", 0.06); },
    tick: function () { note(1500, 0, 0.035, "square", 0.025); }
  };
  function play(name) { if (state.enabled) { try { sounds[name](); } catch (e) {} } }
  doc.addEventListener("click", function (e) {
    var t = e.target; if (!t || !t.closest) { return; }
    if (t.closest('[data-testid="stSidebar"] [role="radiogroup"] label') || t.closest('[role="radiogroup"] label')) { return play("pick"); }
    if (t.closest('[role="option"]')) { return play("pick"); }
    if (t.closest('[data-baseweb="select"]')) { return play("open"); }
    var b = t.closest("button");
    if (b) {
      var primary = b.getAttribute("kind") === "primary" || (b.getAttribute("data-testid") || "").indexOf("primary") > -1;
      return play(primary ? "primary" : "click");
    }
  }, true);
  doc.addEventListener("pointerup", function (e) {
    var t = e.target; if (t && t.closest && t.closest('[data-testid="stSlider"]')) { play("tick"); }
  }, true);
})();
"""


def enable(enabled: bool) -> None:
    code = JS.replace("__ENABLED__", "true" if enabled else "false")
    if "unsafe_allow_javascript" in inspect.signature(st.html).parameters:
        st.html(f"<script>{code}</script>", unsafe_allow_javascript=True)
    else:
        components.html(f"<script>{code}</script>", height=0)
