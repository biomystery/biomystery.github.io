#!/usr/bin/env python3
"""Render the three figures for _drafts/agy-quota-drain-model-4/.

Input : agy_plot_data.json  numeric-only export of per-call gen_metadata records from
        ~/.gemini/antigravity-cli/conversations/*.db (model id, token counts, latency,
        session last-modified time). No conversation text is included.
Usage : uv run --with matplotlib python plot_agy_quota.py [data.json] [output_dir]
Palette: matches the blog's light theme in css/main.css.
"""
import json, sys, os
from datetime import datetime, timedelta
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
from matplotlib import font_manager
from matplotlib.patches import Patch, FancyBboxPatch
from matplotlib.lines import Line2D

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "agy_plot_data.json")
OUT = sys.argv[2] if len(sys.argv) > 2 else HERE
d = json.load(open(DATA))
S = {s["cid"]: s for s in d["sessions"]}

# ---- Site palette (css/main.css, light theme) ----
BG = "#f8f9fa"        # --background
SURFACE = "#ffffff"   # --surface
INK = "#212529"       # --foreground
NAVY = "#003366"      # --primary   -> Gemini 3.8 Flash
BLUE = "#005CAB"      # --primary-soft / --secondary
GOLD = "#b8860b"      # --accent    -> Gemini 4 Hydrogen
MINT = "#E6F1EE"      # --muted
MUTED = "#52585e"     # --text-muted
BORDER = "#dfe5ea"    # --border
CODEBG = "#eef2f5"    # --code-bg
LOCK = "#9B2335"      # lockout markers only (site has no error color)

for fp in ["/usr/share/fonts/truetype/sand-box/google/Inter/Inter-VariableFont_opsz,wght.ttf"]:
    if os.path.exists(fp):
        font_manager.fontManager.addfont(fp)
plt.rcParams.update({
    "font.family": "Inter", "font.size": 10.5,
    "axes.edgecolor": BORDER, "axes.labelcolor": MUTED,
    "text.color": INK, "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.spines.top": False, "axes.spines.right": False,
    "figure.facecolor": BG, "axes.facecolor": SURFACE, "savefig.facecolor": BG,
    "savefig.edgecolor": BG,
})
DPI = 190

def frame(fig):
    # subtle card border so the light canvas also reads as a card in the site's dark mode
    fig.add_artist(FancyBboxPatch((0.004, 0.005), 0.992, 0.99, boxstyle="round,pad=0,rounding_size=0.012",
                                  transform=fig.transFigure, fill=False, edgecolor=BORDER, lw=1.2, zorder=0))

def header(fig, title, subtitle):
    fig.text(0.035, 0.955, title, fontsize=15, fontweight="bold", color=NAVY, ha="left", va="top")
    fig.text(0.035, 0.905, subtitle, fontsize=10.8, color=INK, ha="left", va="top")

def style_ax(ax):
    ax.set_facecolor(SURFACE)
    ax.yaxis.grid(True, color=BORDER, lw=0.8)
    ax.set_axisbelow(True)
    ax.spines["left"].set_color(BORDER); ax.spines["bottom"].set_color(BORDER)

# ======================= Figure 1 =======================
calls = [c for s in d["sessions"] for c in s["calls"] if c.get("model") in ("gemini-3.8-flash-n", "gemini-4-hydrogen")]
def avg(model, key):
    xs = [c.get(key, 0) or 0 for c in calls if c["model"] == model]
    return sum(xs) / len(xs)
n_flash = sum(c["model"] == "gemini-3.8-flash-n" for c in calls)
n_h4 = sum(c["model"] == "gemini-4-hydrogen" for c in calls)

panels = [
    ("Uncached input", [("Uncached input", "f2")], "tokens / call"),
    ("Cached input", [("Cached input", "f5")], "tokens / call"),
    ("Output (thinking + visible)", [("Output", "f3")], "tokens / call"),
    ("Latency", [("Total latency", "lat"), ("Time to first token", "ttft")], "seconds / call"),
]
fig, axes = plt.subplots(2, 2, figsize=(11, 8.4))
for ax, (title, metrics, unit) in zip(axes.flat, panels):
    n = len(metrics); width = 0.34
    for j, (lab, key) in enumerate(metrics):
        for i, (model, color) in enumerate([("gemini-3.8-flash-n", NAVY), ("gemini-4-hydrogen", GOLD)]):
            x = j + (i - 0.5) * width
            v = avg(model, key)
            ax.bar(x, v, width * 0.92, color=color, zorder=3)
            txt = f"{v:,.2f} s" if unit.startswith("sec") else f"{v:,.0f}"
            ax.text(x, v, txt, ha="center", va="bottom", fontsize=10, color=INK)
        a = avg("gemini-3.8-flash-n", key); b = avg("gemini-4-hydrogen", key)
        if key == "lat": mult = "+68%"
        elif key == "ttft": mult = "+82%"
        else: mult = f"{b/a:.2f}×".replace("4.14", "4.1").replace("2.33", "2.3")
        ax.annotate(mult, xy=(j, max(a, b) * (1.20 if unit.startswith("sec") else 1.13)), ha="center", va="bottom", fontsize=13, fontweight="bold", color=NAVY)
    if n > 1:
        ax.set_xticks(range(n)); ax.set_xticklabels([m[0] for m in metrics])
    else:
        ax.set_xticks([])
    ax.set_xlim(-0.55, n - 0.45)
    ax.set_ylim(0, max(avg(m, k) for m in ("gemini-3.8-flash-n", "gemini-4-hydrogen") for _, k in metrics) * 1.32)
    ax.set_title(title, loc="left", fontsize=12, fontweight="bold", color=INK, pad=8)
    ax.set_ylabel(unit)
    style_ax(ax)
    if unit.startswith("tokens"):
        ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, p: (f"{v/1000:g}k" if v >= 1000 else f"{v:g}")))
fig.legend(handles=[Patch(color=NAVY, label=f"gemini-3.8-flash-n  ({n_flash} calls, Nov 11 – Dec 1)"),
                    Patch(color=GOLD, label=f"gemini-4-hydrogen  ({n_h4} calls, Dec 1 – Dec 18)")],
           loc="upper left", bbox_to_anchor=(0.035, 0.875), ncol=2, frameon=False, fontsize=10.5)
header(fig, "Each Gemini 4 Hydrogen call carried far more tokens than a 3.8 Flash call",
       "Per-call averages from my local agy logs: 4.1× uncached input, 2.3× cached input, 2.55× output — and slower responses.")
fig.text(0.5, 0.018, "Source: ~/.gemini/antigravity-cli/conversations/*.db, per-call gen_metadata records. Bold values above each pair = change from Flash to Hydrogen.",
         ha="center", fontsize=9, color=MUTED)
fig.tight_layout(rect=(0.01, 0.035, 0.99, 0.84))
frame(fig)
fig.savefig(os.path.join(OUT, "01-flash-vs-model4-per-call.png"), dpi=DPI)
plt.close(fig)

# ======================= Figure 2 (timeline) -> 02-session-timeline-and-lockout.png =======================
def pt(s):
    l = s["lmt"]
    if not l or l.startswith("0001"): return None
    return datetime.fromisoformat(l.replace("+00:00", "")) - timedelta(hours=8)
rows = []
for s in d["sessions"]:
    models = {}
    for c in s["calls"]:
        models[c.get("model")] = models.get(c.get("model"), 0) + 1
    rows.append(dict(cid=s["cid"], t=pt(s), models=models,
                     tot=sum((c.get("f2", 0) or 0) + (c.get("f5", 0) or 0) for c in s["calls"]),
                     succ=sum(v for k, v in models.items() if k)))
order = [r for r in rows if not r["t"]] + sorted([r for r in rows if r["t"]], key=lambda r: r["t"])
def cat(r):
    ms = {k for k in r["models"] if k}
    if r["succ"] == 0: return "empty" if r["t"] is None else "fail"
    if "gemini-3.8-flash-n" in ms and any("hydrogen" in m for m in ms): return "mixed"
    if ms == {"gemini-3.8-flash-n"}: return "flash"
    if any("hydrogen" in m for m in ms): return "h4"
    return "other"
COL = {"flash": NAVY, "mixed": BLUE, "h4": GOLD, "other": MUTED}

fig, ax = plt.subplots(figsize=(13.5, 8.0))
xs = list(range(len(order)))
for x, r in zip(xs, order):
    c = cat(r); v = r["tot"] / 1e6
    if c == "fail":
        ax.scatter([x], [0], marker="x", s=80, color=LOCK, lw=2.4, zorder=5, clip_on=False)
    elif c == "empty":
        ax.scatter([x], [0], marker="o", s=46, facecolor=SURFACE, edgecolor=MUTED, lw=1.4, zorder=5, clip_on=False)
    else:
        ax.bar(x, v, 0.68, color=COL[c], zorder=3)
        if v >= 0.25:
            ax.text(x, v + 0.7, f"{v:.2f}M", ha="center", va="bottom", fontsize=9, color=INK, fontweight="bold")
            ax.text(x, v + 2.7, f"{r['succ']} calls", ha="center", va="bottom", fontsize=8.2, color=MUTED)
        else:
            ax.text(x + 0.05, v + 0.6, f"{r['succ']} call" + ("s" if r["succ"] != 1 else ""), ha="center", va="bottom",
                    fontsize=8.2, color=MUTED, rotation=90)
ax.set_xticks(xs)
ax.set_xticklabels(["undated" if r["t"] is None else r["t"].strftime("%b %d\n%H:%M") for r in order], fontsize=8.6)
for lab, r in zip(ax.get_xticklabels(), order):
    if cat(r) == "fail": lab.set_color(LOCK)
ax.set_xlim(-0.7, len(order) - 0.3)
ax.set_ylim(0, 62)
ax.set_ylabel("Prompt tokens per session (millions, uncached + cached input)")
ax.set_xlabel("Saved session, ordered by last activity (PT)")
style_ax(ax)
idx = {r["cid"]: x for x, r in zip(xs, order)}

# era shading
xm = (idx["56a452b5"] + idx["a1f356db"]) / 2
ax.axvspan(-0.7, xm, color=NAVY, alpha=0.035, zorder=0)
ax.axvspan(xm, len(order) - 0.3, color=GOLD, alpha=0.05, zorder=0)
ax.axvline(xm, color=MUTED, ls=":", lw=1.2)
ax.text(xm - 0.15, 64.5, "Nov 30: Gemini 3.8 Flash removed\nfrom personal plans", ha="right", va="top", fontsize=9.3, color=MUTED)

xi = idx["10ef3e88"]
ax.annotate("Dec 1: mid-thread switch\n16 Flash → 40 Hydrogen calls", xy=(xi - 0.1, 3.2), xytext=(xi - 2.6, 15.5),
            fontsize=9.2, color=BLUE, ha="center", arrowprops=dict(arrowstyle="->", color=BLUE, lw=1))
xb1 = idx["baeebde0"]
ax.annotate("Dec 3: 32 prompts, 159 calls, 32.85M tokens\n— no 429 logged (see note)", xy=(xb1 - 0.36, 33.2), xytext=(xb1 - 1.3, 41.8),
            fontsize=9.0, color="#7a5907", ha="center", arrowprops=dict(arrowstyle="->", color=GOLD, lw=1))
x15, x16 = idx["386af9cf"], idx["a1da8ba6"]
ax.text(x16 - 1.2, 47.0, "Dec 15–18: 2 sessions · 12 user prompts\n156 calls · 32.06M prompt tokens\non Hydrogen (High)",
        fontsize=9.3, color="#7a5907", ha="center", va="bottom", fontweight="bold")
ax.annotate("", xy=(x15, 8.4), xytext=(x16 - 1.4, 46.5), arrowprops=dict(arrowstyle="->", color=GOLD, lw=1.0))
ax.annotate("", xy=(x16, 31.8), xytext=(x16 - 1.0, 46.5), arrowprops=dict(arrowstyle="->", color=GOLD, lw=1.0))

xl, xe = idx["5db69cf9"], idx["10c0e26f"]
ax.axvspan(xl - 0.45, xe + 0.45, color=LOCK, alpha=0.07, zorder=0)
ax.annotate("Fri Dec 18, 19:13 PT: first 429 — \"Resets in 64h44m45s\".\nGoogle AI Pro weekly ceiling hit; Helium (High)\nhit the same lockout seconds later.",
            xy=(xl + 0.12, 0.6), xytext=(xe + 0.42, 60.5), fontsize=9.0, color=LOCK, ha="right", va="top",
            arrowprops=dict(arrowstyle="->", color=LOCK, lw=1))
ax.text(xe + 0.35, 24.0, "Mon Dec 21, 09:58 PT:\nstill locked\n\"Resets in 1h59m27s\"\n→ unlocks 11:58 PT",
        fontsize=8.8, color=LOCK, ha="right", va="bottom")

handles = [Patch(color=NAVY, label="gemini-3.8-flash-n"), Patch(color=BLUE, label="Dec 1 mixed (Flash → Hydrogen)"),
           Patch(color=GOLD, label="gemini-4-hydrogen (incl. tiered-high)"), Patch(color=MUTED, label="claude-opus-4-6-thinking (1 call)"),
           Line2D([], [], marker="x", color=LOCK, lw=0, ms=8, mew=2.4, label="429 RESOURCE_EXHAUSTED (no model response)"),
           Line2D([], [], marker="o", markerfacecolor=SURFACE, markeredgecolor=MUTED, color="none", ms=7, label="empty conversation (0 steps)")]
ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.005, 0.90), frameon=False, fontsize=9.2)
fig.tight_layout(rect=(0.01, 0.06, 0.99, 0.87))
header(fig, "579 Flash calls across 9 sessions, no lockout — then 429s from Dec 18 19:13 PT to the Dec 21 11:58 PT reset",
       "Prompt tokens per saved agy session, Nov 11 – Dec 21, 2026. The lockout began Fri Dec 18 19:13 PT and lasted until Mon Dec 21 11:58 PT.")
fig.text(0.035, 0.04, "Bar height = sum of uncached + cached input tokens per session (gen_metadata). Tick labels = session last-modified time, PT.",
         ha="left", fontsize=8.8, color=MUTED)
fig.text(0.035, 0.018, "Note: the logs do not record remaining quota, so why the similarly large Dec 3 session logged no 429 (a quota reset, a different weekly window, or different metering) cannot be determined locally.",
         ha="left", fontsize=8.8, color=MUTED)
frame(fig)
fig.savefig(os.path.join(OUT, "02-session-timeline-and-lockout.png"), dpi=DPI)
plt.close(fig)

# ======================= Figure 3 (context) -> 03-context-growth.png =======================
def ctx(cid):
    return [(c.get("f2", 0) or 0) + (c.get("f5", 0) or 0) for c in S[cid]["calls"]]
fa, hb = ctx("f12b0d46"), ctx("a1da8ba6")
fig, ax = plt.subplots(figsize=(11.5, 7.0))
xa = list(range(1, len(fa) + 1)); xb = list(range(1, len(hb) + 1))
ax.axhspan(256, 660, color=GOLD, alpha=0.07, zorder=0)
ax.text(318, 640, "Above Flash's 256k cap: only reachable on Hydrogen's 512k context", ha="right", va="top", fontsize=9.5, color="#7a5907")
ax.plot(xa, [v/1000 for v in fa], color=NAVY, lw=2.0, label="Nov 13 · gemini-3.8-flash-n · 318 calls · 11 user prompts · 0 lockouts")
ax.plot(xb, [v/1000 for v in hb], color=GOLD, lw=2.0, label="Dec 16–18 · gemini-4-hydrogen (High) · 114 calls · 8 user prompts")
ax.axhline(256, color=NAVY, ls="--", lw=1.1, alpha=0.7)
ax.axhline(512, color=GOLD, ls="--", lw=1.1, alpha=0.8)
ax.text(322, 256, "Flash context\ncap 256k", color=NAVY, va="center", ha="left", fontsize=9.3)
ax.text(322, 512, "Hydrogen context\ncap 512k", color="#7a5907", va="center", ha="left", fontsize=9.3)
pa = max(range(len(fa)), key=lambda i: fa[i]); pb = max(range(len(hb)), key=lambda i: hb[i])
ax.scatter([pa + 1], [fa[pa]/1000], color=NAVY, zorder=5, s=34)
ax.annotate(f"Flash peak {fa[pa]:,} tokens (call {pa+1}),\nthen compacted and kept going", xy=(pa + 1, fa[pa]/1000), xytext=(170, 320),
            fontsize=9.4, color=NAVY, arrowprops=dict(arrowstyle="->", color=NAVY, lw=1))
ax.annotate(f"Flash compacted once ({fa[pa]//1000}k → {fa[pa+1]//1000}k)\nand ran on to call {len(fa)}", xy=(pa + 2, fa[pa+1]/1000), xytext=(236, 150),
            fontsize=9.4, color=NAVY, arrowprops=dict(arrowstyle="->", color=NAVY, lw=1))
ax.scatter([pb + 1], [hb[pb]/1000], color=GOLD, zorder=5, s=34)
ax.annotate(f"Hydrogen peak {hb[pb]:,} tokens (call {pb+1}),\nthen compacted", xy=(pb + 1, hb[pb]/1000), xytext=(150, 470),
            fontsize=9.4, color="#7a5907", arrowprops=dict(arrowstyle="->", color=GOLD, lw=1))
n200 = sum(v > 200000 for v in hb); n400 = sum(v > 400000 for v in hb)
cum_h = sum(hb) / 1e6; cum_f = sum(fa) / 1e6
ax.text(150, 440, f"Hydrogen: {n200} of {len(hb)} calls above 200k,\n{n400} above 400k · {cum_h:.2f}M prompt tokens\nin {len(hb)} calls from 8 prompts",
        fontsize=9.4, color="#7a5907", va="top",
        bbox=dict(boxstyle="round,pad=0.4", fc=SURFACE, ec=GOLD, lw=0.9))
ax.set_xlim(0, 322); ax.set_ylim(0, 660)
ax.set_xlabel("LLM call index within the session")
ax.set_ylabel("Context sent per call (thousand tokens, uncached + cached input)")
style_ax(ax)
ax.legend(loc="upper left", bbox_to_anchor=(0.0, 0.955), frameon=True, framealpha=0.95, edgecolor=BORDER, fontsize=9.7)
fig.tight_layout(rect=(0.01, 0.04, 0.99, 0.87))
header(fig, "Hydrogen let context climb to 482k; Flash compacted at 256k",
       "Every agent step re-sends the whole context, so calls above 256k re-send tokens Flash would likely already have compacted away.")
fig.text(0.5, 0.018, "Context per call = uncached + cached input tokens (gen_metadata). The later 429 (Fri Dec 18 19:13 PT) was the Google AI Pro weekly ceiling.",
         ha="center", fontsize=9, color=MUTED)
frame(fig)
fig.savefig(os.path.join(OUT, "03-context-growth.png"), dpi=DPI)
plt.close(fig)
print("wrote 3 figures to", OUT, "| cum flash", round(cum_f, 2), "cum hydrogen", round(cum_h, 2))
