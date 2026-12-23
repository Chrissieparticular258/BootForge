"""Theme helpers, user preferences persistence, and formatting utilities for BootForge."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Dict

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
gi.require_version("Gdk", "4.0")
gi.require_version("GLib", "2.0")

from gi.repository import Adw, Gdk, GLib, Gtk

APP_CSS = """
@define-color bf_accent #2563eb;
@define-color bf_accent_bright #3b82f6;
@define-color bf_cyan #06b6d4;
@define-color bf_emerald #10b981;
@define-color bf_amber #f59e0b;
@define-color bf_danger #ef4444;
@define-color bf_violet #8b5cf6;

.bf-mono {
  font-family: "JetBrains Mono", "Fira Code", "Cascadia Mono", monospace;
  font-variant-numeric: tabular-nums;
}

/* Override system accent clash (e.g. pink/orange host themes) inside BootForge */
window switch:checked,
dialog switch:checked {
  background-color: @bf_accent_bright;
}

window checkbutton:checked check,
dialog checkbutton:checked check,
window checkbutton:checked radio,
dialog checkbutton:checked radio {
  background-color: @bf_accent_bright;
  border-color: @bf_accent_bright;
  color: #ffffff;
}

button.suggested-action {
  background-color: @bf_accent;
  color: #ffffff;
  font-weight: 600;
  border-radius: 8px;
  padding: 6px 14px;
  transition: background-color 140ms ease, box-shadow 140ms ease;
}

button.suggested-action:hover {
  background-color: @bf_accent_bright;
}

button.suggested-action:disabled {
  background-color: alpha(@window_fg_color, 0.10);
  color: alpha(@window_fg_color, 0.38);
}

button.bf-cta-lg {
  padding: 10px 22px;
  border-radius: 10px;
  font-size: 14px;
  font-weight: 700;
}

button.bf-update-pill {
  background-color: alpha(#10b981, 0.16);
  color: #10b981;
  border: 1px solid alpha(#10b981, 0.38);
  border-radius: 999px;
  padding: 2px 10px;
  font-size: 11.5px;
  font-weight: 700;
}

button.bf-update-pill:hover {
  background-color: alpha(#10b981, 0.28);
}

.bf-device-bar {
  background-color: alpha(@window_fg_color, 0.032);
  border-bottom: 1px solid alpha(@window_fg_color, 0.09);
  padding: 8px 16px;
}

.bf-action-footer {
  background-color: alpha(@window_fg_color, 0.025);
  border-top: 1px solid alpha(@window_fg_color, 0.09);
  padding: 10px 18px;
}

.bf-statusbar {
  background-color: alpha(@window_fg_color, 0.04);
  border-top: 1px solid alpha(@window_fg_color, 0.09);
  padding: 6px 16px;
}

.bf-statusbar progressbar trough,
.bf-statusbar progressbar progress {
  min-height: 6px;
  border-radius: 999px;
}

.bf-statusbar progressbar progress {
  background-color: @bf_accent_bright;
}

.bf-status-dot {
  min-width: 8px;
  min-height: 8px;
  border-radius: 999px;
  background-color: @bf_emerald;
}

.bf-dot-busy { background-color: @bf_accent_bright; }
.bf-dot-warn { background-color: @bf_amber; }
.bf-dot-err  { background-color: @bf_danger; }
.bf-dot-ok   { background-color: @bf_emerald; }

.bf-step-badge {
  min-width: 24px;
  min-height: 24px;
  border-radius: 999px;
  background-color: alpha(@bf_accent_bright, 0.16);
  color: @bf_accent_bright;
  font-weight: 700;
  font-size: 12px;
}

.bf-os-badge {
  min-width: 34px;
  min-height: 34px;
  border-radius: 9px;
  font-weight: 800;
  font-size: 13px;
  color: #ffffff;
}

.bf-os-ubuntu  { background-color: #e95420; }
.bf-os-mint    { background-color: #5ca436; }
.bf-os-debian  { background-color: #c80e50; }
.bf-os-rescue  { background-color: #0284c7; }
.bf-os-gparted { background-color: #d97706; }
.bf-os-kali    { background-color: #2563eb; }
.bf-os-default { background-color: #475569; }

.bf-dropzone {
  border: 1.5px dashed alpha(@window_fg_color, 0.24);
  border-radius: 12px;
  background-color: alpha(@window_fg_color, 0.025);
  transition: border-color 160ms ease, background-color 160ms ease;
}

.bf-dropzone:hover {
  border-color: alpha(@bf_accent_bright, 0.55);
  background-color: alpha(@bf_accent_bright, 0.05);
}

.bf-dropzone.bf-drag-hover {
  border-color: @bf_accent_bright;
  background-color: alpha(@bf_accent_bright, 0.14);
}

.bf-drop-icon-wrap {
  min-width: 44px;
  min-height: 44px;
  border-radius: 12px;
  background-color: alpha(@bf_accent_bright, 0.14);
  color: @bf_accent_bright;
}

.bf-summary-card {
  border-radius: 12px;
  border: 1px solid alpha(@window_fg_color, 0.10);
  background-color: alpha(@window_fg_color, 0.03);
  padding: 12px 16px;
}

.bf-summary-card.bf-summary-ready {
  border-color: alpha(@bf_emerald, 0.42);
  background-color: alpha(@bf_emerald, 0.07);
}

.bf-summary-card.bf-summary-warn {
  border-color: alpha(@bf_amber, 0.35);
  background-color: alpha(@bf_amber, 0.07);
}

.bf-terminal-wrap {
  background-color: #0d1117;
  border-top: 1px solid alpha(@window_fg_color, 0.12);
}

.bf-terminal-view,
.bf-terminal-view text {
  background-color: #0d1117;
  color: #d1d9e6;
  font-family: "JetBrains Mono", "Fira Code", "Cascadia Mono", monospace;
  font-size: 11.5px;
}

.bf-code-view,
.bf-code-view text {
  font-family: "JetBrains Mono", "Fira Code", "Cascadia Mono", monospace;
  font-size: 12px;
}

.bf-status-pill {
  padding: 2px 9px;
  border-radius: 999px;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.2px;
}

.bf-pill-ok {
  background-color: alpha(#10b981, 0.16);
  color: #10b981;
}

.bf-pill-warn {
  background-color: alpha(#f59e0b, 0.18);
  color: #f59e0b;
}

.bf-pill-err {
  background-color: alpha(#ef4444, 0.18);
  color: #ef4444;
}

.bf-pill-cyan {
  background-color: alpha(#3b82f6, 0.16);
  color: #3b82f6;
}

.bf-pill-neutral {
  background-color: alpha(@window_fg_color, 0.09);
  color: alpha(@window_fg_color, 0.78);
}

.bf-part-card {
  border-radius: 10px;
  border: 1px solid alpha(@window_fg_color, 0.09);
  background-color: alpha(@window_fg_color, 0.02);
  padding: 8px 12px;
}

.bf-part-legend-dot {
  min-width: 9px;
  min-height: 9px;
  border-radius: 3px;
}

.bf-dot-amber   { background-color: #f59e0b; }
.bf-dot-cyan    { background-color: #06b6d4; }
.bf-dot-emerald { background-color: #10b981; }
.bf-dot-violet  { background-color: #8b5cf6; }
.bf-dot-slate   { background-color: #64748b; }

/* Improve readability of disabled rows inside dark cards */
row:disabled {
  opacity: 0.62;
}
"""


def install_css() -> None:
    display = Gdk.Display.get_default()
    if not display:
        return
    provider = Gtk.CssProvider()
    provider.load_from_data(APP_CSS.encode("utf-8"))
    Gtk.StyleContext.add_provider_for_display(
        display,
        provider,
        Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION,
    )


def esc(text: str) -> str:
    """Escape plain text so Pango markup properties never fail on '&' or '<'."""
    return GLib.markup_escape_text(str(text or ""))


def _prefs_file() -> Path:
    cfg_home = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
    return cfg_home / "bootforge" / "settings.json"


def load_prefs() -> Dict[str, Any]:
    path = _prefs_file()
    if path.is_file():
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return data
        except Exception:
            pass
    return {"mode": "simple"}


def save_prefs(prefs: Dict[str, Any]) -> None:
    path = _prefs_file()
    try:
        cur = load_prefs()
        if not isinstance(cur, dict):
            cur = {}
        cur.update(prefs)
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(cur, indent=2, ensure_ascii=False), encoding="utf-8")
        os.replace(tmp, path)
    except OSError:
        pass


def format_bytes(size_bytes: int | float) -> str:
    if not size_bytes or size_bytes <= 0:
        return "0 o"
    units = ["o", "Ko", "Mo", "Go", "To"]
    idx = 0
    val = float(size_bytes)
    while val >= 1024.0 and idx < len(units) - 1:
        val /= 1024.0
        idx += 1
    if idx <= 1:
        return f"{val:.0f} {units[idx]}"
    return f"{val:.1f} {units[idx]}" if idx == 2 else f"{val:.2f} {units[idx]}"


def format_speed(bps: float | None) -> str:
    if not bps or bps <= 0:
        return ""
    mbps = bps / (1024.0 * 1024.0)
    if mbps >= 1.0:
        return f"{mbps:.1f} Mo/s"
    return f"{bps / 1024.0:.0f} Ko/s"


def make_icon_button(label: str, icon_name: str, css_classes: tuple[str, ...] = ()) -> Gtk.Button:
    """Create a Gtk.Button that renders both an icon and a visible text label."""
    btn = Gtk.Button()
    content = Adw.ButtonContent(label=label, icon_name=icon_name)
    btn.set_child(content)
    for cls in css_classes:
        btn.add_css_class(cls)
    return btn


def set_button_text(btn: Gtk.Button, label: str) -> None:
    """Update a button's text without losing its Adw.ButtonContent icon."""
    child = btn.get_child()
    if isinstance(child, Adw.ButtonContent):
        child.set_label(label)
    else:
        btn.set_label(label)

