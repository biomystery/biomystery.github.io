
import json
from datetime import datetime, timedelta
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D

d = json.load(open("/workspace/agy-plots/agy_plot_data.json"))
S = {s["cid"]: s for s in d["sessions"]}

FLASH = "#0072B2"; H4 = "#D55E00"; MIXED = "#7B4EA3"; GREY = "#8C8C8C"; RED = "#B2182B"; INK = "#222222"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": "#BBBBBB",
    "axes.labelcolor": INK, "text.color": INK, "xtick.color": "#444444", "ytick.color": "#444444",
    "axes.spines.top": False, "axes.spines.right": False, "figure.facecolor": "white", "axes.facecolor": "white",
    "savefig.facecolor": "white",
})
DPI = 190

def fmt_k(v):
    return f"{v/1000:,.0f}k" if v >= 10000 else f"{v:,.0f}"

# ---------------- Figure 1 ----------------
calls = [c for s in d["sessions"] for c in s["calls"] if c.get("model") in ("gemini-3.8-flash-n", "gemini-4-hydrogen")]
def avg(model, key):
    xs = [c.get(key, 0) or 0 for c in calls if c["model"] == model]
    return sum(xs) / len(xs)
panels = [
    ("Uncached input", [("Uncached input", "f2")], "tokens / call"),
    ("Cached input", [("Cached input", "f5")], "tokens / call"),
    ("Output (thinking + visible)", [("Output", "f3")], "tokens / call"),
    ("Latency", [("Total latency", "lat"), ("Time to first token", "ttft")], "seconds / call"),
]
fig, axes = plt.subplots(2, 2, figsize=(11, 8.2))
for ax, (title, metrics, unit) in zip(axes.flat, panels):
    n = len(metrics)
    width = 0.34
    for j, (lab, key) in enumerate(metrics):
        for i, (model, color, mlab) in enumerate([("gemini-3.8-flash-n", FLASH, "Flash"), ("gemini-4-hydrogen", H4, "H4")]):
            x = j + (i - 0.5) * width
            v = avg(model, key)
            ax.bar(x, v, width * 0.92, color=color, zorder=3)
            txt = f"{v:,.2f} s" if unit.startswith("sec") else f"{v:,.0f}"
            ax.text(x, v, txt, ha="center", va="bottom", fontsize=10, color=INK, fontweight="medium")
        a = avg("gemini-3.8-flash-n", key); b = avg("gemini-4-hydrogen", key)
        mult = f"{b/a:.2f}×".replace("4.14", "4.1").replace("2.33", "2.3")
        if key in ("lat", "ttft"): mult = "+68%" if key == "lat" else "+82%"
        top = max(a, b)
        ax.annotate(mult, xy=(j, top * 1.13), ha="center", va="bottom", fontsize=12.5, fontweight="bold", color=INK)
    if n > 1:
        ax.set_xticks(range(n)); ax.set_xticklabels([m[0] for m in metrics])
    else:
        ax.set_xticks([])
    ax.set_xlim(-0.55, n - 0.45)
    ax.set_ylim(0, max(avg(m, k) for m in ("gemini-3.8-flash-n", "gemini-4-hydrogen") for _, k in metrics) * 1.32)
    ax.set_title(title, loc="left", fontsize=12, fontweight="bold", pad=8)
    ax.set_ylabel(unit)
    ax.yaxis.grid(True, color="#E6E6E6", zorder=0)
    ax.set_axisbelow(True)
    if unit.startswith("tokens"):
        ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, p: (f"{v/1000:g}k" if v >= 1000 else f"{v:g}")))
fig.legend(handles=[Patch(color=FLASH, label="gemini-3.8-flash-n  (579 calls, Nov 11 – Dec 1)"),
                    Patch(color=H4, label="gemini-4-hydrogen  (374 calls, Dec 1 – Dec 18)")],
           loc="upper center", bbox_to_anchor=(0.5, 0.945), ncol=2, frameon=False, fontsize=10.5)
fig.suptitle("Per-call cost: Gemini 3.8 Flash vs. Gemini 4 Hydrogen in my agy logs", fontsize=14.5, fontweight="bold", y=0.985)
fig.text(0.5, 0.012, "Source: ~/.gemini/antigravity-cli/conversations/*.db, per-call gen_metadata records. Bold values above each pair are the change from Flash to Hydrogen.",
         ha="center", fontsize=9, color="#555555")
fig.tight_layout(rect=(0, 0.03, 1, 0.91))
fig.savefig("/workspace/agy-plots/01-flash-vs-model4-per-call.png", dpi=DPI)
plt.close(fig)

# ---------------- Figure 2 ----------------
def ctx(cid):
    return [(c.get("f2", 0) or 0) + (c.get("f5", 0) or 0) for c in S[cid]["calls"]]
fa = ctx("f12b0d46"); hb = ctx("a1da8ba6")
fig, ax = plt.subplots(figsize=(11.5, 6.8))
xa = list(range(1, len(fa) + 1)); xb = list(range(1, len(hb) + 1))
ax.plot(xa, [v/1000 for v in fa], color=FLASH, lw=1.9, label="Nov 13 · gemini-3.8-flash-n · 318 calls · 11 user prompts · 0 rate limits")
ax.plot(xb, [v/1000 for v in hb], color=H4, lw=1.9, label="Dec 16–18 · gemini-4-hydrogen (High) · 114 calls · 8 user prompts")
ax.axhline(256, color=FLASH, ls="--", lw=1.1, alpha=0.75)
ax.axhline(512, color=H4, ls="--", lw=1.1, alpha=0.75)
ax.text(322, 256, "Flash context\ncap 256k", color=FLASH, va="center", ha="left", fontsize=9.5)
ax.text(322, 512, "Hydrogen context\ncap 512k", color=H4, va="center", ha="left", fontsize=9.5)

pa = max(range(len(fa)), key=lambda i: fa[i]); pb = max(range(len(hb)), key=lambda i: hb[i])
ax.scatter([pa + 1], [fa[pa]/1000], color=FLASH, zorder=5, s=34)
ax.annotate(f"Flash peak {fa[pa]:,} tokens\n(call {pa+1}); context then compacted", xy=(pa + 1, fa[pa]/1000), xytext=(pa - 62, 318),
            fontsize=9.5, color=FLASH, arrowprops=dict(arrowstyle="->", color=FLASH, lw=1))
ax.scatter([pb + 1], [hb[pb]/1000], color=H4, zorder=5, s=34)
ax.annotate(f"Hydrogen peak {hb[pb]:,} tokens (call {pb+1})", xy=(pb + 1, hb[pb]/1000), xytext=(196, 470),
            fontsize=9.5, color=H4, arrowprops=dict(arrowstyle="->", color=H4, lw=1))

n200 = sum(v > 200000 for v in hb); n400 = sum(v > 400000 for v in hb)
ax.text(4, 632, f"Dec 16–18 Hydrogen session: {n200} of {len(hb)} calls ran above 200k context, {n400} above 400k",
        fontsize=9.8, color=H4, va="top")
ax.annotate(f"Flash compacted once ({fa[pa]/1000:.0f}k → {fa[pa+1]/1000:.0f}k)\nand kept going to call {len(fa)}", xy=(pa + 2, fa[pa+1]/1000), xytext=(236, 150),
            fontsize=9.5, color=FLASH, arrowprops=dict(arrowstyle="->", color=FLASH, lw=1))
ax.set_xlim(0, 322); ax.set_ylim(0, 640)
ax.set_xlabel("LLM call index within the session")
ax.set_ylabel("Context sent per call (thousand tokens, uncached + cached input)")
ax.set_title("Context growth per call: Nov 13 Flash marathon vs. Dec 16–18 Hydrogen (High) session", loc="left", fontsize=13.5, fontweight="bold", pad=10)
ax.yaxis.grid(True, color="#E6E6E6"); ax.set_axisbelow(True)
ax.legend(loc="upper left", bbox_to_anchor=(0.0, 0.935), frameon=True, framealpha=0.92, edgecolor="none", fontsize=9.8)
fig.text(0.5, 0.008, "Context per call = uncached input + cached input tokens from gen_metadata. Later 429 lockout (Fri Dec 18 19:13 PT) came from the Google AI Pro weekly ceiling.",
         ha="center", fontsize=9, color="#555555")
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig("/workspace/agy-plots/02-context-growth-quadratic-burn.png", dpi=DPI)
plt.close(fig)

# ---------------- Figure 3 ----------------
def pt(s):
    l = s["lmt"]
    if not l or l.startswith("0001"): return None
    return datetime.fromisoformat(l.replace("+00:00", "")) - timedelta(hours=8)
rows = []
for s in d["sessions"]:
    t = pt(s)
    models = {}
    for c in s["calls"]:
        models[c.get("model")] = models.get(c.get("model"), 0) + 1
    tot = sum((c.get("f2", 0) or 0) + (c.get("f5", 0) or 0) for c in s["calls"])
    succ = sum(v for k, v in models.items() if k)
    rows.append(dict(cid=s["cid"], t=t, models=models, tot=tot, succ=succ))
dated = sorted([r for r in rows if r["t"]], key=lambda r: r["t"])
undated = [r for r in rows if not r["t"]]
order = undated + dated
def cat(r):
    ms = {k for k in r["models"] if k}
    if r["succ"] == 0:
        return "empty" if r["t"] is None else "fail"
    if "gemini-3.8-flash-n" in ms and any("hydrogen" in m for m in ms): return "mixed"
    if ms == {"gemini-3.8-flash-n"}: return "flash"
    if any("hydrogen" in m for m in ms): return "h4"
    return "other"
colors = {"flash": FLASH, "mixed": MIXED, "h4": H4, "other": GREY, "fail": RED, "empty": GREY}
fig, ax = plt.subplots(figsize=(13.5, 7.8))
xs = list(range(len(order)))
for x, r in zip(xs, order):
    c = cat(r); v = r["tot"] / 1e6
    if c == "fail":
        ax.scatter([x], [0.0], marker="x", s=80, color=RED, lw=2.4, zorder=5, clip_on=False)
    elif c == "empty":
        ax.scatter([x], [0.0], marker="o", s=46, facecolor="white", edgecolor=GREY, lw=1.4, zorder=5, clip_on=False)
    else:
        ax.bar(x, v, 0.68, color=colors[c], zorder=3)
        if v >= 0.25:
            ax.text(x, v + 0.7, f"{v:.2f}M", ha="center", va="bottom", fontsize=9, color=INK, fontweight="bold")
            ax.text(x, v + 2.6, f"{r['succ']} calls", ha="center", va="bottom", fontsize=8.2, color="#555555")
        else:
            ax.text(x + 0.05, v + 0.6, f"{r['succ']} call" + ("s" if r["succ"] != 1 else ""), ha="center", va="bottom", fontsize=8.2, color="#555555", rotation=90)
labels = []
for r in order:
    labels.append("undated" if r["t"] is None else r["t"].strftime("%b %d\n%H:%M"))
ax.set_xticks(xs); ax.set_xticklabels(labels, fontsize=8.6)
for lab, r in zip(ax.get_xticklabels(), order):
    c = cat(r)
    lab.set_color(RED if c == "fail" else "#444444")
ax.set_xlim(-0.7, len(order) - 0.3)
ax.set_ylim(0, 64)
ax.set_ylabel("Prompt tokens per session (millions, uncached + cached input)")
ax.set_xlabel("Saved session, ordered by last activity (PT)")
ax.yaxis.grid(True, color="#E6E6E6"); ax.set_axisbelow(True)

idx = {r["cid"]: x for x, r in zip(xs, order)}
xm = (idx["56a452b5"] + idx["a1f356db"]) / 2
ax.axvline(xm, color="#444444", ls=":", lw=1.3)
ax.text(xm - 0.15, 63, "Nov 30: Gemini 3.8 Flash removed\nfrom personal plans", ha="right", va="top", fontsize=9.3, color="#333333")
ax.text(xm + 0.15, 63, "Gemini 4 era", ha="left", va="top", fontsize=9.3, color="#333333")

xi = idx["10ef3e88"]
ax.annotate("Dec 1: mid-thread switch\n16 Flash calls → 40 Hydrogen calls", xy=(xi, 3.0), xytext=(xi - 1.9, 12.5),
            fontsize=9.3, color=MIXED, ha="center", arrowprops=dict(arrowstyle="->", color=MIXED, lw=1))

xb1 = idx["baeebde0"]
ax.annotate("Dec 3: 32 user prompts, 159 calls,\n32.85M prompt tokens — no 429 logged", xy=(xb1, 36.0), xytext=(xb1 - 0.3, 41.5),
            fontsize=9.3, color=H4, ha="center", arrowprops=dict(arrowstyle="->", color=H4, lw=1))

x15, x16 = idx["386af9cf"], idx["a1da8ba6"]
ax.annotate("", xy=(x15, 8.4), xytext=(x16 - 1.4, 48.0), arrowprops=dict(arrowstyle="->", color=H4, lw=1.0))
ax.annotate("", xy=(x16, 31.8), xytext=(x16 - 1.0, 48.0), arrowprops=dict(arrowstyle="->", color=H4, lw=1.0))
ax.text(x16 - 1.2, 48.5, "Dec 15–18: 2 sessions · 12 user prompts\n156 calls · 32.06M prompt tokens\non Hydrogen (High)",
        fontsize=9.3, color=H4, ha="center", va="bottom")

xl = idx["5db69cf9"]; xe = idx["10c0e26f"]
ax.axvspan(xl - 0.45, xe + 0.45, color=RED, alpha=0.07, zorder=0)
ax.annotate("Fri Dec 18, 19:13 PT: first 429 — \"Resets in 64h44m45s\".\nGoogle AI Pro weekly ceiling hit; switching to\nHelium (High) hit the same lockout.",
            xy=(xl + 0.12, 0.6), xytext=(xe + 0.42, 57.5), fontsize=9.2, color=RED, ha="right", va="bottom",
            arrowprops=dict(arrowstyle="->", color=RED, lw=1, connectionstyle="arc3,rad=0.0"))
ax.text(xe + 0.35, 24.0, "Mon Dec 21, 09:58 PT:\nstill locked\n\"Resets in 1h59m27s\"\n→ unlocks 11:58 PT", fontsize=8.8, color=RED, ha="right", va="bottom")

handles = [Patch(color=FLASH, label="gemini-3.8-flash-n"), Patch(color=MIXED, label="Dec 1 mixed (Flash → Hydrogen)"),
           Patch(color=H4, label="gemini-4-hydrogen (incl. tiered-high)"), Patch(color=GREY, label="claude-opus-4-6-thinking (1 call)"),
           Line2D([], [], marker="x", color=RED, lw=0, ms=8, mew=2.4, label="429 RESOURCE_EXHAUSTED (no model response)"),
           Line2D([], [], marker="o", markerfacecolor="white", markeredgecolor=GREY, color="none", ms=7, label="empty conversation (0 steps)")]
ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.005, 0.86), frameon=False, fontsize=9.3)
ax.set_title("All 19 saved agy sessions, Nov 11 – Dec 21, 2026: prompt tokens per session and the weekly-ceiling lockout", loc="left", fontsize=13.5, fontweight="bold", pad=10)
fig.text(0.5, 0.008, "Bar height = sum of uncached + cached input tokens over the session's LLM calls (gen_metadata). Tick labels show each session's last-modified time in PT.",
         ha="center", fontsize=9, color="#555555")
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig("/workspace/agy-plots/03-session-timeline-and-lockout.png", dpi=DPI)
plt.close(fig)
print("ok")
